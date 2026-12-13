r"""loudnorm.py - two-pass EBU R128 loudness normalisation; a video stream, if there is one, is copied untouched.

usage: python -I loudnorm.py IN.mp4|IN.wav OUT.mp4|OUT.wav [--target -14] [--tp -1.5]

Pass 1 measures (ffmpeg loudnorm, print_format=json). Pass 2 applies the measured values with linear=true: one gain
for the whole mix, so its dynamics stay (no pumping). If the true-peak ceiling stops that gain short of the target,
a light limiter goes in front and both passes run again. The result is measured once more and printed.
Why -1.5: AAC overshoots, so asking for a true peak of -1.5 dBTP lands under -1.0 after the encode (tested,
references/sound-voice.md 3c). An MP4 out gets AAC 256 kbit/s at 48 kHz; a WAV out stays PCM (24 bit, 48 kHz), for a
mix that is muxed later. Always re-measure the final encoded file (scripts/av_check.py): loudness is judged on what
the platform receives. Exit 1 if the result is more than 0.5 LU off the target or its true peak is more than 0.2 dB
above the request.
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
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def measure(src, target, tp, pre=""):
    f = pre + "loudnorm=I=%s:TP=%s:LRA=11:print_format=json" % (target, tp)
    r = run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-vn", "-af", f, "-f", "null", "-"])
    m = re.findall(r'\{[^{}]*"input_i"[^{}]*\}', r.stderr)
    if not m:
        sys.exit(r.stderr[-2000:])
    return json.loads(m[-1])


def has_video(src):
    r = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_type", "-of",
             "csv=p=0", src])
    return "video" in r.stdout


def main():
    a = sys.argv[1:]
    if len(a) < 2 or a[0].startswith("-"):
        print(__doc__)
        return 2
    src, dst = a[0], a[1]
    target = a[a.index("--target") + 1] if "--target" in a else "-14"
    tp = a[a.index("--tp") + 1] if "--tp" in a else "-1.5"
    m = measure(src, target, tp)
    print("IN   I %s LUFS  TP %s dBTP  LRA %s" % (m["input_i"], m["input_tp"], m["input_lra"]), flush=True)
    root, ext = os.path.splitext(dst)
    tmp = root + ".tmp" + ext
    wav_out = ext.lower() == ".wav"
    ok = False
    limiter = "alimiter=limit=%.4f:attack=1:release=60:level=false," % 10 ** ((float(tp) - 6.0) / 20)
    # linear first (keeps the mix's dynamics); if the true-peak ceiling stops it short, a light limiter before it
    for pre in ("", limiter):
        mm = measure(src, target, tp, pre)
        f = (pre + "loudnorm=I=%s:TP=%s:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:"
             "offset=%s:linear=true" % (target, tp, mm["input_i"], mm["input_tp"], mm["input_lra"],
                                        mm["input_thresh"], mm["target_offset"]))
        if wav_out:
            out = ["-vn", "-af", f, "-ar", "48000", "-c:a", "pcm_s24le"]
        elif has_video(src):
            out = ["-map", "0:v:0", "-map", "0:a:0", "-c:v", "copy", "-af", f, "-ar", "48000", "-c:a", "aac", "-b:a",
                   "256k", "-movflags", "+faststart"]
        else:
            out = ["-vn", "-af", f, "-ar", "48000", "-c:a", "aac", "-b:a", "256k"]
        r = run(["ffmpeg", "-hide_banner", "-y", "-i", src] + out + [tmp])
        if r.returncode:
            sys.exit(r.stderr[-2000:])
        o = measure(tmp, target, tp)
        print("OUT  I %s LUFS  TP %s dBTP  LRA %s%s" % (o["input_i"], o["input_tp"], o["input_lra"],
                                                     "  (limiter first)" if pre else ""), flush=True)
        if abs(float(o["input_i"]) - float(target)) <= 0.5 and float(o["input_tp"]) <= float(tp) + 0.2:
            ok = True
            break
    os.replace(tmp, dst)
    if not ok:
        print("NOT ON TARGET: look at the mix (too dynamic, or peaks far above the body)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
