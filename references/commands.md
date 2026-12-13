# Commands that are known to work

Read when: you are about to type an ffmpeg, ffprobe, Blender, loudness or check command, or need the order of steps of a Short or a long video.
Every block carries a label. TESTED = run as written (ffmpeg 9.1, Blender 5.3, Windows 11 with Git Bash) on the date given. ASSEMBLED = joined from tested parts, not yet run as one line: run it once on a 2-second clip first.
Conventions: Git Bash syntax; `python -I` (isolated mode: it ignores PYTHON* variables and the user site folder, and it does NOT put the script's own folder on sys.path, so a script that imports a neighbour adds its folder itself); absolute paths for every output and log once a script changes folder; write to `NAME.tmp.mp4`, then rename, so a killed job never leaves a half file under the final name.
Sections:
- Check an encoded file
- Encode
- Fix an existing file
- Loudness
- Mux a long video
- Banding in dark scenes
- Blender in the background
- Keep the laptop awake
- Order of steps: a Short
- Order of steps: a long video
- Quiet output and agent costs
- Health of this skill
- Project tools that are not bundled

## Check an encoded file
TESTED 2026-12-12 (a finished Short passed every line; a chapter chunk tagged by CLI options failed the colour line).
```
python -I scripts/av_check.py FINAL.mp4 --short         # a Short (--long: a long video): tags, size, fps, audio, loudness, true peak, black edges
python -I scripts/av_check.py FINAL.mp4 --cambi --vp9   # plus banding after a YouTube-like encode
python -I scripts/motion_judder.py FINAL.mp4            # motion speed against the SOFT / HARD judder limits
ffprobe -v error -select_streams v:0 -show_entries stream=pix_fmt,color_range,color_space,color_transfer,color_primaries -of csv=p=0 FINAL.mp4
ffmpeg -hide_banner -nostats -i FINAL.mp4 -af ebur128=peak=true -f null -
```
- The ffprobe line must print `yuv420p,tv,bt709,bt709,bt709`. The fields come out in the stream's own order (pix_fmt, color_range, color_space, color_transfer, color_primaries) whatever order you ask for (asked in reverse, the output was the same), so `yuv420p,tv,bt709,unknown,unknown` means transfer and primaries are missing.
- av_check prints the loudness range (LRA) but does not judge it: narrated 5-8 LU, music-only stretches 10-12 (references/sound-voice.md 3c). motion_judder skips low-contrast blocks, so a hazy deck can pass unseen: look at it too.
- Without --short / --long av_check takes the format from the frame (portrait = Short). Every script's flags and pass/fail limits: `python -I scripts/<name>.py --help` prints its docstring.
- The ebur128 line ends with a Summary: I = integrated loudness (LUFS), LRA, Peak (true peak, dBTP). Measure the encoded file, never the WAV: the AAC encode raises peaks (references/sound-voice.md 3c).

## Encode
Finished comp frames (JPEG q97) plus the sound, to an upload-ready MP4. TESTED 2026-12-12 on synthetic frames: tags bt709 three times; a flat orange 255,140,0 came out Y/Cb/Cr 148/55/185 against the exact BT.709 values 149/55/184 (one code off after JPEG and x264).
```
ffmpeg -y -framerate 24 -i "$F/f%05d.jpg" -i sound.wav \
  -vf "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" \
  -c:v libx264 -crf 15 -preset medium -c:a aac -b:a 256k -ar 48000 -movflags +faststart -shortest out.tmp.mp4 \
  && mv out.tmp.mp4 out.mp4
```
- ffmpeg reads a JPEG as full-range BT.601 (it reports yuvj444p, pc, bt470bg) and the scale filter converts from that by itself; naming the input (`in_color_matrix=bt601:in_range=pc`) gave the same numbers.
- The three colour tags are written INSIDE the chain by setparams. CLI options (`-color_primaries bt709 -color_trc bt709 -colorspace bt709`) after a `-vf` or `-filter_complex` chain left transfer and primaries unknown (re-tested 2026-12-12; references/camera-finish.md 3d).
- crf 15 and preset medium are what our long-video chunks use; the finisher's default is crf 16. Use 15 for anything that will be decoded and processed again (chunks that get post fixes or grain); a finished Short from the finisher at crf 16 passed every av_check line and is what we upload.

Raw RGB frames from Python through a pipe (what scripts/held_grain.py does; TESTED 2026-12-12 in its self-test, tags pass afterwards):
```
ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 24 -i - \
  -vf "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" \
  -c:v libx264 -crf 15 -preset medium out.tmp.mp4
```
Decode a BT.709 file back to RGB for processing (same source):
```
ffmpeg -v error -i IN.mp4 -vf "scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int" -f rawvideo -pix_fmt rgb24 -
```
- Keep `flags=accurate_rnd+full_chroma_int` on BOTH the decode and the encode: without them each yuv -> rgb -> yuv trip darkened Y by 1.27 levels, with them 0.025 (the measurement references/long-video.md 3r++ quotes rounded as 0.02). A re-done chunk next to an old one then shows no step.

## Fix an existing file
Write the missing colour tags without re-encoding. TESTED 2026-12-12 (an untagged H.264 file showed bt709 three times afterwards). It changes labels, not pixels: right only when the pixels already are BT.709.
```
ffmpeg -i IN.mp4 -c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 OUT.mp4
```
An old master that was encoded with the BT.601 matrix and no tags, to BT.709. ASSEMBLED from references/camera-finish.md 3d (matrix conversion) and the setparams line above:
```
ffmpeg -i OLD.mp4 -vf "scale=in_color_matrix=bt601:out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" \
  -c:v libx264 -crf 15 -preset medium -c:a copy NEW.tmp.mp4
```
Join chunks without re-encoding (TESTED in our long-video post step). `list.txt` holds one line per chunk, `file 'C:/abs/path/c000.mp4'`, forward slashes. Do not join chunks whose tags differ (what a player does with such a file is not tested here): retag them first.
```
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy OUT.mp4
```

## Loudness
TESTED 2026-12-12 (self-test: quiet noise came out at -14.25 LUFS; rules in references/sound-voice.md 3c).
```
python -I scripts/loudnorm.py RAW.mp4 FINAL.mp4      # two passes, -14 LUFS, TP -1.5, video copied, AAC 256k 48 kHz
python -I scripts/loudnorm.py MIX.wav MIX_14.wav     # a mix that is muxed later stays PCM
python -I scripts/av_check.py FINAL.mp4              # re-measure what the platform will get
```
- For a long video run it on the mix WAV and mux after (section 'Mux a long video'); RAW.mp4 -> FINAL.mp4 is for a Short the finisher already muxed.
- TP -1.5 is asked for so that the file lands under -1.0 dBTP after AAC. The script tries one linear gain first (the mix keeps its dynamics) and puts a light limiter in front only if the true-peak ceiling stops the gain short.

## Mux a long video
The joined picture (stream copy) plus the mix that loudnorm brought to -14 LUFS, with the three colour tags written in the same pass. TESTED 2026-12-13 on a 5-s chapter chunk tagged `yuv420p,tv,bt709,unknown,unknown` and a 5-s slice of the mix: bt709 three times afterwards, frame 0 identical byte for byte, `av_check.py --long` 0 FAIL.
```
ffmpeg -y -i PICTURE.mp4 -i MIX_14.wav -map 0:v:0 -map 1:a:0 -c:v copy \
  -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 \
  -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart FINAL.tmp.mp4 && mv FINAL.tmp.mp4 FINAL.mp4
python -I scripts/av_check.py FINAL.mp4 --long
```
- Without the -bsf:v part a stream copy keeps whatever tags the chunks had (tested: still bt709,unknown,unknown). The bitstream filter changes labels, not pixels: right only when the pixels already are BT.709.
- Loudness goes on the mix WAV first (`scripts/loudnorm.py MIX.wav MIX_14.wav`), then this mux: the picture is never re-encoded, and av_check measures the AAC result.

## Banding in dark scenes
TESTED 2026-12-12 (references/lookdev-night.md 3t). Judge a dark gradient after a YouTube-like encode, never in the master.
```
python -I scripts/av_check.py NIGHT.mp4 --cambi --vp9 --at 12 --len 10
python -I scripts/held_grain.py IN.mp4 OUT.mp4 --from 33.0        # held grain from second 33 on; locked camera only
python -I scripts/held_grain.py IN.mp4 OUT.mp4 --from 12 --to 20  # only 12-20 s, e.g. the tripod part before a push
```
In your own Python loop (put the scripts folder on sys.path first; `python -I` does not):
`from held_grain import HeldGrain; g = HeldGrain(width, height); frame8 = g.finish(g.apply(frame_float_0_255, frame_index), frame_index)`
What av_check runs underneath (use these when you need a different bitrate):
```
ffmpeg -y -loglevel error -ss 12 -t 10 -i NIGHT.mp4 -an -c:v libx264 -preset medium -b:v 3M -maxrate 4M -bufsize 6M -pix_fmt yuv420p proxy.mp4
ffmpeg -y -loglevel error -ss 12 -t 10 -i NIGHT.mp4 -an -c:v libvpx-vp9 -b:v 2M -deadline good -cpu-used 4 -row-mt 1 -threads 2 -pix_fmt yuv420p proxy.webm
ffmpeg -hide_banner -nostats -loglevel error -i proxy.mp4 -i proxy.mp4 -lavfi "[0:v][1:v]libvmaf=feature=name=cambi:log_fmt=json:log_path=cambi.json" -f null -
```
- Read `pooled_metrics.cambi.mean` in cambi.json: 0 = no banding, about 5 = visible; our target is under 5 on the H.264 proxy. Run the libvmaf line inside the folder where the log should land: a drive colon in a filter argument needs escaping on Windows.

## Blender in the background
TESTED (the plate queue of a hybrid Short, 2026-12).
```
B="$HOME/AppData/Local/Programs/blender-5.3.0-windows-x64/blender.exe"
"$B" -b --factory-startup -t 4 --python scene.py -- ARGS "$(pwd -W)/plates/E_sun.png" 1440 64 || { echo "PLATE_FAIL E_sun"; exit 1; }
```
- The output path is absolute (`$(pwd -W)` in Git Bash). With `-b --factory-startup` a relative or `//` path resolved against the drive root: files went missing and stray EXRs appeared there (references/blender.md 3).
- `-t 4` on a 6-thread CPU leaves room for the second heavy job; two heavy jobs at most on the 8 GB laptop, never two Blender jobs.
- Free RAM before a second heavy job (PowerShell): `(Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB` (GB). MEASURED 2026-12-13: 0.5 GB of 7.7 free while a long-video chapter render ran, so the long mix waited. Our working rule, not a tested limit: under ~1 GB free, start no second heavy job (a third job once filled C: through the pagefile).
- Make every queue resumable: skip a plate whose output exists, write chunks to `.tmp` and rename, log with absolute paths, and never edit a script while a run uses it (fix a copy, swap it in after the run).

## Keep the laptop awake
TESTED since 2026-12-07: started with every long job, and the System log shows no standby event after that day (read 2026-12-12). Before it, three renders froze for 6-10 hours each (references/troubleshoot.md, Build, render and plates).
```
cat /proc/<pid of the Git Bash job>/winpid                                    # its Windows pid
powershell -ExecutionPolicy Bypass -File scripts/hold_awake.ps1 -WaitPid <windows pid>
```
Did a job freeze? List the standby enter (506) and exit (507) events (PowerShell; TESTED 2026-12-12):
```
Get-WinEvent -FilterHashtable @{LogName='System'; ProviderName='Microsoft-Windows-Kernel-Power'; Id=506,507} -MaxEvents 20
```

## Order of steps: a Short
The real order of a hybrid Short (Blender plates, numpy comp), as its final script runs it. Each step stops the script on failure.
1. Plan files first: beats.json, the caption list, music.json (`assets/plan-template/`); `scripts/trap_check.py PLAN_DIR` and `scripts/caption_lint.py CAPS.json --beats beats.json` must pass before the long render.
2. Plates: the resumable Blender queue above, with the keep-awake script. Look-dev probes come before it (references/camera-finish.md 3a+).
3. Comp frames as JPEG, resumable; count them against the expected number before going on.
4. Sound from the plan, then `scripts/sound_sync.py SOUND.wav beats.json`: every visible event has its own sound in the phone band.
5. Music on top of the sound if the plan has it; check that it stays audible on a phone and under the events (references/sound-voice.md 3c+).
6. Finish and encode (grain, bloom, halation, captions; BT.709 tags inside the chain), then `scripts/loudnorm.py RAW.mp4 FINAL.mp4`.
7. QA on the encoded file: `scripts/av_check.py`, `scripts/motion_judder.py`, frame 0 through `scripts/frame_critic.py`, and the whole video seen at phone size (the eyes skill, if installed).
8. Package and schedule: search the title and the frame-0 text for overused phrases and franchise collisions (references/facts.md); the description says "Simulation, not real footage" and the frame carries the CGI label; schedule the upload, then verify the scheduled state in YouTube Studio. TESTED free check without an API quota (2026-12-12): `https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=ID&format=json` answers 403 for a private or scheduled video and 200 for a public one (check a public video as a control); the publish time itself needs Studio.

## Order of steps: a long video
1. Narration lines first; their wav lengths are the timeline (references/sound-voice.md 4, references/long-video.md 3r).
2. Chapters from the Shorts' comps, re-timed with say-see anchors; render in short chunks, resumable (3r, 3r++). `scripts/saysee.py PLAN.json` checks the picture against the words (PLAN.json: "voice" [[wav, start_s]], "lines" [text], "events" [{"name", "t", "line", "phrase"}]; `--help` shows an example).
3. The open: the promise at frame 0 plus one preview shot per chapter, cut from the finished chapters (3r+).
4. Look at every chapter before assembly; fixes go on as a post step with the scale flags above (3r++).
5. Sound: beds per chapter, event sounds on the anchored timeline, the score ducked under the voice, one mix; `scripts/loudnorm.py MIX.wav MIX_14.wav` on the mix, then the mux command above; a speech recogniser on the final narration.
6. Assemble, then `scripts/av_check.py FINAL.mp4 --long` and the say-see check again on the final.
7. Package: chapters (STUDIED: first at 0:00, at least 3, each at least 10 s), end screen, thumbnails from a clean comp still, description (references/long-video.md 5, references/thumb.md).

## Quiet output and agent costs
TESTED 2026-12-13 (references/economy.md E1, E3):
```
python -I scripts/quiet.py -- python -I scripts/selftest.py         # 37 lines -> 9: verdict lines, tail, exit code
python -I scripts/quiet.py --log render.log -- bash run.sh          # whole output in render.log
python -I scripts/quiet.py --keep "CHAPTER_DONE" -- bash run_long.sh # also keep your own marker lines
python -I scripts/agent_cost.py ~/.claude/projects/PROJECT/SESSION/subagents            # Agent-tool helpers
python -I scripts/agent_cost.py ~/.claude/projects/PROJECT/SESSION/subagents/workflows/wf_ID   # a workflow run
```
- quiet.py exits with the command's own exit code, so `&&` chains still stop on a failure.
- Without quiet.py: `| tail -3` when the verdict is the last line, `| grep -E "FAIL|WARN|Error"`, ffmpeg `-v error`.

## Health of this skill
TESTED 2026-12-12.
```
python -I scripts/selftest.py                              # every script on synthetic data, then the lint
python -I scripts/skill_lint.py                            # frontmatter, index, pointers, section ids, scripts, version
python -I scripts/skill_lint.py --against OLD_SKILL_DIR    # plus: was any file, number or label lost since that copy?
```

## Project tools that are not bundled
They live in the channel's own project folder (pipeline/tools/ or a video's work folder). The rules they implement are in this skill; the files are not.
| Tool | What it does | Rule it serves |
|---|---|---|
| film_finish.py | finish and encode in one pass: bloom, streaks, vignette, grain, captions, H.264 + AAC through PyAV, contact sheet | references/camera-finish.md 3d |
| ear.py | local speech recogniser (Whisper-base in numpy): does a listener hear exactly the script? | references/sound-voice.md 4 |
| narr_stats.py | how a narrator speaks: rate, pauses, pitch range in semitones, accents, loudness variation | references/sound-voice.md 4 |
| kokoro_tts.py, vo_tighten.py | local narration (Kokoro) and tightening of pauses | references/sound-voice.md 4 |
| caps_from_voice.py | times the caption cards of a narrated Short to the pauses of its lines | references/shorts.md 1c |
| qa_sheet.py | contact sheet of a finished Short with the Shorts interface zones drawn | references/camera-finish.md 3a+ |
| music_add.py and the sound scripts of each video | the score and the event sounds from music.json and beats.json | references/sound-voice.md 3c+ |
| long_comp.py, post_long.py, assemble_long.py, sound_long.py | the chapter driver, post fixes, assembly and mix of the first long video | references/long-video.md 3r, 3r++ |

Their command lines (from their docstrings), for the narration checks of references/sound-voice.md 4:
```
python pipeline/tools/ear.py voice/l1.wav voice/l2.wav --ref "Line one." --ref "Line two." [--json out.json]   # WER, unclear words
python pipeline/tools/ear.py MIX_14.wav                     # a long file is cut into 30-s windows (TO TEST: the final mix)
python pipeline/tools/narr_stats.py --name v3 voice/l1.wav voice/l2.wav --refs-json lines.json   # rate, pauses, pitch range
```
