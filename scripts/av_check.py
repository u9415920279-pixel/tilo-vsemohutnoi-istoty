r"""av_check.py - is the ENCODED file what the platform should get? Run it on every final MP4 before upload.

usage: python -I av_check.py VIDEO [VIDEO ...] [--short | --long] [--lufs -14] [--no-audio] [--no-scan]
                             [--cambi [--at SECONDS] [--len SECONDS] [--vp9]] [--json OUT.json]

Each check was missed by eye or ear at least once (references/camera-finish.md 3d, sound-voice.md 3c,
lookdev-night.md 3t):
  colour     pix_fmt yuv420p, range tv and the three BT.709 tags. ffprobe prints them in the stream's own order:
             pix_fmt, color_range, color_space, color_transfer, color_primaries. So "yuv420p,tv,bt709,unknown,unknown"
             means transfer and primaries are missing: that is what the CLI options -color_primaries / -color_trc
             give after a -vf or -filter_complex chain (tested, ffmpeg 9.1). The fix: end the chain with
             setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv
  frame      size against the format (--short 1080x1920; --long 16:9 at >= 1920 wide), 24 or 30 fps, H.264
  audio      an audio stream is there (a silent upload is a failed upload), AAC, 48 kHz
  loudness   measured on THIS file, after the AAC encode: integrated within 0.5 LU of the target (-14 LUFS; WARN up
             to 1 LU off), true peak <= -1.0 dBTP (ask loudnorm for -1.5 to land there; FAIL above 0)
  black      stretches >= 0.5 s that are (almost) black at the very start or end: frame 0 must be the strongest
             frame, and a dead black tail kills the loop. Night scenes can trigger it: look before you cut.
  --cambi    banding after a YouTube-like encode (H.264 3 Mbit/s; --vp9 adds VP9 2 Mbit/s): CAMBI 0 = none, about
             5 = visible; our target is < 5 on H.264. Dark gradients are judged AFTER such an encode, never in the
             master. Measures --len seconds (default 10) from --at (default 0). Needs ffmpeg built with libvmaf.
Without --short / --long the format is taken from the frame (portrait = Short). --no-audio accepts a silent file
(a chunk, a plate); --no-scan skips loudness and black (fast). Exit 1 on any FAIL.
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
import shutil
import subprocess
import sys
import tempfile

TAGS = ("color_space", "color_transfer", "color_primaries")
X264_3M = ["-c:v", "libx264", "-preset", "medium", "-b:v", "3M", "-maxrate", "4M", "-bufsize", "6M"]
VP9_2M = ["-c:v", "libvpx-vp9", "-b:v", "2M", "-deadline", "good", "-cpu-used", "4", "-row-mt", "1", "-threads", "2"]


def sh(cmd, cwd=None):
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=cwd)
    return p.returncode, p.stdout, p.stderr


def probe(path):
    code, out, err = sh(["ffprobe", "-v", "error", "-show_entries",
                         "stream=codec_type,codec_name,width,height,pix_fmt,r_frame_rate,color_range,color_space,"
                         "color_transfer,color_primaries,sample_rate,channels:format=duration", "-of", "json", path])
    if code != 0:
        raise SystemExit("ffprobe failed on %s: %s" % (path, err.strip()[:200]))
    d = json.loads(out)
    v = next((s for s in d["streams"] if s.get("codec_type") == "video"), None)
    a = next((s for s in d["streams"] if s.get("codec_type") == "audio"), None)
    return v, a, float(d.get("format", {}).get("duration", 0) or 0)


def scan(path, with_audio):
    """one decode pass: loudness (EBU R128, true peak) and black stretches"""
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf", "blackdetect=d=0.5:pix_th=0.06"]
    if with_audio:
        cmd += ["-af", "ebur128=peak=true"]
    code, _, err = sh(cmd + ["-f", "null", "-"])
    res = {"black": [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", err)]}
    tail = err[err.rfind("Summary:"):] if "Summary:" in err else ""
    for key, pat in (("I", r"I:\s+(-?[\d.]+|-inf) LUFS"), ("LRA", r"LRA:\s+(-?[\d.]+|-inf) LU"),
                     ("TP", r"Peak:\s+(-?[\d.]+|-inf) dBFS")):
        m = re.search(pat, tail)
        if m:
            res[key] = float(m.group(1))
    return res


def cambi(path, at, length, vp9):
    """{codec: CAMBI mean} of a YouTube-like encode of a piece of the file"""
    if " libvmaf " not in sh(["ffmpeg", "-hide_banner", "-filters"])[1]:
        return None
    tmp = tempfile.mkdtemp(prefix="av_check_")
    out = {}
    try:
        for name, enc, ext in (("h264 3M", X264_3M, "mp4"),) + ((("vp9 2M", VP9_2M, "webm"),) if vp9 else ()):
            proxy = os.path.join(tmp, "proxy." + ext)
            code, _, err = sh(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(at), "-t", str(length), "-i", path,
                               "-an", *enc, "-pix_fmt", "yuv420p", proxy])
            if code != 0:
                out[name] = None
                continue
            # the log path is relative on purpose: a drive colon inside a filter argument needs escaping on Windows
            sh(["ffmpeg", "-hide_banner", "-nostats", "-loglevel", "error", "-i", proxy, "-i", proxy, "-lavfi",
                "[0:v][1:v]libvmaf=feature=name=cambi:log_fmt=json:log_path=cambi.json", "-f", "null", "-"], cwd=tmp)
            lp = os.path.join(tmp, "cambi.json")
            out[name] = json.load(open(lp))["pooled_metrics"]["cambi"]["mean"] if os.path.exists(lp) else None
            if os.path.exists(lp):
                os.remove(lp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return out


def check(path, o):
    res = []

    def add(level, name, detail):
        res.append({"level": level, "check": name, "detail": detail})

    v, a, dur = probe(path)
    if v is None:
        add("FAIL", "video", "no video stream")
        return res, {}
    w, h = int(v["width"]), int(v["height"])
    num, den = v.get("r_frame_rate", "0/1").split("/")
    fps = float(num) / float(den or 1)
    kind = o["kind"] or ("short" if h > w else "long")
    nums = {"width": w, "height": h, "fps": round(fps, 3), "seconds": round(dur, 2), "kind": kind}

    # colour
    got = [v.get(k, "unknown") for k in TAGS]
    rng, pix = v.get("color_range", "unknown"), v.get("pix_fmt", "?")
    line = ",".join([pix, rng] + got)
    bad = [k for k, g in zip(TAGS, got) if g != "bt709"]
    if not bad and rng == "tv" and pix == "yuv420p":
        add("PASS", "colour tags", line + " (bt709 three times, range tv)")
    else:
        why = []
        if bad:
            why.append("not bt709: " + ", ".join(bad) + " -> end the filter chain with setparams=color_primaries="
                       "bt709:color_trc=bt709:colorspace=bt709:range=tv (CLI colour options are dropped after a chain)")
        if rng != "tv":
            why.append("range is %s, want tv (scale=out_range=tv)" % rng)
        if pix != "yuv420p":
            why.append("pix_fmt %s, want yuv420p" % pix)
        add("FAIL", "colour tags", line + ": " + "; ".join(why))

    # frame
    ar = w / float(h)
    if kind == "short":
        ok = (w, h) == (1080, 1920)
        add("PASS" if ok else ("WARN" if abs(ar - 9 / 16.0) < 0.01 else "FAIL"), "frame size",
            "%dx%d (a Short is 1080x1920, 9:16)" % (w, h))
    else:
        ok = abs(ar - 16 / 9.0) < 0.01 and w >= 1920
        add("PASS" if ok else "WARN", "frame size", "%dx%d (a long video is 16:9 at >= 1920 wide)" % (w, h))
    add("PASS" if round(fps) in (24, 30) else "WARN", "frame rate", "%.3f fps (24, or 30 when judder forces it)" % fps)
    add("PASS" if v.get("codec_name") == "h264" else "WARN", "video codec", v.get("codec_name", "?"))
    add("INFO", "length", "%.2f s" % dur)

    # audio
    if a is None:
        add("INFO" if o["no_audio"] else "FAIL", "audio stream", "none" + ("" if o["no_audio"] else
                                                                           ": a final must carry its sound"))
    else:
        sr = int(a.get("sample_rate", 0) or 0)
        add("PASS" if a.get("codec_name") == "aac" and sr == 48000 else "WARN", "audio stream",
            "%s, %d Hz, %s ch (want aac, 48000 Hz)" % (a.get("codec_name"), sr, a.get("channels")))

    # loudness and black
    if not o["no_scan"]:
        s = scan(path, a is not None)
        if a is not None:
            if "I" not in s:
                add("FAIL", "loudness", "could not be measured")
            else:
                off = s["I"] - o["lufs"]
                add("PASS" if abs(off) <= 0.5 else ("WARN" if abs(off) <= 1.0 else "FAIL"), "loudness",
                    "%.1f LUFS integrated (target %.1f, off by %+.1f LU), LRA %.1f LU" % (s["I"], o["lufs"], off,
                                                                                         s.get("LRA", 0.0)))
                tp = s.get("TP")
                if tp is not None:
                    add("PASS" if tp <= -1.0 else ("WARN" if tp <= 0.0 else "FAIL"), "true peak",
                        "%.1f dBTP (want <= -1.0 after AAC; ask loudnorm for -1.5)" % tp)
                nums.update(lufs=s["I"], lra=s.get("LRA"), true_peak=tp)
        edge = [(b0, b1) for b0, b1 in s["black"] if b0 <= 0.05 or b1 >= dur - 0.1]
        if edge:
            add("WARN", "black at the edges", "; ".join("%.2f-%.2f s" % e for e in edge) +
                " (frame 0 must be the strongest frame; no dead black tail)")
        else:
            add("PASS", "black at the edges", "none (%d black stretch(es) inside)" % len(s["black"]))
        nums["black"] = s["black"]

    # banding after a YouTube-like encode
    if o["cambi"]:
        c = cambi(path, o["at"], o["len"], o["vp9"])
        if c is None:
            add("WARN", "banding (CAMBI)", "this ffmpeg has no libvmaf filter: not measured")
        else:
            for name, val in c.items():
                if val is None:
                    add("WARN", "banding (CAMBI) " + name, "the test encode failed")
                else:
                    add("PASS" if val < 5.0 else "WARN", "banding (CAMBI) " + name,
                        "%.2f over %.0f s from %.1f s (0 = none, about 5 = visible; held grain on a locked "
                        "camera fixes it: lookdev-night 3t)" % (val, o["len"], o["at"]))
            nums["cambi"] = c
    return res, nums


def main():
    argv = sys.argv[1:]

    def val(flag, default, cast=float):
        if flag in argv:
            k = argv.index(flag)
            x = cast(argv[k + 1])
            del argv[k:k + 2]
            return x
        return default

    def flag(name):
        if name in argv:
            argv.remove(name)
            return True
        return False

    o = {"lufs": val("--lufs", -14.0), "at": val("--at", 0.0), "len": val("--len", 10.0),
         "js": val("--json", None, str), "no_audio": flag("--no-audio"), "no_scan": flag("--no-scan"),
         "cambi": flag("--cambi"), "vp9": flag("--vp9"),
         "kind": "short" if flag("--short") else ("long" if flag("--long") else None)}
    if not argv:
        print(__doc__)
        return 2
    allres, fails = [], 0
    for path in argv:
        res, nums = check(path, o)
        nf = sum(1 for r in res if r["level"] == "FAIL")
        nw = sum(1 for r in res if r["level"] == "WARN")
        fails += nf
        print("%s: %d FAIL, %d WARN" % (path.replace("\\", "/").split("/")[-1], nf, nw))
        width = max(len(r["check"]) for r in res)
        for r in res:
            print("  %-4s  %-*s  %s" % (r["level"], width, r["check"], r["detail"]))
        allres.append({"file": path, "checks": res, "numbers": nums})
    if o["js"]:
        with open(o["js"], "w", encoding="utf-8") as f:
            json.dump(allres, f, ensure_ascii=False, indent=1)
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
