r"""Caption lint for voiceless Shorts (owner 2026-12-12: no narration, captions carry the facts).

usage: python -I caption_lint.py CAPS.json [--beats beats.json] [--hit T ...] [--dur D]

Why (study note learning/2026-12-12-voiceless-shorts.md, a project file, not bundled; rules: references/shorts.md 1c):
- Eye tracking (Szarkowska & Gerber-Moron 2018, PLoS ONE): with a subtitle on screen viewers spend ~40-60 % of its
  display time reading it, i.e. NOT looking at the picture. Comprehension was the same at 12, 16 and 20 cps; slow
  subtitles were RE-READ (2 of 3 at 12 cps vs 1 in 5 at 20 cps). So: enough time to read once, then get out of the way.
- Same-language captions: up to ~15 cps (180 wpm) is the broadcast norm; 17-20 cps works for fluent readers, but our
  feed is international (many non-native English readers) -> aim <= 15 cps, never above 17.
- The picture must own the big moments: no caption may START or CHANGE from 0.5 s before a hit to 1.0 s after it
  (HIT_LEAD, HIT_FREE below), and some seconds of the Short should be text-free so the spectacle is watched, not read.

Checks per caption: cps (chars incl. spaces, no newlines / display s), lines <= 3, the widest line measured in pixels
with film_finish's own font (Segoe UI Semibold 56 px at 1080 wide; wider than 1000 px gets shrunk = WARN), display >= 1.2 s,
held-too-long (display > 2.6x the 15-cps reading time and > 4 s -> invites re-reading), gaps < 0.15 s (flicker).
Hits: a new caption must not APPEAR from 0.5 s before a hit to 1.0 s after it (an onset pulls the eye; a caption already
read does not). "Text sets up, picture pays off": put the line before the event, or after the first second of it.
Line breaks: a non-final line must not end on an article, preposition, conjunction or possessive ("over the /
horizon" splits a phrase; eye tracking: viewers prefer syntactic breaks, Gerber-Moron & Szarkowska 2018 JEMR).
Hits come from --hit T or from beats.json events whose name contains a HIT_KEYS word. Coverage is printed (no rule).
Exit 1 on any FAIL.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import json
import sys

CPS_OK, CPS_MAX = 15.0, 17.0
LINES_MAX, MIN_DUR = 3, 1.2
CAP_FONT, CAP_PX, CAP_FIT = r"C:\Windows\Fonts\seguisb.ttf", 56, 1000   # film_finish.caption_masks: 1080 - 2 x 40 margin
HOLD_X, HOLD_MIN = 2.6, 4.0
HIT_LEAD, HIT_FREE = 0.5, 1.0
HIT_KEYS = ("impact", "hit", "explosion", "flash", "seiche", "beads", "reveal", "glow", "shake", "erupt", "blast")

WEAK_END = {"the", "a", "an", "of", "in", "on", "at", "to", "over", "into", "from", "by", "with", "for", "and",
            "or", "but", "its", "their", "our", "his", "her", "my", "your", "this", "that", "these", "those",
            "today's", "is", "are", "was", "were"}


def line_px(lines):
    try:
        from PIL import ImageFont
        f = ImageFont.truetype(CAP_FONT, CAP_PX)
        return max(f.getlength(x) for x in lines)
    except Exception:
        return None


def main(argv):
    if not argv or argv[0].startswith("-"):
        print(__doc__)
        return 2
    caps = json.load(open(argv[0], encoding="utf-8"))
    hits, dur = [], None
    if "--beats" in argv:
        B = json.load(open(argv[argv.index("--beats") + 1], encoding="utf-8"))
        dur = float(B.get("dur", 0)) or None
        for k, v in (B.get("events") or {}).items():
            if any(b in k for b in HIT_KEYS):
                hits.append((k, float(v)))
    for i, a in enumerate(argv):
        if a == "--hit":
            hits.append(("hit", float(argv[i + 1])))
        if a == "--dur":
            dur = float(argv[i + 1])
    fails = warns = 0
    print("%-6s %-6s %5s %5s %5s  %s" % ("t0", "t1", "cps", "hold", "lines", "text"))
    prev_t1 = None
    covered = 0.0
    for c in caps:
        t0, t1 = max(float(c["t0"]), 0.0), float(c["t1"])
        txt = c["text"]
        lines = txt.split("\n")
        n = len(txt.replace("\n", " "))
        d = t1 - t0
        cps = n / d if d > 0 else 99
        hold = d / (n / CPS_OK)
        covered += max(d, 0)
        notes = []
        if cps > CPS_MAX:
            notes.append("FAIL fast %.1f cps" % cps); fails += 1
        elif cps > CPS_OK:
            notes.append("WARN %.1f cps (international feed: <= %.0f)" % (cps, CPS_OK)); warns += 1
        if len(lines) > LINES_MAX:
            notes.append("FAIL %d lines" % len(lines)); fails += 1
        px = line_px(lines)
        if px is not None and px > CAP_FIT:
            notes.append("WARN widest line %d px > %d: film_finish shrinks the font" % (px, CAP_FIT)); warns += 1
        for ln in lines[:-1]:
            w = ln.strip().split()[-1].lower().strip(",.:;") if ln.strip() else ""
            if w in WEAK_END and not ln.rstrip().endswith((",", ".", ":", ";")):
                notes.append("WARN line ends on '%s': break at the phrase" % w); warns += 1
        if d < MIN_DUR:
            notes.append("FAIL only %.2f s" % d); fails += 1
        if hold > HOLD_X and d > HOLD_MIN:
            notes.append("WARN held %.1fx the reading time (re-reading, steals the picture)" % hold); warns += 1
        for k, h in hits:
            if h - HIT_LEAD <= float(c["t0"]) < h + HIT_FREE:
                notes.append("WARN appears %+.2f s from '%s' (%.2f): set it up before, or wait %.1f s" % (float(c["t0"]) - h, k, h, HIT_FREE))
                warns += 1
        if prev_t1 is not None and 0 < t0 - prev_t1 < 0.149:
            notes.append("WARN %.2f s gap (flicker)" % (t0 - prev_t1)); warns += 1
        prev_t1 = t1
        print("%-6.2f %-6.2f %5.1f %5.1f %5d  %s%s" % (float(c["t0"]), t1, cps, hold, len(lines), txt.replace("\n", " / ")[:60],
                                                     ("\n" + " " * 34 + "; ".join(notes)) if notes else ""))
    if dur:
        cov = covered / dur
        free = dur - covered
        print("text on screen %.0f %% of %.1f s (text-free %.1f s)" % (100 * cov, dur, free))
    if hits:
        print("hits:", ", ".join("%s %.2f" % h for h in hits))
    print("caption_lint: %d FAIL, %d WARN" % (fails, warns))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
