r"""Self-test for every script in this skill: run it after changing any script, before a commit.

usage: python -I selftest.py [--keep]

Builds small synthetic inputs in a temp folder (no project files needed), runs each script the way the skill tells
you to, and checks one thing it must get right. Needs numpy, Pillow and ffmpeg/ffprobe on PATH (all used by the
scripts themselves). glitter_measure.py needs a real rendered water plate, so it is only compiled here.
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
