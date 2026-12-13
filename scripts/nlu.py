r"""Philae's "voice": short non-linguistic utterances (NLUs) that carry a feeling, no words.

Study 12-12 (learning/2026-12-12-machine-character.md, a project file, not bundled; rules: references/shorts.md 1d):
- Emotion cues are shared by speech and music (Juslin & Laukka 2003): joy = fast, high, wide range, bright, rising;
  sadness = slow, low, narrow, dull, falling, soft; fear = fast, high, irregular; a rising end = a question.
- Robot NLUs are read through the situation they occur in, and an aligned picture amplifies them (Read & Belpaeme
  2014); they are heard as prototypical emotion categories (2015). So: few, simple, each ON its picture beat.
- Our own timbre: a small glassy radio tone with a consonant tick, not a copy of any film robot.

  python -I nlu.py demo OUT.wav        -> the five utterances, 1 s apart, plus a measured cue table
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import sys

import numpy as np
from scipy.signal import butter, sosfilt

SR = 48000

# (duration s, f start Hz, f end Hz, amplitude) per syllable; gaps between syllables (s); brightness (low-pass Hz)
PRESETS = {
    "joy":      dict(syl=[(0.07, 1400, 1570, 0.8), (0.07, 1570, 1760, 0.9), (0.12, 1760, 2100, 1.0)],
                     gaps=[0.035, 0.035], bright=7000, vib=0.25),
    "uh-oh":    dict(syl=[(0.10, 1320, 1320, 0.9), (0.26, 1110, 880, 0.75)], gaps=[0.06], bright=4000, vib=0.15),
    "question": dict(syl=[(0.14, 990, 990, 0.7), (0.24, 990, 1480, 0.85)], gaps=[0.07], bright=5000, vib=0.2),
    "alarm":    dict(syl=[(0.045, f, f * 1.03, 0.7) for f in (2093, 2349, 1976, 2217, 2093, 2489)],
                     gaps=[0.025, 0.05, 0.02, 0.06, 0.03], bright=8000, vib=0.5),
    "tired":    dict(syl=[(0.30, 784, 740, 0.55), (0.55, 698, 587, 0.35)], gaps=[0.12], bright=2200, vib=0.1),
}


def lp(x, fc):
    return sosfilt(butter(2, min(fc, SR * 0.45), "low", fs=SR, output="sos"), x)


def bp(x, lo, hi):
    return sosfilt(butter(2, [lo, hi], "band", fs=SR, output="sos"), x)


def utter(kind, seed=0):
    """mono float array of one utterance"""
    p = PRESETS[kind]
    rng = np.random.default_rng(seed)
    parts = []
    for k, (d, f0, f1, a) in enumerate(p["syl"]):
        m = int(d * SR)
        tt = np.arange(m) / SR
        x = tt / d
        f = f0 * (f1 / f0) ** (x ** 1.3)                                   # glide in log-frequency, late-weighted
        f = f * 2 ** (p["vib"] / 12 * np.sin(2 * np.pi * 7.0 * tt))       # a small vibrato: alive, not a test tone
        ph = 2 * np.pi * np.cumsum(f) / SR
        tone = np.sin(ph) + 0.28 * np.sin(2 * ph + 0.3) + 0.10 * np.sin(3 * ph + 1.1)
        env = np.clip(tt / 0.008, 0, 1) * np.clip((d - tt) / 0.025, 0, 1) ** 0.7
        tick = bp(rng.standard_normal(m), 2500, 7000) * np.exp(-tt / 0.006) * 0.35    # a consonant at the onset
        parts.append(a * (tone * env + tick))
        if k < len(p["gaps"]):
            parts.append(np.zeros(int(p["gaps"][k] * SR)))
    y = lp(np.concatenate(parts), p["bright"])
    return 0.5 * y / np.max(np.abs(y))


# ------------------------------------------------------------------ measure what was made (not what was meant)
def f0_track(y, hop=0.005, win=0.03, fmin=300, fmax=3000):
    n, h = int(win * SR), int(hop * SR)
    out = []
    peak = np.max(np.abs(y))
    for i in range(0, len(y) - n, h):
        fr = y[i:i + n] * np.hanning(n)
        rms = np.sqrt(np.mean(fr ** 2))
        if rms < 0.06 * peak:
            out.append(np.nan)
            continue
        ac = np.fft.irfft(np.abs(np.fft.rfft(fr, 2 * n)) ** 2)[:n]
        lo, hi = int(SR / fmax), int(SR / fmin)
        k = lo + int(np.argmax(ac[lo:hi]))
        out.append(SR / k if ac[k] > 0.3 * ac[0] else np.nan)
    return np.array(out), hop


def measure(y):
    f0, hop = f0_track(y)
    v = ~np.isnan(f0)
    st = 12 * np.log2(f0[v] / 440.0)
    idx = np.nonzero(v)[0]
    last = idx[idx >= idx[-1] - int(0.12 / hop)]
    slope = np.polyfit(last * hop, 12 * np.log2(f0[last] / 440.0), 1)[0] if len(last) > 3 else 0.0
    env = np.convolve(np.abs(y), np.ones(int(0.01 * SR)) / int(0.01 * SR), "same")
    on = np.nonzero((env[1:] > 0.25 * env.max()) & (env[:-1] <= 0.25 * env.max()))[0]
    span = (idx[-1] - idx[0]) * hop + 0.05
    spec = np.abs(np.fft.rfft(y))
    fr = np.fft.rfftfreq(len(y), 1 / SR)
    return dict(f0=float(np.median(f0[v])), range_st=float(np.percentile(st, 95) - np.percentile(st, 5)),
                end_st_s=float(slope), syl_s=len(on) / span, dur=len(y) / SR,
                centroid=float((spec * fr).sum() / spec.sum()))


INTENT = {   # expected direction of each cue (Juslin & Laukka 2003 summary; rising end = question)
    "joy": "high pitch, fast, wide, bright, rising end",
    "uh-oh": "mid pitch, falling end",
    "question": "mid pitch, slow-ish, rising end",
    "alarm": "highest pitch, fastest, irregular",
    "tired": "lowest pitch, slowest, dull, falling end",
}


def main():
    if len(sys.argv) < 3 or sys.argv[1] != "demo":
        print(__doc__)
        return
    import wave
    gap = np.zeros(SR)
    ys, rows = [], []
    for i, kind in enumerate(PRESETS):
        y = utter(kind, seed=i)
        ys += [y, gap]
        m = measure(y)
        rows.append((kind, m))
        print("%-9s f0 %5.0f Hz  range %4.1f st  end %+6.1f st/s  %4.1f syl/s  centroid %5.0f Hz  %4.2f s   (%s)" % (
            kind, m["f0"], m["range_st"], m["end_st_s"], m["syl_s"], m["centroid"], m["dur"], INTENT[kind]))
    M = dict(rows)
    checks = [
        ("alarm highest pitch, tired lowest", M["alarm"]["f0"] == max(r["f0"] for _, r in rows) and
         M["tired"]["f0"] == min(r["f0"] for _, r in rows)),
        ("alarm fastest, tired slowest", M["alarm"]["syl_s"] == max(r["syl_s"] for _, r in rows) and
         M["tired"]["syl_s"] == min(r["syl_s"] for _, r in rows)),
        ("question and joy end rising", M["question"]["end_st_s"] > 5 and M["joy"]["end_st_s"] > 5),
        ("uh-oh and tired end falling", M["uh-oh"]["end_st_s"] < -5 and M["tired"]["end_st_s"] < -2),
        ("tired dullest", M["tired"]["centroid"] == min(r["centroid"] for _, r in rows)),
    ]
    for name, ok in checks:
        print("%-36s %s" % (name, "PASS" if ok else "FAIL"))
    y = np.concatenate(ys)
    st = np.stack([y, np.roll(y, 240)], 1)
    w = wave.open(sys.argv[2], "wb")
    w.setnchannels(2)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((np.clip(st, -1, 1) * 32767).astype(np.int16).tobytes())
    w.close()
    print("wrote", sys.argv[2])


if __name__ == "__main__":
    main()
