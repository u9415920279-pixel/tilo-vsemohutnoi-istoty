r"""held_grain.py - held film grain + TPDF dither: the anti-banding fix for dark gradients that survives YouTube.

usage: python -I held_grain.py IN.mp4 OUT.mp4 [--from SECONDS] [--to SECONDS] [--rms 2.5] [--clump 1.5] [--hold 12] [--floor 0.35]
   or: from held_grain import HeldGrain
       g = HeldGrain(width, height)
       frame8 = g.finish(g.apply(frame_float_0_255, frame_index), frame_index)

Why (references/lookdev-night.md 3t; tested on a synthetic sky and two real night chunks after YouTube-like
encodes): per-frame grain makes banding WORSE after the encode (the codec chases the changing noise, then smooths
it and the bands come back). Grain that holds still is texture to the codec. One pattern held 12 frames cut CAMBI
5.5 -> 1.4 and 4.5 -> 0.8 (H.264 3 Mbit/s) and 12.4 -> 5.8 (VP9 2 Mbit/s), keeping 83-90 % of the stars.
Recipe: noise in 1.5 px gaussian clumps, rms 2.5 levels at weight 1; weight = max(4 L (1 - L), 0.35), so the darks
keep a floor; a new pattern every 12 frames; then TPDF dither of +-1 level and ROUND (do not truncate).
Only on a locked camera (or add it before a push, so that it moves with the picture): on a moving shot a held
pattern slides like a dirty window. Judge the result after a YouTube-like encode: av_check.py --cambi.
The file round trip uses accurate rounding in the scaler (without it each yuv -> rgb -> yuv trip darkened Y by
1.27 levels, with it 0.025: the measurement references/long-video.md 3r++ quotes rounded as 0.02) and writes the three BT.709 tags inside the filter chain. Audio is copied.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import json
import os
import subprocess
import sys

import numpy as np

SWS = "accurate_rnd+full_chroma_int"
LUMA = np.array([0.2126, 0.7152, 0.0722], np.float32)


def blur(x, sigma):
    """separable gaussian with wrap-around edges (numpy only; the wrap makes the pattern tileable)"""
    if sigma <= 0:
        return x
    r = max(1, int(3 * sigma + 0.5))
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / float(sigma)) ** 2)
    k = (k / k.sum()).astype(np.float32)
    for ax in (0, 1):
        x = sum(w * np.roll(x, s, axis=ax) for w, s in zip(k, range(-r, r + 1)))
    return x


class HeldGrain:
    def __init__(self, w, h, rms=2.5, clump=1.5, hold=12, floor=0.35, seed=7):
        self.w, self.h, self.rms, self.clump, self.hold, self.floor, self.seed = w, h, rms, clump, hold, floor, seed
        self.key, self.g = None, None

    def pattern(self, i):
        k = i // self.hold if self.hold > 0 else 0          # hold 0 = one static pattern
        if k != self.key:
            g = blur(np.random.default_rng(self.seed + k).standard_normal((self.h, self.w)).astype(np.float32),
                     self.clump)
            self.key, self.g = k, g / (g.std() + 1e-9) * self.rms
        return self.g

    def apply(self, x, i):
        """x: float32 H x W x 3 in 0..255 (display-referred). Returns x + grain, still float."""
        L = (x @ LUMA) / 255.0
        wgt = np.maximum(4.0 * L * (1.0 - L), self.floor)
        return x + (wgt * self.pattern(i))[..., None]

    @staticmethod
    def finish(x, i):
        """TPDF dither of +-1 level, then round to 8 bit"""
        rng = np.random.default_rng(1000 + i)
        x = x + rng.random(x.shape, np.float32) + rng.random(x.shape, np.float32) - 1.0
        return np.clip(np.round(x), 0, 255).astype(np.uint8)


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height,r_frame_rate", "-of", "json", path],
                         capture_output=True, text=True).stdout
    s = json.loads(out)["streams"][0]
    return int(s["width"]), int(s["height"]), s["r_frame_rate"]


def main():
    argv = sys.argv[1:]

    def val(flag, default):
        if flag in argv:
            k = argv.index(flag)
            x = float(argv[k + 1])
            del argv[k:k + 2]
            return x
        return default

    t0, rms, clump = val("--from", 0.0), val("--rms", 2.5), val("--clump", 1.5)
    t1 = val("--to", float("inf"))
    hold, floor = int(val("--hold", 12)), val("--floor", 0.35)
    if len(argv) != 2:
        print(__doc__)
        return 2
    src, dst = argv
    w, h, rate = probe(src)
    num, den = rate.split("/")
    fps = float(num) / float(den)
    g = HeldGrain(w, h, rms, clump, hold, floor)
    dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf",
                            "scale=in_color_matrix=bt709:in_range=tv:flags=" + SWS, "-f", "rawvideo", "-pix_fmt",
                            "rgb24", "-"], stdout=subprocess.PIPE)
    root, ext = os.path.splitext(dst)
    tmp = root + ".tmp" + (ext or ".mp4")
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (w, h),
                            "-r", rate, "-i", "-", "-i", src, "-map", "0:v:0", "-map", "1:a?", "-vf",
                            "scale=out_color_matrix=bt709:out_range=tv:flags=" + SWS + ",format=yuv420p,"
                            "setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv",
                            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-c:a", "copy", tmp],
                           stdin=subprocess.PIPE)
    n, i = w * h * 3, 0
    while True:
        buf = dec.stdout.read(n)
        if len(buf) < n:
            break
        x = np.frombuffer(buf, np.uint8).reshape(h, w, 3)
        if t0 <= i / fps < t1:
            x = g.finish(g.apply(x.astype(np.float32), i), i)
        enc.stdin.write(x.tobytes())
        i += 1
    dec.wait()
    enc.stdin.close()
    if enc.wait() != 0:
        print("ffmpeg failed:", dst)
        return 1
    os.replace(tmp, dst)
    print("held grain on %d frames from %.2f s (rms %.1f, clump %.1f px, hold %d, floor %.2f) -> %s"
          % (i, t0, rms, clump, hold, floor, dst))
    return 0


if __name__ == "__main__":
    sys.exit(main())
