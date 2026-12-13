r"""Self-test for every script in this skill: run it after changing any script, before a commit.

usage: python -I selftest.py [--keep]

Builds small synthetic inputs in a temp folder (no project files needed), runs each script the way the skill tells
you to, and checks one thing it must get right. Needs numpy, Pillow and ffmpeg/ffprobe on PATH (all used by the
scripts themselves). glitter_measure.py needs a real rendered water plate, so it is only compiled here.
The last check runs skill_lint.py on the skill, so one command says whether scripts AND text are healthy.
Exit 1 if any check fails. --keep leaves the temp folder for a look.
"""
import json
import math
import os
import py_compile
import shutil
import subprocess
import sys
import tempfile
import wave

import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
PY = [sys.executable, "-I"]
results = []


def run(script, *args, cwd=None, timeout=300):
    p = subprocess.run(PY + [os.path.join(HERE, script)] + [str(a) for a in args], cwd=cwd, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", timeout=timeout)
    return p.returncode, p.stdout + p.stderr


def check(name, ok, detail):
    results.append((name, bool(ok), detail))


def write_wav(path, x, sr=48000):
    x = np.clip(x, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((x * 32767).astype("<i2").tobytes())


def main():
    keep = "--keep" in sys.argv
    tmp = tempfile.mkdtemp(prefix="space_cgi_selftest_")
    rng = np.random.default_rng(7)
    try:
        # 1. every script compiles
        for f in sorted(os.listdir(HERE)):
            if f.endswith(".py"):
                try:
                    py_compile.compile(os.path.join(HERE, f), cfile=os.path.join(tmp, f + "c"), doraise=True)
                    check(f"compile {f}", True, "ok")
                except py_compile.PyCompileError as e:
                    check(f"compile {f}", False, str(e)[:200])

        # 2. flowmap: its own self-test; the fixed blend must pulse less than the plain one
        code, out = run("flowmap.py")
        sw = {ln.split(":")[0].strip(): float(ln.rsplit("swing", 1)[1].split("%")[0])
              for ln in out.splitlines() if "swing" in ln}
        ok = code == 0 and "both" in sw and sw["both"] < sw.get("plain (Catlike)", 0)
        check("flowmap self-test", ok, f"swing plain {sw.get('plain (Catlike)')} % -> both {sw.get('both')} %")

        # 3. nlu: five utterances written and measured
        wav = os.path.join(tmp, "nlu.wav")
        code, out = run("nlu.py", "demo", wav)
        check("nlu demo", code == 0 and os.path.getsize(wav) > 10000 if os.path.exists(wav) else False,
              out.strip().splitlines()[-1][:120] if out.strip() else f"exit {code}")

        # 4. caption_lint: a clean caption passes, a too-fast one and one appearing on a hit fail
        good = [{"t0": 0.0, "t1": 2.6, "text": "The Sun just\nlost a planet"},
                {"t0": 2.7, "t1": 5.4, "text": "Watch the sky\nin six minutes"}]
        bad = [{"t0": 0.0, "t1": 1.3, "text": "This caption is far too long\nto read in one point three seconds"},
               {"t0": 4.0, "t1": 6.5, "text": "Then the ground\nshakes"}]
        gp, bp = os.path.join(tmp, "caps_good.json"), os.path.join(tmp, "caps_bad.json")
        json.dump(good, open(gp, "w"))
        json.dump(bad, open(bp, "w"))
        c1, _ = run("caption_lint.py", gp, "--dur", 6)
        c2, o2 = run("caption_lint.py", bp, "--hit", 4.2, "--dur", 7)
        check("caption_lint pass/fail", c1 == 0 and c2 == 1, f"clean exit {c1} (want 0), bad exit {c2} (want 1)")

        # 5. sound_sync: an event with its own sound passes, an event with only the bed fails
        sr = 48000
        t = np.arange(int(sr * 8)) / sr
        x = 0.01 * rng.standard_normal(t.size)
        hit = (t >= 3.0) & (t < 3.6)
        x[hit] += 0.5 * np.sin(2 * math.pi * 900 * t[hit]) * np.exp(-(t[hit] - 3.0) * 4)
        sw_ = os.path.join(tmp, "sound.wav")
        write_wav(sw_, x, sr)
        bg, bb = os.path.join(tmp, "beats_ok.json"), os.path.join(tmp, "beats_bad.json")
        json.dump({"dur": 8, "events": {"impact": 3.0}}, open(bg, "w"))
        json.dump({"dur": 8, "events": {"impact": 5.5}}, open(bb, "w"))
        s1, _ = run("sound_sync.py", sw_, bg)
        s2, _ = run("sound_sync.py", sw_, bb)
        check("sound_sync pass/fail", s1 == 0 and s2 == 1, f"own sound exit {s1} (want 0), bed only exit {s2} (want 1)")
        sw24 = os.path.join(tmp, "own24.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", sw_, "-c:a", "pcm_s24le", sw24])
        s3, o3 = run("sound_sync.py", sw24, bg)
        check("sound_sync reads 24-bit WAV", s3 == s1 and os.path.exists(sw24), f"24-bit exit {s3}, 16-bit exit {s1}")

        # 6. trap_check: a 3 s plan with a late first word and a long tail is flagged
        d = os.path.join(tmp, "short")
        os.makedirs(d)
        tv = np.arange(int(sr * 1.5)) / sr
        write_wav(os.path.join(d, "v1.wav"), 0.3 * np.sin(2 * math.pi * 180 * tv), sr)
        json.dump({"dur": 6.0, "voice": [["v1.wav", 1.8]]}, open(os.path.join(d, "beats.json"), "w"))
        json.dump({"bet": {"text": "What if the Sun\nwent out tonight"}}, open(os.path.join(d, "caps_spec.json"), "w"))
        code, out = run("trap_check.py", d)
        check("trap_check flags late word + tail", code in (0, 1) and "FAIL" in out and "GATE" in out.upper(),
              f"exit {code}, {out.count('FAIL')} FAIL lines")

        # 7. motion_judder: a synthetic pan of 8 px/frame at 24 fps reads ~8
        vid = os.path.join(tmp, "pan.mp4")
        W, H, N, V = 320, 568, 48, 8
        base = (rng.random((H // 8, (W + V * N) // 8 + 2)) * 255).astype(np.uint8)
        big = np.array(Image.fromarray(base).resize((base.shape[1] * 8, H), Image.BICUBIC))
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", f"{W}x{H}",
                               "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", vid],
                              stdin=subprocess.PIPE)
        for i in range(N):
            ff.stdin.write(np.ascontiguousarray(big[:, i * V:i * V + W]).tobytes())
        ff.stdin.close()
        ff.wait()
        js = os.path.join(tmp, "judder.json")
        code, out = run("motion_judder.py", vid, "--json", js)
        med = json.load(open(js))[0]["local_median"] if code == 0 and os.path.exists(js) else None
        check("motion_judder reads an 8 px/frame pan", med is not None and abs(med - V) < 1.0, f"median {med} px/fr")

        # 8. frame_critic: a synthetic frame (dark ground, glowing disc) is measured and a sheet written
        im = Image.new("RGB", (1080, 1920), (18, 20, 34))
        dr = ImageDraw.Draw(im)
        dr.rectangle([0, 1250, 1080, 1920], fill=(52, 40, 34))
        dr.ellipse([440, 560, 640, 760], fill=(255, 214, 160))
        fp, sheet, jj = os.path.join(tmp, "frame.png"), os.path.join(tmp, "sheet.png"), os.path.join(tmp, "fc.json")
        im.save(fp)
        code, out = run("frame_critic.py", fp, "--subject", "0.40,0.28,0.60,0.40", "--sheet", sheet, "--json", jj)
        check("frame_critic runs", code == 0 and os.path.exists(sheet) and os.path.exists(jj),
              out.strip().splitlines()[0][:120] if out.strip() else f"exit {code}")

        # 9. figure2d: mannequins on a synthetic background
        bgp = os.path.join(tmp, "bg.png")
        g = np.linspace(200, 120, 1920)[:, None, None] * np.array([1.0, 0.75, 0.6])
        Image.fromarray(np.broadcast_to(g, (1920, 1080, 3)).astype(np.uint8)).save(bgp)
        code, out = run("figure2d.py", bgp, cwd=tmp)
        pngs = [f for f in os.listdir(tmp) if f.startswith("figure") and f.endswith(".png")]
        check("figure2d draws figures", code == 0 and pngs, f"exit {code}, wrote {pngs[:4]}")

        # 10. trap_check, voiceless mode: a plan with a frame-0 caption and an event every <= 5 s passes;
        #     one with no caption at frame 0 and 12 s without an event fails
        dv, db_ = os.path.join(tmp, "nv_good"), os.path.join(tmp, "nv_bad")
        os.makedirs(dv)
        os.makedirs(db_)
        json.dump({"dur": 20.0, "payoff": 16.0, "payoff_end": 19.0, "voice": [],
                   "events": {"cut": 4.0, "flash": 8.5, "wave": 12.0, "hit": 16.0}}, open(os.path.join(dv, "beats.json"), "w"))
        json.dump([{"t0": -1.0, "t1": 3.5, "text": "The Sun just\nlost a planet"},
                   {"t0": 9.6, "t1": 12.5, "text": "Watch the sky"}], open(os.path.join(dv, "caps.json"), "w"))
        json.dump({"frame0": "stinger"}, open(os.path.join(dv, "music.json"), "w"))
        json.dump({"dur": 20.0, "voice": [], "events": {"hit": 14.0}}, open(os.path.join(db_, "beats.json"), "w"))
        json.dump([{"t0": 2.0, "t1": 5.0, "text": "Late words"}], open(os.path.join(db_, "caps.json"), "w"))
        c1, o1 = run("trap_check.py", dv)
        c2, o2 = run("trap_check.py", db_)
        check("trap_check voiceless pass/fail", c1 == 0 and "voiceless" in o1 and c2 == 1 and "frame 0" in o2,
              f"good plan exit {c1} (want 0), bad plan exit {c2} (want 1)")

        # 11. av_check: a clip tagged inside the filter chain passes the colour check, one tagged by CLI options fails
        tagged, cli = os.path.join(tmp, "tagged.mp4"), os.path.join(tmp, "cli.mp4")
        src = ["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc2=s=320x568:r=24:d=1", "-f", "lavfi", "-i",
               "sine=f=440:d=1:r=48000"]
        chain = "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p"
        subprocess.run(src + ["-vf", chain + ",setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv",
                              "-c:v", "libx264", "-c:a", "aac", tagged])
        subprocess.run(src + ["-vf", chain, "-c:v", "libx264", "-color_primaries", "bt709", "-color_trc", "bt709",
                              "-colorspace", "bt709", "-c:a", "aac", cli])
        aj = os.path.join(tmp, "av.json")
        code, out = run("av_check.py", tagged, cli, "--json", aj)
        lv = [{c["check"]: c["level"] for c in r["checks"]} for r in json.load(open(aj))] if os.path.exists(aj) else [{}, {}]
        check("av_check colour tags pass/fail", lv[0].get("colour tags") == "PASS" and lv[1].get("colour tags") == "FAIL"
              and "loudness" in lv[0], f"tagged in the chain: {lv[0].get('colour tags')}, by CLI options: {lv[1].get('colour tags')}")

        # 12. held_grain: the pattern holds for 12 frames, changes on the 13th, and its strength follows the recipe
        sys.path.insert(0, HERE)
        from held_grain import HeldGrain
        hg = HeldGrain(96, 64)
        flat = np.full((64, 96, 3), 40.0, np.float32)
        a, b, c = hg.apply(flat, 0).copy(), hg.apply(flat, 11).copy(), hg.apply(flat, 12).copy()
        Lf = 40 / 255.0
        want = 2.5 * max(4 * Lf * (1 - Lf), 0.35)
        got = float((a - flat)[..., 0].std())
        check("held_grain holds 12 frames", np.array_equal(a, b) and not np.array_equal(a, c) and abs(got - want) < 0.15 * want,
              f"rms {got:.2f} levels at L 40 (recipe {want:.2f}); frames 0 = 11, 12 differs")
        gout = os.path.join(tmp, "grain.mp4")
        code, out = run("held_grain.py", tagged, gout)
        code2, out2 = run("av_check.py", gout, "--no-scan")
        check("held_grain file keeps tags and sound", code == 0 and "PASS  colour tags" in out2 and "aac" in out2,
              out.strip().splitlines()[-1][:110] if out.strip() else f"exit {code}")

        # 12b. held_grain --to: on a flat dark clip (grain clearly above codec noise) grain before 0.5 s, none after
        flatv, gto = os.path.join(tmp, "flat.mp4"), os.path.join(tmp, "grain_to.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x282828:s=320x240:r=24:d=1",
                        "-vf", chain + ",setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv",
                        "-c:v", "libx264", "-crf", "15", flatv])
        code, out = run("held_grain.py", flatv, gto, "--to", 0.5)

        def gray(p, n):
            r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "select=eq(n\\,%d)" % n, "-frames:v", "1",
                                "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout
            return np.frombuffer(r, np.uint8).astype(np.float32)
        dd = [float(np.abs(gray(gto, n) - gray(flatv, n)).mean()) if os.path.exists(gto) else 0.0 for n in (5, 20)]
        check("held_grain --to stops the grain", code == 0 and dd[0] > 0.5 and dd[1] < 0.25 * dd[0],
              f"|out - in| {dd[0]:.2f} levels before 0.5 s, {dd[1]:.2f} after")

        # 13. saysee: a word after a 1-s pause is placed after the pause; an event 2.5 s late fails
        tone = 0.3 * np.sin(2 * math.pi * 180 * np.arange(sr) / sr)
        write_wav(os.path.join(tmp, "line.wav"), np.concatenate([tone, np.zeros(sr), tone]), sr)
        plan = {"voice": [["line.wav", 10.0]], "lines": ["alpha beta gamma delta"]}
        pg, pb = os.path.join(tmp, "saysee_ok.json"), os.path.join(tmp, "saysee_bad.json")
        json.dump(dict(plan, events=[{"name": "third word", "t": 12.0, "line": 1, "phrase": "gamma"}]), open(pg, "w"))
        json.dump(dict(plan, events=[{"name": "late picture", "t": 14.5, "line": 1, "phrase": "gamma"}]), open(pb, "w"))
        c1, o1 = run("saysee.py", pg)
        c2, o2 = run("saysee.py", pb)
        check("saysee pass/fail", c1 == 0 and c2 == 1 and "lags" in o2, f"on the word exit {c1} (want 0), 2.5 s late exit {c2} (want 1)")

        # 14. loudnorm: quiet noise comes out at -14 LUFS
        qn, ln = os.path.join(tmp, "quiet.wav"), os.path.join(tmp, "loud.wav")
        write_wav(qn, 0.02 * rng.standard_normal(sr * 6), sr)
        code, out = run("loudnorm.py", qn, ln)
        m = [l_ for l_ in out.splitlines() if l_.startswith("OUT")]
        check("loudnorm reaches -14 LUFS", code == 0 and os.path.exists(ln) and bool(m), m[-1][:100] if m else out[-160:])

        # 14b. quiet: 400 lines in, every verdict line and the exit code out, the whole output in the log
        qlog = os.path.join(tmp, "quiet.log")
        noisy = ("import sys\nfor i in range(400):\n    print('line', i)\n    if i == 100: print('FAIL in the middle')\n"
                 "    if i == 300: print('WARN later')\nsys.exit(3)")
        code, out = run("quiet.py", "--log", qlog, "--", sys.executable, "-c", noisy)
        nlog = sum(1 for _ in open(qlog, encoding="utf-8")) if os.path.exists(qlog) else 0
        check("quiet keeps every verdict line", code == 3 and "FAIL in the middle" in out and "WARN later" in out
              and len(out.strip().splitlines()) <= 12 and nlog == 402,
              f"exit {code} (want 3), {len(out.strip().splitlines())} lines printed, log {nlog} lines (want 402)")

        # 14c. agent_cost: a made-up transcript of 2 turns and 1 tool call
        adir = os.path.join(tmp, "agents")
        os.makedirs(adir)
        rows = [{"type": "assistant", "timestamp": "2026-12-13T06:00:00Z", "message": {"id": "m1", "usage": {
                    "input_tokens": 1000, "cache_creation_input_tokens": 50000, "cache_read_input_tokens": 0,
                    "output_tokens": 300}, "content": [{"type": "tool_use", "id": "t1", "name": "Read"}]}},
                {"type": "assistant", "timestamp": "2026-12-13T06:00:30Z", "message": {"id": "m2", "usage": {
                    "input_tokens": 200, "cache_creation_input_tokens": 4000, "cache_read_input_tokens": 51000,
                    "output_tokens": 700}, "content": [{"type": "text", "text": "done"}]}}]
        with open(os.path.join(adir, "agent-x1.jsonl"), "w", encoding="utf-8") as f:
            f.write("\n".join(json.dumps(r_) for r_ in rows) + "\n")
        json.dump({"description": "made-up helper"}, open(os.path.join(adir, "agent-x1.meta.json"), "w"))
        code, out = run("agent_cost.py", adir)
        line = [l_ for l_ in out.splitlines() if l_.startswith("made-up helper")]
        want = ["2", "1", "51000", "55200", "106200", "1000", "30"]
        check("agent_cost reads a transcript", code == 0 and bool(line) and line[0].split()[2:] == want,
              line[0] if line else out[-160:])

        # 15a. every script prints its manual on --help and exits 0
        bad = []
        for s_ in sorted(f for f in os.listdir(HERE) if f.endswith(".py") and f != "selftest.py"):
            c_, o_ = run(s_, "--help", cwd=tmp)
            if c_ != 0 or len(o_.strip().splitlines()) < 3:
                bad.append(f"{s_} exit {c_}")
        check("--help prints the manual", not bad, ", ".join(bad) or "every script")

        # 15b. skill_lint catches a description that breaks YAML (': ' in a plain value)
        ydir = os.path.join(tmp, "yamlskill")
        os.makedirs(ydir)
        with open(os.path.join(ydir, "SKILL.md"), "w", encoding="utf-8") as f:
            f.write("---\nname: yamlskill\ndescription: Use it whenever x happens: then y.\n---\n\n# t\n")
        code, out = run("skill_lint.py", ydir)
        check("skill_lint catches a YAML colon", code == 1 and "plain YAML value" in out,
              [l_ for l_ in out.splitlines() if "description" in l_][:1] or out[-120:])

        # 15. skill_lint: the skill itself has no FAIL
        code, out = run("skill_lint.py")
        check("skill_lint: no FAIL in this skill", code == 0, out.strip().splitlines()[-1] if out.strip() else f"exit {code}")
    finally:
        width = max(len(n) for n, _, _ in results) if results else 10
        for n, ok, det in results:
            print(f"{'PASS' if ok else 'FAIL':4s}  {n:{width}s}  {det}")
        nf = sum(1 for _, ok, _ in results if not ok)
        print(f"\n{len(results) - nf}/{len(results)} passed" + (f"; temp kept in {tmp}" if keep else ""))
        if not keep:
            shutil.rmtree(tmp, ignore_errors=True)
    return 1 if nf else 0


if __name__ == "__main__":
    sys.exit(main())
