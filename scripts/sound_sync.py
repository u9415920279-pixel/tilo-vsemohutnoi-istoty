r"""Does every visible event have its own sound? (Ben Burtt, WALL-E: "put a sound with everything", sound and picture
built together; in a voiceless Short the sound is the only voice the event has.)

usage: python -I sound_sync.py SOUND.wav BEATS.json [--silent key1,key2] [--skip key1,key2] [--win 0.25]
SOUND.wav: PCM 16, 24 or 32 bit (loudnorm.py writes 24-bit), any rate, mono or stereo. BEATS.json: a Short's
{"events": {name: t}}; for a long video write one from the say-see plan ({"events": {name: t}} with the same t).

For each beats.json event (events: {name: t}) it measures, around t:
- onset: the strongest spectral-flux peak in [t - 0.12, t + win] divided by the median flux of the 4 s around it
  (a clear new sound gives >= 3; < 2 = nothing new starts there);
- jump: level of the 0.5 s after t minus the 0.5 s before, in the PHONE band 300-4000 Hz (dB);
- jump2: the 1.5 s after t + 0.5 minus the 1 s before (a sound that builds with a slow event);
- lag: where the onset peak sits relative to t (ms). Sound that lands > 80 ms late reads as out of sync.
Events listed in --silent are MEANT to be quiet (e.g. a glow seen before its sound could arrive): they pass when the
level drops or stays low (jump <= +2 dB) and no onset >= 3 starts. A hit after a breath (>= 8 dB dip in the
0.6 s before, then >= +6 dB over the dip) counts as the event's own sound: build -> silence -> hit. --skip ignores bookkeeping events (cut, clock).
Exit 1 if an event has no sound of its own.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import json
import sys
import wave

import numpy as np


def load(path):
    with wave.open(path) as w:
        sr, ch, n, sw = w.getframerate(), w.getnchannels(), w.getnframes(), w.getsampwidth()
        raw = w.readframes(n)
    if sw == 2:
        x = np.frombuffer(raw, "<i2").astype(np.float64) / 32768
    elif sw == 3:                                   # 24-bit PCM: little-endian 3-byte words, sign-extended
        b = np.frombuffer(raw, np.uint8).reshape(-1, 3).astype(np.int32)
        v = b[:, 0] | (b[:, 1] << 8) | (b[:, 2] << 16)
        x = np.where(v >= 1 << 23, v - (1 << 24), v).astype(np.float64) / 8388608
    elif sw == 4:
        x = np.frombuffer(raw, "<i4").astype(np.float64) / 2147483648
    else:
        raise SystemExit(f"{path}: {8 * sw}-bit WAV not supported (use 16, 24 or 32-bit PCM)")
    if ch > 1:
        x = x.reshape(-1, ch).mean(1)
    return x, sr


def flux_env(x, sr, hop=0.01, nfft=2048):
    h = int(hop * sr)
    win = np.hanning(nfft)
    frames = range(0, max(1, len(x) - nfft), h)
    prev = None
    out = []
    for i in frames:
        m = np.log1p(30 * np.abs(np.fft.rfft(x[i:i + nfft] * win)))
        out.append(0.0 if prev is None else float(np.maximum(m - prev, 0).sum()))
        prev = m
    return np.array(out), hop, nfft / 2 / sr


def main(argv):
    x, sr = load(argv[0])
    B = json.load(open(argv[1], encoding="utf-8"))
    opt = lambda k, d="": argv[argv.index(k) + 1] if k in argv else d  # noqa: E731
    silent = set(filter(None, opt("--silent").split(",")))
    skip = set(filter(None, opt("--skip", "cut,clock,card,label,lapse,realtime,jump").split(",")))
    win = float(opt("--win", "0.25"))
    ev = sorted(((k, float(v)) for k, v in (B.get("events") or {}).items() if k not in skip), key=lambda e: e[1])
    # level in the phone band: a phone speaker plays little below ~300 Hz, so a sub rumble alone is a silent event
    X = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / sr)
    X[(f < 300) | (f > 4000)] = 0
    xh = np.fft.irfft(X, len(x))
    F, hop, off = flux_env(x, sr)
    t_f = np.arange(len(F)) * hop + off

    def level(t0, t1):
        a, b = max(0, int(t0 * sr)), min(len(xh), int(t1 * sr))
        return 20 * np.log10(np.sqrt(np.mean(xh[a:b] ** 2)) + 1e-9) if b > a else -99

    bad = 0
    print("%-10s %6s %6s %7s %7s  %s" % ("event", "t", "onset", "lag ms", "jump dB", "verdict"))
    for k, t in ev:
        near = (t_f >= t - 2) & (t_f <= t + 2)
        ref = np.median(F[near]) + 1e-9 if near.any() else 1e-9
        w = (t_f >= t - 0.12) & (t_f <= t + win)
        if not w.any():
            continue
        i = np.argmax(np.where(w, F, -1))
        onset = F[i] / ref
        lag = (t_f[i] - t) * 1000
        jump = level(t, t + 0.5) - level(t - 0.5, t)
        jump2 = level(t + 0.5, t + 2.0) - level(t - 1.0, t)   # a sound that builds with a slow event
        dip = min(level(a0, a0 + 0.2) for a0 in np.arange(t - 0.6, t - 0.19, 0.1))   # a breath just before?
        breath = level(t - 1.2, t - 0.6) - dip >= 8 and level(t, t + 0.5) - dip >= 6
        if k in silent:
            ok = jump <= 2 and onset < 3
            verdict = "silent as meant" if ok else "MEANT SILENT, but a sound starts here"
        elif onset >= 3 or jump >= 6:
            ok = True
            verdict = "own sound" + ("  (late: %.0f ms)" % lag if lag > 80 else "")
        elif breath:
            ok = True
            verdict = "hit after a breath (%.0f dB dip before)" % (level(t - 1.2, t - 0.6) - dip)
        elif onset >= 2 or jump >= 3:
            ok = True
            verdict = "weak - a phone may miss it"
        elif jump2 >= 6:
            ok = True
            verdict = "builds with it (+%.0f dB over 2 s, no clear start)" % jump2
        else:
            ok = False
            verdict = "NO SOUND OF ITS OWN"
        bad += (not ok)
        print("%-10s %6.2f %6.1f %7.0f %+7.1f  %s" % (k, t, onset, lag, jump, verdict))
    print("sound_sync: %d event(s) without their own sound" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
