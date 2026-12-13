r"""saysee.py - say-see check for a narrated video: does each visible event land on the word that names it?

usage: python -I saysee.py PLAN.json [--lead 3.0] [--lag 1.0]

PLAN.json (wav paths are relative to the plan file):
  {"voice":  [["voice/l01.wav", 12.4], ...],      narration lines as wavs, each with its start time in the video (s)
   "lines":  ["First line as text.", ...],        the same lines as text, in the same order
   "events": [{"name": "supernova flash", "t": 131.2, "line": 10, "phrase": "explodes"}, ...]}
  an event = something the viewer sees at video time t; "line" is 1-based; "phrase" = the word(s) that name it.

The rule (references/long-video.md 3r++, tested on Long #1): the picture may LEAD the word by up to 3 s, and must
never LAG it by more than 1 s. A viewer who hears "the sky turned red" over a sky that is still black stops
trusting the picture; the same sky turning red two seconds before the words feels like the film knows where it goes.
Word onsets are estimated, not recognised: the syllables of the line are spread over the VOICED time of its wav
(silences found from a 20-ms RMS envelope are skipped). That puts a word within about 0.3 s on Kokoro lines, good
enough for a +-1 s rule; check a borderline case by ear. Markup like [word](phonemes) and | pauses is stripped.
Prints a table of offsets (picture - word, + = picture late); exit 1 if any event is outside the window.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import json
import os
import re
import sys
import wave

import numpy as np


def clean(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)          # [word](phonemes) -> word
    return s.replace("|", " ")


def syl(w):
    w = re.sub(r"[^a-z0-9]", "", w.lower())
    if not w:
        return 0
    if w.isdigit():
        return 2
    n = len(re.findall(r"[aeiouy]+", w))
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(n, 1)


def word_times(path, t0, text):
    """[(word, onset time in the video)] for one narration line"""
    with wave.open(path) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    if ch > 1:
        x = x.reshape(-1, ch).mean(1)
    hop = int(0.02 * sr)
    rms = np.sqrt(np.convolve(x ** 2, np.ones(hop) / hop, "same"))[::hop]
    db = 20 * np.log10(rms + 1e-6)
    voiced = db > db.max() - 38
    cum = np.cumsum(voiced) * 0.02                        # voiced seconds up to each 20-ms frame
    words = [wd for wd in clean(text).split() if syl(wd)]
    s = np.array([syl(wd) for wd in words], float)
    start = np.concatenate([[0], np.cumsum(s)[:-1]]) / s.sum() * cum[-1]
    idx = np.searchsorted(cum, start + 1e-3)
    return [(wd, t0 + k * 0.02) for wd, k in zip(words, idx)]


def phrase_time(wt, phrase):
    norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
    words = [norm(w) for w, _ in wt]
    p = [norm(w) for w in phrase.split()]
    for k in range(len(words) - len(p) + 1):
        if words[k:k + len(p)] == p:
            return wt[k][1]
    return None


def main():
    argv = sys.argv[1:]

    def val(flag, default):
        if flag in argv:
            k = argv.index(flag)
            x = float(argv[k + 1])
            del argv[k:k + 2]
            return x
        return default

    lead, lag = val("--lead", 3.0), val("--lag", 1.0)
    if len(argv) != 1:
        print(__doc__)
        return 2
    base = os.path.dirname(os.path.abspath(argv[0]))
    with open(argv[0], encoding="utf-8") as f:
        plan = json.load(f)
    cache, rows, bad = {}, [], 0
    for ev in plan["events"]:
        i = int(ev["line"]) - 1
        if i not in cache:
            path, t0 = plan["voice"][i]
            cache[i] = word_times(path if os.path.isabs(path) else os.path.join(base, path), float(t0),
                                  plan["lines"][i])
        wd = phrase_time(cache[i], ev["phrase"])
        if wd is None:
            rows.append((ev["name"], float(ev["t"]), None, None, "FAIL  '%s' is not in line %d" % (ev["phrase"], i + 1)))
            bad += 1
            continue
        off = float(ev["t"]) - wd
        ok = -lead <= off <= lag
        bad += 0 if ok else 1
        rows.append((ev["name"], float(ev["t"]), wd, off, "PASS" if ok else
                     "FAIL  picture %s" % ("lags the word" if off > 0 else "leads by more than %.0f s" % lead)))
    print("%-28s %8s %8s %7s" % ("event", "picture", "word", "off s"))
    for name, t, wd, off, v in rows:
        print("%-28s %8.2f %8s %7s  %s" % (name[:28], t, "-" if wd is None else "%.2f" % wd,
                                          "-" if off is None else "%+.1f" % off, v))
    print("SAY-SEE %s (window: picture leads <= %.0f s, lags <= %.0f s; %d of %d events outside)"
          % ("FAIL" if bad else "PASS", lead, lag, bad, len(rows)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
