# Plan files of a Short (copy this folder into the Short's work folder and edit)

The plan is written BEFORE the long render, so that the checks can fail it while a fix still costs minutes.
The three files here are the plan of one of our voiceless Shorts (DART, 30.7 s), cut down to the keys the bundled
scripts read plus a few keys our own comp and sound scripts use. They pass both plan checks as they are:

```
python -I scripts/trap_check.py   PLAN_DIR                         -> TRAP PASS
python -I scripts/caption_lint.py PLAN_DIR/caps.json --beats PLAN_DIR/beats.json   -> 0 FAIL
python -I scripts/sound_sync.py   SOUND.wav PLAN_DIR/beats.json    (after the sound exists)
```

## beats.json - the timeline of what the viewer SEES
| Key | Meaning | Read by |
|---|---|---|
| `dur` | length of the Short in seconds | trap_check, caption_lint (--beats), sound_sync |
| `events` | `{name: time_s}`: every visible event (a cut, an impact, a counter jump, a card). One at least every 5 s | trap_check (pace), caption_lint (names holding impact / hit / explosion / flash / reveal / glow / shake / erupt / blast count as hits: no new caption from 0.5 s before to 1.0 s after), sound_sync (every event needs its own sound; cut, clock, card, label, lapse, realtime, jump are skipped by default) |
| `payoff` | second where the payoff starts; aim for 75-90 % of `dur` | trap_check |
| `payoff_end` | second where the payoff ends; the tail after it must stay <= 1.5 s | trap_check |
| `voice` | `[]` for a voiceless Short. A narrated one lists its lines: `[["voice/l1.wav", 0.1], ...]` (wav path relative to the folder, start second) | trap_check (picks the mode) |
| `fps`, `glimpse_end`, `labels` | our comp's own keys: frame rate; where the frame-0 glimpse of the payoff ends and the story starts; the honest time-rate label per stretch (`[t0, t1, text]`) | not read by the bundled scripts |

## caps.json - the captions of a voiceless Short
A list of `{"t0", "t1", "text", "top"}`. `t0` below 0 means "already on screen at frame 0" (the first caption carries
the surprise: 3-10 words). `text` uses `\n` for line breaks (2 lines, 3 at most; never end a line on "the", "of",
"a"). `top` = distance of the caption block from the top in px on a 1080-wide frame (>= 190 under a one-line clock,
>= 210 under a two-line info block). Read by caption_lint (reading speed <= 15 cps, display >= 1.2 s, hits) and by
trap_check (frame-0 text, the loop line).

## music.json - the sound plan
| Key | Meaning |
|---|---|
| `frame0` | the sound that starts at frame 0 (a stinger, a hit). trap_check wants a sound event by 0.3 s |
| `mode` | the mood the bed is written in (dread, awe ...) |
| `cycles` | one entry per build -> silence -> hit cycle: `b0` = where the build starts, `sil` = `[from, to]` of total silence (0.3-0.6 s, everything cut), `hit` = the second of the hit (ON a visible event), `device` = the anticipation device (rotate them: heart, shepard, pulse, cluster ...), `big` = true for the one big hit |
| `end` | how the Short resolves after the payoff: `t`, `kind` (reward), `major` |
Only `frame0` is read by a bundled script; the rest is the contract between the plan and whatever builds the sound.

## A narrated Short (older format; new Shorts are voiceless)
`beats.json` lists the lines in `voice`, and the frame-0 text lives in `caps_spec.json`:
```
{"bet": {"t0": 0.0, "t1": 3.2, "text": "What if the Sun\nwent out tonight"},
 "lines": [{"wav": "voice/l1.wav", "start": 0.1, "caps": [["The light you see", true], ["left the Sun", null]]}],
 "top": 210}
```
trap_check then checks the first word (<= 0.5 s), the gaps between lines (<= 0.8 s), the share of the Short with
voice (>= 70 %) and the tail. The wav files must exist: their lengths are the timing.

## A long video: the say-see plan (scripts/saysee.py)
```
{"voice":  [["voice/l01.wav", 12.4], ["voice/l02.wav", 19.0]],
 "lines":  ["First line as text.", "Second line as text."],
 "events": [{"name": "the sky turns red", "t": 20.3, "line": 2, "phrase": "second line"}]}
```
`events[].t` = when the viewer sees it (video time); `line` is 1-based; `phrase` = the words that name it. The
picture may lead the word by up to 3 s and must not lag it by more than 1 s (references/long-video.md 3r++).
