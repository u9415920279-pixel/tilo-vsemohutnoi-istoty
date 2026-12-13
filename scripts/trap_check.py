r"""trap_check.py - check the 'viewer trap' of a Short from its plan files, before the final render.

usage: python -I trap_check.py SHORT_DIR [--beats beats.json] [--caps caps.json] [--music music.json]
                               [--lines lines.json] [--voiceless]

Works for both kinds of Short. A plan with an empty or missing "voice" list is checked as VOICELESS (sound + captions,
the owner's rule for new Shorts since 2026-12-12); --voiceless forces that mode.

Plan files (a filled example with every key explained: assets/plan-template/):
  beats.json   "dur" (s); "events": {name: time_s} = every visible event; optional "payoff" (s, where the payoff
               starts) and "payoff_end" (s); "voice": [[wav, start_s], ...] for a narrated Short, [] for a voiceless one
  captions     voiceless: the list caption_lint.py reads, [{"t0", "t1", "text", "top"}, ...] (caps.json, or the only
               caps*.json holding a list, or --caps); narrated: caps_spec.json with "bet": {"text"} = the frame-0 text
  music.json   optional: "frame0" = the sound that starts at frame 0 (a stinger, a hit)

The four places where a Short leaks viewers:
  1 GATE      narrated: the first spoken word. Voiceless: a sound EVENT by 0.3 s and a caption on screen at frame 0
              that carries the surprise. Both: frame-0 text of 3-10 words (the swipe is decided in ~1-2 s)
  2 PROMISE   does the opening set an expectation with a destination (manual: counter / countdown / "watch the ...")
  3 PACE      narrated: gaps between lines and the share of the Short with voice. Voiceless: the longest stretch
              without a picture event (a turn every 3-5 s; a new caption alone is text, not a turn)
  4 LOOP      the tail after the payoff or the last word / caption (end abruptly); the payoff at 75-90 % of the length

Thresholds come from creator studies and our own Shorts, not from YouTube (references/shorts.md 1, 1b, 1c):
first word <= 0.5 s (fail > 1.5), voice gap <= 0.8 s (fail > 1.5 unless a deliberate hold with a visible change),
first sound event <= 0.3 s, a picture event every <= 5 s (fail > 8), tail <= 1.5 s (fail > 2.5), frame-0 text
3-10 words. LOOK lines are for your eyes. Prints "TRAP PASS|WARN|FAIL"; exit 1 on FAIL.
"""
if __name__ == "__main__":
    import sys as _sys
    if len(_sys.argv) > 1 and _sys.argv[1] in ("-h", "--help"):
        _enc = _sys.stdout.encoding or "utf-8"
        print(__doc__.encode(_enc, "replace").decode(_enc))
        _sys.exit(0)
import json
import os
import sys
import wave


def wav_dur(path):
    with wave.open(path, "rb") as w:
        return w.getnframes() / float(w.getframerate())


def verdict(v, ok, fail, lower_is_better=True):
    if lower_is_better:
        return "PASS" if v <= ok else ("FAIL" if v > fail else "WARN")
    return "PASS" if v >= ok else ("FAIL" if v < fail else "WARN")


def opt(name, default=None):
    return sys.argv[sys.argv.index(name) + 1] if name in sys.argv else default


def load(d, name):
    if not name:
        return None
    p = name if os.path.isabs(name) else os.path.join(d, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def find_caps(d):
    """(file name or None, note): caps.json, else the only caps*.json that holds a list"""
    lists = []
    for f in sorted(os.listdir(d)):
        if f.startswith("caps") and f.endswith(".json"):
            try:
                if isinstance(load(d, f), list):
                    lists.append(f)
            except ValueError:
                pass
    if "caps.json" in lists:
        return "caps.json", ""
    if len(lists) == 1:
        return lists[0], ""
    return None, ("several caption lists (%s): name one with --caps" % ", ".join(lists)) if lists else ""


def narrated(d, beats, dur, voice, bet, nw, out):
    spans = [(t, t + wav_dur(w)) for w, t in voice]
    first = spans[0][0]
    gaps = [(spans[i][1], spans[i + 1][0] - spans[i][1]) for i in range(len(spans) - 1)]
    pay = float(beats.get("payoff_end", 0.0))       # a picture payoff after the last word (optional key)
    tail = dur - max(spans[-1][1], pay)
    talk = sum(b - a for a, b in spans) / dur
    out.append(("1 GATE   first word at %.2f s" % first, verdict(first, 0.5, 1.5)))
    out.append(("1 GATE   frame-0 text %d words: '%s'" % (nw, bet), "PASS" if 3 <= nw <= 10 else "WARN"))
    for at, g in gaps:
        if g > 0.8:
            out.append(("3 PACE   %.2f s with no voice from %.2f s (needs a visible change there)" % (g, at),
                        verdict(g, 0.8, 1.5)))
    out.append(("3 PACE   voice covers %.0f %% of %.1f s" % (100 * talk, dur), verdict(talk, 0.7, 0.5, False)))
    out.append(("4 LOOP   tail after the %s %.2f s" % ("picture payoff" if pay > spans[-1][1] else "last word", tail),
                verdict(tail, 1.5, 2.5)))
    L = load(d, opt("--lines", "lines.json"))
    if L:
        if isinstance(L, dict):
            L = L.get("lines", list(L.values()))
        L = [x if isinstance(x, str) else x.get("text", "") for x in L]
        out.append(("4 LOOP   read it aloud: '...%s' -> '%s'" % (L[-1][-60:], L[0][:60]), "LOOK"))


def voiceless(d, beats, dur, caps, bet, nw, out):
    events = {k: float(v) for k, v in (beats.get("events") or {}).items() if isinstance(v, (int, float))}
    music = load(d, opt("--music", "music.json")) or {}
    early = sorted((t, k) for k, t in events.items() if t <= 0.3)
    if music.get("frame0"):
        out.append(("1 GATE   a sound event at frame 0 (music.json frame0: %s)" % music["frame0"], "PASS"))
    elif early:
        out.append(("1 GATE   first event '%s' at %.2f s: give it its own sound (sound_sync.py)" % (early[0][1], early[0][0]),
                    "PASS"))
    else:
        out.append(("1 GATE   no sound event by 0.3 s in the plan (music.json \"frame0\" or an event at <= 0.3 s): "
                    "a voiceless Short opens with a sound", "WARN"))
    if not bet:
        out.append(("1 GATE   no caption on screen at frame 0: the surprise must be readable there (t0 <= 0)", "FAIL"))
    else:
        out.append(("1 GATE   frame-0 text %d words: '%s'" % (nw, bet), "PASS" if 3 <= nw <= 10 else "WARN"))
    end = float(beats.get("payoff_end") or dur)
    if not events:
        out.append(("3 PACE   no \"events\" in the beats file: list every visible event with its time", "FAIL"))
    else:
        pts = [0.0] + sorted(set(t for t in events.values() if 0.0 < t < end)) + [end]
        onsets = [float(c["t0"]) for c in caps or []]
        longest, flagged = 0.0, False
        for a, b in zip(pts[:-1], pts[1:]):
            g = b - a
            longest = max(longest, g)
            if g > 5.0 + 1e-6:
                n = sum(1 for t in onsets if a < t < b)
                out.append(("3 PACE   %.1f s without a picture event from %.1f s (%d new captions inside: text is not "
                            "a turn)" % (g, a, n), verdict(g, 5.0, 8.0)))
                flagged = True
        if not flagged:
            out.append(("3 PACE   a picture event at least every %.1f s (%d events)" % (longest, len(pts) - 2), "PASS"))
    pay = beats.get("payoff")
    if pay is None:
        out.append(("4 LOOP   where does the payoff start? 75-90 %% of %.1f s = %.1f-%.1f s (add \"payoff\": seconds "
                    "to the beats file to have it checked)" % (dur, 0.75 * dur, 0.9 * dur), "LOOK"))
    else:
        share = float(pay) / dur
        out.append(("4 LOOP   payoff starts at %.1f s = %.0f %% of the length (75-90 %%)" % (float(pay), 100 * share),
                    "PASS" if 0.75 <= share <= 0.90 else "WARN"))
    last_cap = max([min(float(c["t1"]), dur) for c in caps or []] or [0.0])
    if beats.get("payoff_end") is not None:
        tail, what = dur - float(beats["payoff_end"]), "payoff"
    else:
        tail, what = dur - last_cap, "last caption"
    out.append(("4 LOOP   tail after the %s %.2f s" % (what, tail), verdict(tail, 1.5, 2.5)))
    if caps and len(caps) > 1:
        cs = sorted(caps, key=lambda c: c["t0"])
        out.append(("4 LOOP   read it as a loop: '...%s' -> '%s'" % (cs[-1]["text"].replace("\n", " ")[-60:],
                                                                    cs[0]["text"].replace("\n", " ")[:60]), "LOOK"))


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        print(__doc__)
        return 2
    d = sys.argv[1]
    beats = load(d, opt("--beats", "beats.json"))
    if beats is None:
        print("no beats file in", d)
        return 2
    dur = float(beats["dur"])
    voice = [(os.path.join(d, w), float(t)) for w, t in beats.get("voice") or []]
    is_voiceless = "--voiceless" in sys.argv or not voice
    missing = [w for w, _ in voice if not os.path.exists(w)]
    if missing and not is_voiceless:
        print("voice file not found: %s (%d of %d). If this Short lost its narration, check it with --voiceless."
              % (missing[0], len(missing), len(voice)))
        return 2
    out = []
    caps_name, note = (opt("--caps"), "") if opt("--caps") else find_caps(d)
    caps = load(d, caps_name)
    if note:
        out.append(("        " + note, "LOOK"))
    if isinstance(caps, list) and caps:
        first = min(caps, key=lambda c: c["t0"])
        bet = first["text"] if float(first["t0"]) <= 0.1 else ""
    else:
        caps = None
        bet = ((load(d, "caps_spec.json") or {}).get("bet") or {}).get("text", "")
    bet = bet.replace("\n", " ").strip()
    nw = len(bet.split())
    print("mode: %s Short, %.1f s%s" % ("voiceless" if is_voiceless else "narrated", dur,
                                       (", captions from " + caps_name) if caps else ""))
    if is_voiceless:
        voiceless(d, beats, dur, caps, bet, nw, out)
    else:
        narrated(d, beats, dur, voice, bet, nw, out)
    out.append(("2 PROMISE is there a counter, countdown or 'watch the ...' by 3 s? (check the frames)", "LOOK"))
    worst = "FAIL" if any(v == "FAIL" for _, v in out) else ("WARN" if any(v == "WARN" for _, v in out) else "PASS")
    for m, v in out:
        print("%-5s %s" % (v, m))
    print("TRAP", worst)
    return 1 if worst == "FAIL" else 0


if __name__ == "__main__":
    sys.exit(main())
