r"""Integrity check of this skill itself: run it after every edit of SKILL.md, references/, scripts/ or evals/.

usage: python -I skill_lint.py [SKILL_DIR] [--json OUT.json] [--against OLD_SKILL_DIR]

A living skill rots quietly: an index row for a file that was renamed, a "[motion 3u]" pointer to a section that
moved, a description that outgrew its limit so the skill stops loading, a script nobody listed, a test case the
eval runner cannot read. Every check here is a failure that already happened to this skill or is one edit away.
FAIL = a reader is misled, or the skill will not load, upload or test; WARN = worth fixing soon. Exit 1 on any FAIL.

Checks
- frontmatter: only the keys the uploader accepts; name is ASCII kebab-case <= 64 chars (the official validator
  rejects anything else) and equals the folder; description <= 1024 chars, no angle brackets, says when to use it
- core: SKILL.md <= 250 lines (our own budget; 500 is the hard limit), exactly one SKILL.md outside evals/
- references: each has a title and a "Read when:" line near the top and a row in the core's index; a file over
  300 lines carries a contents list; section ids ("3d", "1c", "3r++") are unique across all files
- pointers: every "[file section]" tag in the core resolves to a real heading; every references/x.md,
  scripts/x.py, scripts/x.ps1 and assets/... path named anywhere exists; every pointer such as
  "references/long-video.md 3r, 3r++" or "camera-finish 3a+", in the core or in a reference, names a real section
- scripts: each is in the core's Scripts table, has a usage docstring and is named in selftest.py
- version: the version in the SKILL.md title equals the newest CHANGELOG entry
- evals: every case folder has prompt.md (settings block with known keys), case.yaml (quoted schema_version, name
  equal to the folder) and at least one grader
- --against OLD_SKILL_DIR (use it for every rewrite, e.g. against a copy made before the edit or a `git worktree`
  of the last release): nothing learned may fall out. Our lessons are carried by their numbers, so every number in
  the old references must still be in the new ones at least as many times; each lost number is printed with the old
  line it came from. A wrong number is not deleted but kept behind the label CORRECTED, which keeps this check green.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import collections
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}
PROMPT_KEYS = {"tags", "max_turns", "timeout_seconds", "allowed_tools"}
EVAL_RESERVED = {"results", "mocks", "node_modules", "files"}
SEC = r"\d+[a-z]?\+*"                     # a section id: 3, 3d, 1c, 3a+, 3r++
CORE_BUDGET, CORE_HARD, LONG_REF = 250, 500, 300
out = []


def add(level, name, detail=""):
    out.append((level, name, detail))


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def frontmatter(text):
    """(top-level keys -> value, body) of a SKILL.md header; our header is flat, so no YAML library is needed"""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---", 4)
    if end < 0:
        return None, text
    fm, key = {}, None
    for ln in text[4:end].split("\n"):
        m = re.match(r"^([A-Za-z_-]+):\s?(.*)$", ln)
        if m and not ln.startswith((" ", "\t")):
            key = m.group(1)
            fm[key] = m.group(2).strip()
        elif key and ln.strip():
            fm[key] += "\n" + ln
    for k, v in fm.items():
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            fm[k] = v[1:-1]
    return fm, text[end + 4:]


def section_ids(text):
    return re.findall(r"(?m)^#{1,3}\s+(" + SEC + r")\.\s", text)


def pointers(core, refs):
    """(file key, section or None, raw tag, known file) for every tag like [shorts 1c, camera-finish 3d, 3l]"""
    res = []
    for m in re.finditer(r"\[([^\[\]\n]{1,80})\](?!\()", core):
        key, toks, ok = None, [], True
        for tok in (t.strip() for t in m.group(1).split(",")):
            a = re.match(r"^([a-z][a-z0-9-]*)(?:\s+(" + SEC + r"))?$", tok)
            b = re.match(r"^(" + SEC + r")$", tok)
            if a and (a.group(1) in refs or a.group(2)):
                key = a.group(1)
                toks.append((key, a.group(2), key in refs))
            elif b and key:
                toks.append((key, b.group(1), key in refs))
            else:
                ok = False
                break
        if ok and toks:
            res += [(k, s, m.group(0), known) for k, s, known in toks]
    return res


def lint(root):
    root = os.path.abspath(root)
    folder = os.path.basename(root)
    core_p = os.path.join(root, "SKILL.md")
    if not os.path.exists(core_p):
        add("FAIL", "SKILL.md", "not found in " + root)
        return
    raw = open(core_p, "rb").read()
    if raw.startswith(b"\xef\xbb\xbf"):
        add("FAIL", "SKILL.md encoding", "starts with a UTF-8 BOM: the frontmatter must begin at byte 0")
    core = read(core_p).lstrip("﻿")
    fm, body = frontmatter(core)

    # --- frontmatter
    if fm is None:
        add("FAIL", "frontmatter", "SKILL.md does not start with a --- block")
        fm = {}
    else:
        extra = sorted(set(fm) - ALLOWED_KEYS)
        add("FAIL" if extra else "PASS", "frontmatter keys",
            ("unknown: " + ", ".join(extra) + " (upload fails)") if extra else ", ".join(sorted(fm)))
    name = fm.get("name", "")
    bad = []
    if not name:
        bad.append("missing")
    else:
        if not re.match(r"^[a-z0-9-]+$", name):
            bad.append("must be ASCII kebab-case (a-z, 0-9, hyphen): the official validator rejects other names")
        if name.startswith("-") or name.endswith("-") or "--" in name:
            bad.append("no leading, trailing or double hyphen")
        if len(name) > 64:
            bad.append("%d chars (max 64)" % len(name))
    add("FAIL" if bad else "PASS", "name", "; ".join(bad) if bad else name)
    if name and name != folder:
        add("WARN", "name = folder", "name '%s' but the folder is '%s' (the spec wants them equal)" % (name, folder))
    desc = fm.get("description", "")
    bad = []
    if not desc:
        bad.append("missing")
    if len(desc) > 1024:
        bad.append("%d chars (max 1024): the skill will not load" % len(desc))
    if "<" in desc or ">" in desc:
        bad.append("angle brackets are not allowed")
    m_raw = re.search(r"^description:[ \t]*(.*)$", core, re.M)
    v_raw = m_raw.group(1) if m_raw else ""
    if v_raw and v_raw[0] not in "'\"|>" and (": " in v_raw or " #" in v_raw):
        # 13-12: a plain YAML value with ': ' reads as a new key; the official validator refused the skill
        bad.append("plain YAML value contains '%s': the frontmatter does not parse and the skill will not load "
                   "(reword or quote it)" % (": " if ": " in v_raw else " #"))
    add("FAIL" if bad else "PASS", "description", "; ".join(bad) if bad else "%d of 1024 chars" % len(desc))
    if desc and not re.search(r"(?i)\buse (it|this|when)|whenever|use for\b", desc):
        add("WARN", "description says when", "no 'use it when / whenever' phrase: the description is the trigger")

    # --- core size, single SKILL.md
    n = core.count("\n") + 1
    add("PASS" if n <= CORE_BUDGET else ("WARN" if n <= CORE_HARD else "FAIL"), "core size",
        "%d lines (budget %d, hard limit %d)" % (n, CORE_BUDGET, CORE_HARD))
    nested = []
    for dp, dn, fn in os.walk(root):
        rel = os.path.relpath(dp, root).replace("\\", "/")
        dn[:] = [d for d in dn if d not in (".git", "__pycache__", "node_modules")]
        if rel == "evals" or rel.startswith("evals/"):
            continue
        if "SKILL.md" in fn and rel != ".":
            nested.append(rel + "/SKILL.md")
    add("FAIL" if nested else "PASS", "one SKILL.md", ", ".join(nested) if nested else "ok")

    # --- references
    rdir = os.path.join(root, "references")
    refs = {f[:-3]: read(os.path.join(rdir, f)) for f in sorted(os.listdir(rdir)) if f.endswith(".md")} \
        if os.path.isdir(rdir) else {}
    not_indexed = [k for k in refs if "references/%s.md" % k not in core]
    add("FAIL" if not_indexed else "PASS", "index covers references",
        ("not in the core: " + ", ".join(not_indexed)) if not_indexed else "%d files" % len(refs))
    no_title = [k for k, t in refs.items() if not t.startswith("# ")]
    if no_title:
        add("FAIL", "reference titles", "no '# Title' on line 1: " + ", ".join(no_title))
    no_when = [k for k, t in refs.items() if "Read when:" not in "\n".join(t.split("\n")[:8])]
    add("WARN" if no_when else "PASS", "Read when: lines",
        ("missing in the first 8 lines: " + ", ".join(no_when)) if no_when else "all references")
    long_no_toc = [k for k, t in refs.items()
                   if t.count("\n") > LONG_REF and not re.search(r"(?im)^(#+\s*)?(contents|sections)\b", t)]
    if long_no_toc:
        add("WARN", "contents lists", "over %d lines without a Contents/Sections list: %s" % (LONG_REF, ", ".join(long_no_toc)))
    ids = {}
    for k, t in refs.items():
        for s in section_ids(t):
            ids.setdefault(s, []).append(k)
    dup = ["%s in %s" % (s, "+".join(v)) for s, v in sorted(ids.items()) if len(v) > 1]
    add("WARN" if dup else "PASS", "section ids unique", "; ".join(dup) if dup else "%d ids" % len(ids))

    # --- pointers and named files
    broken = []
    for key, sec, tag, known in pointers(body, refs):
        if not known:
            broken.append("%s: no references/%s.md" % (tag, key))
        elif sec and sec not in section_ids(refs[key]):
            broken.append("%s: no section %s in %s.md" % (tag, sec, key))
    add("FAIL" if broken else "PASS", "core pointers resolve", "; ".join(sorted(set(broken))) if broken else "ok")
    # pointers inside the references and the core, such as "references/long-video.md 3r, 3r++" or "camera-finish 3a+"
    one = r"\d[a-z]?\+*(?![\w.%])"            # one digit, a letter, pluses: a year such as 2026 is not a section id
    if refs:
        keys = "|".join(sorted(map(re.escape, refs), key=len, reverse=True))
        pat = re.compile(r"(?<![\w-])(?:references/)?(" + keys + r")(?:\.md)?[ ]+(" + one + r"(?:(?:,| and|,? or)[ ]+" + one + r")*)")
        lost, npt = [], 0
        for where, text in [("SKILL.md", core)] + [("references/%s.md" % k, t) for k, t in refs.items()]:
            for m in pat.finditer(text):
                have = set(section_ids(refs[m.group(1)]))
                for sid in re.findall(r"\d[a-z]?\+*", m.group(2)):
                    npt += 1
                    if sid not in have:
                        lost.append("%s line %d: '%s' (no section %s)" % (where, text.count("\n", 0, m.start()) + 1, m.group(0), sid))
        add("WARN" if lost else "PASS", "section pointers resolve", "; ".join(lost) if lost else "%d pointers" % npt)
    docs = {"SKILL.md": core}
    if os.path.exists(os.path.join(root, "README.md")):
        docs["README.md"] = read(os.path.join(root, "README.md"))
    docs.update({"references/%s.md" % k: t for k, t in refs.items()})
    missing, bare = [], []
    for where, text in docs.items():
        named = set(re.findall(r"(?<![\w/.-])((?:references|scripts|assets)/[A-Za-z0-9_./-]+\.(?:md|py|ps1|json))", text))
        named |= set(re.findall(r"(?<![\w/.-])(assets/[A-Za-z0-9_-]+)/", text))          # a folder such as assets/plan-template/
        for p in sorted(named):
            if not os.path.exists(os.path.join(root, p)):
                missing.append("%s (named in %s)" % (p, where))
        for p in sorted(set(re.findall(r"`([a-z0-9][a-z0-9-]*\.md)`", text))):
            if p[:-3] not in refs and not os.path.exists(os.path.join(root, p)):
                bare.append("%s (in %s)" % (p, where))
    add("FAIL" if missing else "PASS", "named files exist", "; ".join(missing) if missing else "ok")
    if bare:
        add("WARN", "bare file names", "not in this skill: " + "; ".join(bare))

    # --- scripts
    sdir = os.path.join(root, "scripts")
    scripts = sorted(f for f in os.listdir(sdir) if f.endswith(".py")) if os.path.isdir(sdir) else []
    st = read(os.path.join(sdir, "selftest.py")) if "selftest.py" in scripts else ""
    other = sorted(f for f in os.listdir(sdir) if f.endswith((".ps1", ".sh"))) if os.path.isdir(sdir) else []
    unlisted = [f for f in scripts + other if "scripts/" + f not in core]
    add("FAIL" if unlisted else "PASS", "scripts in the table",
        ("not in the core's Scripts table: " + ", ".join(unlisted)) if unlisted else "%d scripts" % len(scripts + other))
    nodoc = [f for f in scripts if not re.search(r"(?i)usage|python -I", read(os.path.join(sdir, f))[:1500])]
    if nodoc:
        add("WARN", "script usage docstrings", "no usage line near the top: " + ", ".join(nodoc))
    untested = [f for f in scripts if f != "selftest.py" and f not in st]
    add("WARN" if untested else "PASS", "scripts in selftest",
        ("not named in selftest.py: " + ", ".join(untested)) if untested else "ok")

    # --- version
    mv = re.search(r"(?m)^# .*\bv(\d+\.\d+\.\d+)", body)
    cl_p = os.path.join(root, "CHANGELOG.md")
    vers = re.findall(r"(?m)^- (\d+\.\d+\.\d+)\b", read(cl_p)) if os.path.exists(cl_p) else []
    latest = max(vers, key=lambda v: tuple(int(x) for x in v.split("."))) if vers else None
    if not mv or not latest:
        add("WARN", "version", "no version in the SKILL.md title or no CHANGELOG entries")
    else:
        add("PASS" if mv.group(1) == latest else "FAIL", "version = changelog",
            "SKILL.md v%s, newest CHANGELOG entry %s" % (mv.group(1), latest))

    # --- evals
    ev = os.path.join(root, "evals")
    if os.path.isdir(ev):
        cases, bad = 0, []
        for case in sorted(os.listdir(ev)):
            d = os.path.join(ev, case)
            if not os.path.isdir(d) or case in EVAL_RESERVED:
                continue
            cases += 1
            if not re.match(r"^[a-z][a-z0-9-]*$", case) or case in ("true", "false", "null"):
                bad.append(case + ": folder name")
            pp, cp, gd = os.path.join(d, "prompt.md"), os.path.join(d, "case.yaml"), os.path.join(d, "graders")
            if not os.path.exists(pp):
                bad.append(case + ": no prompt.md")
            else:
                pfm, pbody = frontmatter(read(pp))
                if pfm is None:
                    bad.append(case + ": prompt.md has no settings block")
                else:
                    if set(pfm) - PROMPT_KEYS:
                        bad.append(case + ": unknown prompt setting " + ", ".join(sorted(set(pfm) - PROMPT_KEYS)))
                    if not pbody.strip():
                        bad.append(case + ": empty prompt")
            if not os.path.exists(cp):
                bad.append(case + ": no case.yaml")
            else:
                c = read(cp)
                if not re.search(r'(?m)^schema_version:\s*"[0-9.]+"\s*$', c):
                    bad.append(case + ": schema_version must be quoted")
                if not re.search(r"(?m)^name:\s*%s\s*$" % re.escape(case), c):
                    bad.append(case + ": name differs from the folder")
                if "expected_outcome:" not in c:
                    bad.append(case + ": no expected_outcome")
            gs = [f for f in sorted(os.listdir(gd)) if f.endswith(".md")] if os.path.isdir(gd) else []
            if not gs:
                bad.append(case + ": no grader")
            for g in gs:
                gfm, gbody = frontmatter(read(os.path.join(gd, g)))
                if gfm is None or "type" not in gfm or not gbody.strip():
                    bad.append("%s: grader %s needs the type/focus/weight block and a statement" % (case, g))
        add("FAIL" if bad else "PASS", "eval cases", "; ".join(bad) if bad else "%d cases" % cases)

    # --- evidence labels (information only)
    allrefs = "\n".join(refs.values())
    lab = {k: len(re.findall(r"\b%s\b" % k, allrefs)) for k in ("TESTED", "MEASURED", "STUDIED", "TO TEST", "CORRECTED")}
    add("INFO", "evidence labels", ", ".join("%s %d" % kv for kv in lab.items()))
    todo = ["%s (%d)" % (w, len(re.findall(r"\bTODO\b", t))) for w, t in docs.items() if re.search(r"\bTODO\b", t)]
    if todo:
        add("WARN", "open TODOs", ", ".join(todo))


def numbers(text):
    return re.findall(r"\d+(?:\.\d+)?", text)


def load_refs(root):
    d = os.path.join(root, "references")
    return {f: read(os.path.join(d, f)) for f in sorted(os.listdir(d)) if f.endswith(".md")} if os.path.isdir(d) else {}


def lossless(root, old_root):
    """compare the references of an older copy of the skill with the current ones; returns the detail lines"""
    old, new = load_refs(old_root), load_refs(root)
    if not old:
        add("FAIL", "lossless", "no references/ in " + old_root)
        return []
    gone = sorted(set(old) - set(new))
    add("WARN" if gone else "PASS", "lossless: files", ("gone: " + ", ".join(gone)) if gone else
        "%d old reference files are all still here (%d now)" % (len(old), len(new)))
    co, cn = collections.Counter(), collections.Counter()
    for t in old.values():
        co.update(numbers(t))
    for t in new.values():
        cn.update(numbers(t))
    lost = {k: co[k] - cn[k] for k in co if cn[k] < co[k]}
    new_lines = set()
    for t in new.values():
        new_lines.update(ln.strip() for ln in t.split("\n"))
    detail = []
    for k in sorted(lost, key=lambda s: (-lost[s], s)):
        pat = re.compile(r"(?<![\d.])%s(?!\d|\.\d)" % re.escape(k))
        hits = ["%s:%d: %s" % (f, i, ln.strip()[:160]) for f, t in old.items()
                for i, ln in enumerate(t.split("\n"), 1) if ln.strip() not in new_lines and pat.search(ln)]
        detail.append("  %s (x%d) was in:" % (k, lost[k]))
        detail += ["      " + h for h in hits[:3]] or ["      (only in lines that still exist: a duplicate was removed)"]
    add("WARN" if lost else "PASS", "lossless: numbers",
        ("%d numbers of the old references are gone (%d different); see the list below" % (sum(lost.values()), len(lost)))
        if lost else "every number of the old references is still here (%d tokens)" % sum(co.values()))
    olines = [ln.strip() for t in old.values() for ln in t.split("\n") if ln.strip()]
    moved = sum(1 for ln in olines if ln not in new_lines)
    add("INFO", "lossless: lines", "%d of %d old lines were changed (%d kept word for word)"
        % (moved, len(olines), len(olines) - moved))
    labs = ("TESTED", "MEASURED", "STUDIED", "TO TEST", "CORRECTED")
    cnt = lambda d, k: sum(len(re.findall(r"\b%s\b" % k, t)) for t in d.values())
    add("INFO", "lossless: labels", ", ".join("%s %d -> %d" % (k, cnt(old, k), cnt(new, k)) for k in labs))
    oc, nc = os.path.join(old_root, "SKILL.md"), os.path.join(root, "SKILL.md")
    if os.path.exists(oc) and os.path.exists(nc):
        have = set(numbers(read(nc))) | set(cn)
        miss = sorted(set(numbers(read(oc))) - have, key=lambda s: float(s))
        add("WARN" if miss else "PASS", "lossless: core numbers",
            ("in the old SKILL.md but nowhere now: " + ", ".join(miss)) if miss else "all still in the core or references")
    return detail


def main():
    argv = sys.argv[1:]
    opt = {}
    for flag in ("--json", "--against"):
        if flag in argv:
            k = argv.index(flag)
            opt[flag] = argv[k + 1]
            argv = argv[:k] + argv[k + 2:]
    js = opt.get("--json")
    root = argv[0] if argv else os.path.dirname(HERE)
    lint(root)
    detail = lossless(root, opt["--against"]) if "--against" in opt else []
    width = max(len(n) for _, n, _ in out)
    for level, name, detail_ in out:
        print("%-4s  %-*s  %s" % (level, width, name, detail_))
    if detail:
        print("\nLost numbers (old line shown; keep the number, behind CORRECTED if it was wrong):")
        print("\n".join(detail))
    nf = sum(1 for lv, _, _ in out if lv == "FAIL")
    nw = sum(1 for lv, _, _ in out if lv == "WARN")
    print("\n%d FAIL, %d WARN" % (nf, nw))
    if js:
        with open(js, "w", encoding="utf-8") as f:
            json.dump([{"level": lv, "check": n, "detail": d} for lv, n, d in out], f, ensure_ascii=False, indent=1)
    return 1 if nf else 0


if __name__ == "__main__":
    sys.exit(main())
