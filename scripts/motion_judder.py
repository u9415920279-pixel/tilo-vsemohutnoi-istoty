"""Judder check for 24 fps video: how fast does the picture move, and for how long? (study 10, 2026-12-12; the note
learning/2026-12-12-judder-24fps.md is a project file, not bundled; rules: references/motion.md 3u)

  python -I motion_judder.py VIDEO [VIDEO ...] [--json OUT.json]

Per frame pair, decoded at 1/4 size in grey:
  - global shift (phase correlation over the whole frame) = camera pan / push at the frame edge
  - local speed: phase correlation in a 4 x 6 grid of blocks (blocks with a grey std under 2.0 levels at 1/4 size are skipped: a low-contrast haze or cloud deck can PASS
    unseen, so confirm a hazy shot with eyes); p90 over blocks = the fast parts
Speeds are full-frame pixels per frame. Stretches count only when they last >= 0.5 s (cuts and flashes are spikes).

Limits (frame-width terms, so they work for 1080x1920 Shorts and 1920x1080 longs):
  SOFT = the 7-second rule (RED, Sony; Chapiro et al. 2019: a 7-s pan = 4.7 deg/s = the upper bound of acceptable
         24 Hz judder in cinema): one frame width per 7 s = width / (7 * fps) px per frame (6.4 px on a 1080-wide Short)
  HARD = 2.5 x SOFT (16 px on a 1080-wide Short = 4.7 deg/s on a phone held at 30 cm, 1080 px ~ 13 deg)
Phones are brighter than cinema (judder rises with luminance), and a 60 or 90 Hz screen shows 24 fps unevenly
(3:2 cadence: a 12 Hz stutter on top).
The limits are angular speeds written in pixels, so they hold for motion in ANY direction (a vertical drift in a
9:16 frame is measured against the same number; the script takes the length of the motion vector).

What to do with the result (references/motion.md 3u):
  PASS   no stretch >= 0.5 s above SOFT: nothing to do.
  WARN   a stretch above SOFT but under HARD: SOFT is the target for sustained motion; shorten or slow the stretch
         if it is the subject, and look at it at phone size.
  CHECK  a stretch above HARD: fix it. Pick one: slow the move or spread it over more time; draw point sources as
         streaks along the motion; or make that Short at 30 fps (30 divides 60, 90 and 120 Hz evenly, so the 3:2
         stutter goes and each step is 0.8x as long; 24 divides only 48, 120 and 144).
Flashes, cuts and whips shorter than 0.5 s do not count.

Output: one line per video
  VERDICT name: SECONDS s @ FPS fps, median motion X px/fr; > soft S: T s; > hard H: T s
then up to 5 lines "hard A-B s (~N px/fr)" with the stretches to look at. --json writes, per video: size, fps,
seconds, soft_px, hard_px, local_median, global_median, soft_runs and hard_runs as [start_s, end_s, median px/fr],
soft_total, hard_total, verdict.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import json
import subprocess
import sys

import numpy as np


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,r_frame_rate", "-of", "json", path],
                         capture_output=True, text=True).stdout
    s = json.loads(out)["streams"][0]
    num, den = s["r_frame_rate"].split("/")
    return int(s["width"]), int(s["height"]), float(num) / float(den)


def frames(path, w, h):
    cmd = ["ffmpeg", "-v", "error", "-i", path, "-vf", f"scale={w}:{h}:flags=area,format=gray", "-f", "rawvideo", "-"]
    p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
    n = w * h
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(h, w).astype(np.float32)
    p.wait()


def win(h, w):
    return np.outer(np.hanning(h), np.hanning(w)).astype(np.float32)


def phase_shift(a, b, wnd):
    """Sub-pixel shift of b relative to a, and the correlation peak (confidence)."""
    A = np.fft.rfft2((a - a.mean()) * wnd)
    B = np.fft.rfft2((b - b.mean()) * wnd)
    R = A * np.conj(B)
    R /= np.maximum(np.abs(R), 1e-6)
    r = np.fft.irfft2(R, s=a.shape)
    i = np.unravel_index(np.argmax(r), r.shape)
    hh, ww = r.shape
    dy, dx = i

    def ref(c_m, c_0, c_p):
        d = c_m - 2 * c_0 + c_p
        return 0.0 if abs(d) < 1e-9 else 0.5 * (c_m - c_p) / d
    oy = ref(r[(dy - 1) % hh, dx], r[dy, dx], r[(dy + 1) % hh, dx])
    ox = ref(r[dy, (dx - 1) % ww], r[dy, dx], r[dy, (dx + 1) % ww])
    dy, dx = dy + oy, dx + ox
    if dy > hh / 2:
        dy -= hh
    if dx > ww / 2:
        dx -= ww
    return -dy, -dx, float(r[i])


def runs(series, lim, fps):
    over = series > lim
    out, i = [], 0
    while i < len(over):
        if over[i]:
            j = i
            while j < len(over) and over[j]:
                j += 1
            if j - i >= int(fps // 2):
                out.append((i / fps, j / fps, float(np.median(series[i:j]))))
            i = j
        else:
            i += 1
    return out


def measure(path):
    W0, H0, fps = probe(path)
    w, h = W0 // 4, H0 // 4
    sc = W0 / w
    gw = win(h, w)
    ny, nx = (6, 4) if H0 > W0 else (4, 6)
    by, bx = h // ny, w // nx
    bw = win(by, bx)
    prev, g, loc = None, [], []
    for f in frames(path, w, h):
        if prev is not None:
            dy, dx, pk = phase_shift(prev, f, gw)
            g.append(float(np.hypot(dy, dx)) * sc if pk > 0.1 else 0.0)
            sp = []
            for j in range(ny):
                for i in range(nx):
                    a = prev[j * by:(j + 1) * by, i * bx:(i + 1) * bx]
                    b = f[j * by:(j + 1) * by, i * bx:(i + 1) * bx]
                    if a.std() < 2.0 and b.std() < 2.0:
                        continue
                    y, x, p = phase_shift(a, b, bw)
                    if p > 0.15:
                        sp.append(float(np.hypot(y, x)) * sc)
            loc.append(float(np.percentile(sp, 90)) if sp else 0.0)
        prev = f
    loc, g = np.array(loc), np.array(g)
    soft = W0 / (7.0 * fps)
    hard = 2.5 * soft
    rs, rh = runs(loc, soft, fps), runs(loc, hard, fps)
    return dict(path=path, size=[W0, H0], fps=fps, seconds=len(loc) / fps, soft_px=soft, hard_px=hard,
                local_median=float(np.median(loc)), global_median=float(np.median(g)),
                soft_runs=rs, hard_runs=rh, soft_total=sum(b - a for a, b, _ in rs),
                hard_total=sum(b - a for a, b, _ in rh),
                verdict=("PASS" if not rs else "WARN" if not rh else "CHECK"))


def main():
    args = sys.argv[1:]
    out = None
    if "--json" in args:
        k = args.index("--json")
        out = args[k + 1]
        args = args[:k] + args[k + 2:]
    res = []
    for p in args:
        r = measure(p)
        res.append(r)
        name = p.replace("\\", "/").split("/")[-1]
        print(f"{r['verdict']:5s} {name}: {r['seconds']:.1f} s @ {r['fps']:.0f} fps, median motion "
              f"{r['local_median']:.1f} px/fr; > soft {r['soft_px']:.1f}: {r['soft_total']:.1f} s; "
              f"> hard {r['hard_px']:.1f}: {r['hard_total']:.1f} s")
        for a, b, m in r["hard_runs"][:5]:
            print(f"        hard {a:.1f}-{b:.1f} s (~{m:.0f} px/fr): slow it, motion-blur point sources, or 30 fps")
    if out:
        json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()
