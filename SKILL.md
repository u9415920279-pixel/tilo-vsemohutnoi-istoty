---
name: space-cgi-artist
description: Tested craft rules for physically accurate space CGI videos (YouTube Shorts 9:16 and narrated long videos) made with Blender 5.x from Python, numpy comps, local TTS and our own sound. Covers frame 0 and the viewer trap, fact checks, look-dev of alien skies, scale figures, weak-CPU renders, 24 fps judder, finish and BT.709 encode, captions, sound and loudness, narration, long-video assembly and thumbnails. Use it whenever you plan, script, look-dev, render, comp, finish, score, caption, check or package a space-sky or "what you'd see there" video, even if the skill is not named (a giant planet over a landscape, an impact, a black hole, a night sky, a dusk on Mars), and after every lesson or finished video to record what was learned.
---

# Space CGI Artist (living skill, v1.2.0, 2026-12-12)

Rules we learned making space CGI for a YouTube channel, each with its evidence. This file is the core: the workflow,
the rules that decided videos most often, and an index. The detail lives in `references/` and is read only for the
job at hand, so the skill stays cheap to load while nothing learned is lost.

## How to use it
1. Find your job in the workflow below and do its checks in order.
2. Open only the reference files that step names. Each starts with "Read when:" and a list of its sections. Old
   cross-references such as "section 3d" still work: section numbers were kept (see the index).
3. Run the bundled scripts instead of rewriting them (table below).
4. When the job is done, record what you learned (last section). That is what makes this skill better each time.

Evidence labels: **TESTED** = worked (or failed) in our own render, mix, narration or analytics; **MEASURED** = a
number taken from our files; **STUDIED** = from sources, not yet proven here; **TO TEST** = an open experiment;
**CORRECTED** = an earlier rule our results overturned. Trust TESTED over STUDIED when they disagree.

## The learning loop (for every new craft skill or a look we have not made before)
1. Study a tutorial frame by frame (transcript -> key timestamps -> ffmpeg frames -> read the values on screen).
2. Pick a real reference (photo, master's work) of the same subject. Study only; never reuse it in a video.
3. Make it (PIL/numpy drawing or a Blender script), small and fast (a still or a 3 s clip at 960 px).
4. Compare side by side at full size AND at the size it appears in the video; list 3 differences.
5. Fix the biggest one, max 3 rounds; keep before/after; write the rule into the matching reference file.

## Production workflow (a Short; long-video differences marked LONG)
1. **Topic and facts** - compute or cite every number before any picture (`references/facts.md`). Check each
   superlative against the RECENT past; ancient skies through JPL Horizons; query everything in that sky, not only
   the subject. Prefer ground-POV spectacle over concepts (`references/shorts.md` section 1).
2. **Promise and beats** - gate (0-1.5 s) -> promise by 3 s -> a turn every 3-5 s -> payoff at 75-90 % -> loop
   (`references/shorts.md` 1b). Run `scripts/trap_check.py` on the plan. LONG: `references/long-video.md`.
3. **Look-dev before any long render** - probes at reduced size; the matching case file (`lookdev-skies.md`,
   `lookdev-airless.md`, `lookdev-night.md`, `figures.md`); the shot checklist (`camera-finish.md` 3a+); the deep
   notes (`planets-sky.md`, `values-color.md`, `volumes.md`, `water-ice.md`, `night-sky.md`, `tde-look.md`). Look at
   every probe as an art director; max 3 rounds per question.
4. **Render** - `references/blender.md` + `render-eng.md`; plates and 2.5D (`parallax25d.md`). Laptop limits are in
   the top rules below.
5. **Motion** - time-rate test for every volume, judder limits for every move (`references/motion.md`);
   `scripts/motion_judder.py` on the cut, `scripts/flowmap.py` for drifting clouds and haze.
6. **Finish and encode** - decide camera-POV or eye-POV first, float frames in, grain/halation sizes, BT.709 tags
   (`camera-finish.md` 3a, 3d; `grade.md`).
7. **Captions and labels** - `references/shorts.md` 1c; `scripts/caption_lint.py`. An on-screen "CGI" label and the
   description line "Simulation, not real footage".
8. **Sound** - build -> silence -> hit cycles, phone band, loudness (`references/sound-voice.md`);
   `scripts/sound_sync.py`. A machine's voice: `shorts.md` 1d and `scripts/nlu.py`. LONG: narration, section 4.
9. **QA** - frame 0 with `scripts/frame_critic.py` and the `eyes` skill (a defect check, not a forecast); loudness
   re-measured on the encoded file; captions true at every moment; the ending and the clock consistent with physics.
10. **Package** - LONG: chapters, end screen, thumbnails, Test & Compare (`long-video.md` 5, `thumb.md`, `algo.md`).

## Top rules (the ones that decided our videos most often)
Shorts
- TESTED: frame 0 = the payoff's most striking moment, already moving, with the surprise as <= 10 words of text in
  the top third (a re-cut that did this got ~6x the views). If the climax is a stop, glimpse the run INTO it so the
  subject moves >= half its own size in the first 2 s. [shorts 1]
- TESTED: a visible change every 3-5 s - an event, a cut or a counter; a slow push is texture, not a change. Our
  worst formats were a lab test (6.6 % stayed), a sound concept with nothing to see (18 %) and an event where
  nothing visibly happens (28.5 %). [shorts 1, camera-finish 3a+]
- TESTED: judge a Short by end retention and rewatches, not only the swipe rate (the 80k hit: 60 % to the last
  frame, 96 % average view). Build the loop in the story (a question the viewer rewatches to answer); end <= 1-1.5 s
  after the payoff. [shorts 1, 1b]
- TESTED: captions <= 15 cps, 2 lines, blocks not word-by-word, no new caption from 0.5 s before to 1 s after a hit;
  fill ~230 not 255; caption top >= 190-210 px (1080 wide) under a clock/info block at 90-165 px. [shorts 1c,
  camera-finish 3d, 3l]
Facts
- TESTED: every number on screen is computed or cited; "the first / the closest since" fails most often against
  the recent past; famous quotes are often paraphrases. Fact-check the ending too: with a clock on screen, every
  frame's brightness must fit its time. Label it "Simulation, not real footage" / CGI. [facts 6, camera-finish 3d]
Look
- STUDIED + TESTED: one motivated key light; black level by medium (with air p1 20-50 tinted like the sky, vacuum
  8-10, night with air 8-18); only the hottest source clips. [camera-finish 3a+]
- 9:16 layout (CORRECTED from 16:9 rules): subject and figures inside y 0.15-0.65 of the height (title and buttons
  sit below), horizon at 0.55-0.70, a scale cue >= 2.5 % of frame height (1.5 % reads only against the brightest
  band). [camera-finish 3a+, figures 2]
- TESTED: float frames into the finish (PIL turns a 16-bit PNG into 8-bit and every highlight blooms the same);
  resize DATA plates (distance, masks, ids) with NEAREST only. [camera-finish 3d, 3l]
- TESTED: encode BT.709 with the three colour tags (untagged BT.601 shifts greens and blues); ffprobe must show
  bt709 three times. [camera-finish 3d]
Motion
- TESTED: camera shake is a rotation below 3 Hz from measured gyro profiles; fast sines alias into jitter at 24 fps.
  [camera-finish 3d, motion]
- MEASURED: 24 fps on phones - keep sustained motion under SOFT = width / (7 x fps) px per frame (6.4 on a 1080-wide
  Short); above HARD = 2.5 x SOFT slow it down, streak point sources along the motion (to test on a phone), or make
  that Short at 30 fps. [motion 3u]
- TESTED: time-rate test before animating a volume: px/frame = v / d x rate / fps x f_px. Under ~0.2 it reads as
  still; up to SOFT stream it with a variance-preserving flow map; over ~25 a long exposure shows steady streaks
  (draw it static - that is the honest picture). [motion 3v]
Sound
- TESTED: master -14 LUFS; ask loudnorm for TP -1.5 to land under -1 after AAC; re-measure the encoded file.
  [sound-voice 3c]
- TESTED: 2-4 cycles of anticipation -> 0.3-0.6 s of total silence (cut on the reverberated mix) -> a hit ON the
  event, the biggest at the payoff; rotate the anticipation device between Shorts. [sound-voice 3c+]
- TESTED: phones play ~300-4000 Hz: every visible event needs its own sound there, louder than the bed; sub-only
  rumbles and braams vanish. [sound-voice 3c+]
- TESTED: narration in flowing 9-13-word sentences, emphasis by a short break before the key word, checked with a
  speech recogniser (WER 0). [sound-voice 4]
Long videos
- TESTED: anchor every visible event to the word that names it (picture may lead by <= 3 s, never lag > 1 s); the
  open = the promise at frame 0 + one preview shot per chapter, first change <= 2 s, no still > 4 s in 0:00-0:30.
  [long-video 3r+, 3r++]
- TESTED: thumbnails from the comp without overlays, words beside (never on) the sky object, readable at 168 x 94.
  [long-video 5]
Pipeline (8 GB laptop)
- TESTED: at most two heavy jobs (a third filled C: through the pagefile); frames as JPEG q97 written to .tmp, then
  renamed; absolute paths for every output and log; never edit a bash script or a comp file while a run uses it.
  [camera-finish 3d, 3l]
- TESTED: frame metrics (first change, still stretches, the values critic) did NOT predict stay across 28 Shorts;
  topic and promise did. Use them to catch defects, not to forecast. [camera-finish 3d]

## Index
The files from grade.md down are the deep notes of 2026-12-09: every rule checked by a sceptic against primary
sources, with recipes, exercises with pass checks, and their Blender 5.3 API claims run in Blender.

| File | Inside | Read when |
|---|---|---|
| references/shorts.md | 1 frame 0; 1b viewer trap; 1c voiceless captions; 1d a machine as a character | any Short: hook, captions, pacing, loop |
| references/facts.md | 6 numbers, superlatives, ancient skies (Horizons), quotes | any number or claim |
| references/figures.md | 2 people and astronauts at 29-120 px: proportions, poses, perspective | a figure or scale cue |
| references/blender.md | 3 Cycles on a weak CPU; 3b modelling from Python | building or rendering a scene |
| references/camera-finish.md | 3a camera realism; 3a+ shot checklist; 3d finish, encode, frame-0 tests; 3l pipeline | composing, finishing, encoding, QA |
| references/lookdev-skies.md | 3e one world for several shots; 3f architecture under a sky; 3g giant object low over land; 3j giant world eclipsing the Sun over lava (Io); 3k under Saturn's rings; 3m point Sun, giant moon, thin haze (Pluto); 3q a sky lit by rings; 3w Mars twilight wave clouds (ripples, veils, iridescence) | a big body, rings or an eclipse in the sky; high clouds at dusk |
| references/lookdev-airless.md | 3h cratered ground at a grazing Sun (Mercury); 3i sunrise without air, corona, zodiacal light; 3s ejecta as sunlit dust, a moving body over plates (DART) | airless worlds, impacts |
| references/lookdev-night.md | 3n naked-eye asteroid (Apophis); 3o a night lit by a new source; 3p historical sky + telescope zoom (1054); 3t starfields that survive compression | night skies and night events |
| references/long-video.md | 3r a long video from Short comps; 3r+ first 30 s; 3r++ say-see; 5 packaging, end screen, thumbnails | any long video |
| references/motion.md | shake as rotation below 3 Hz, gyro profiles, push speeds, motion blur; 3u judder at 24 fps; 3v time-rate test, flow maps, cloud decks | anything that moves |
| references/sound-voice.md | 3c mix numbers, harmony, synth recipes; 3c+ dopamine cycle, dread, phone band; 4 Kokoro narration | sound, music, voice |
| references/grade.md | AgX and other views measured in codes, contrast looks, CDL maths, halation and grain sizes | grading and finishing |
| references/values-color.md | value range, three value masses, contrast concentration, saturation budget, safe box | judging a frame |
| references/volumes.md | haze (Koschmieder), mist pass, volume scattering settings, dust and smoke on a laptop | air, dust, smoke |
| references/water-ice.md | Cox-Munk glitter, Fresnel at grazing angles, the Ocean modifier, ice and frost | water or ice |
| references/planets-sky.md | sky colours and sizes from other worlds (Mars dusk blue, Saturn from Enceladus...) | any alien sky |
| references/parallax25d.md | plates, light groups, shadow catcher, relighting, 2.5D pushes | plate-based shots |
| references/render-eng.md | sampling, light tree, resumable sample subsets, BVH, tiles | long renders |
| references/night-sky.md | limiting magnitudes, star colours and sizes, twinkle, airglow, the eye at night | stars at night |
| references/tde-look.md | a star torn by a black hole: pass distance, arcs, timing, colour | black-hole events |
| references/story-doc.md | narration structure, words per segment, claim first, loop endings | scripts |
| references/thumb.md | thumbnail text, faces/objects, small-size contrast, Test & Compare | thumbnails |
| references/algo.md | how Shorts and long videos are counted and recommended (2025-26), what to judge by | reading analytics |

## Scripts (run with `python -I`)
| Script | Does |
|---|---|
| scripts/trap_check.py SHORT_DIR | viewer-trap check of a Short's plan (beats.json, caps_spec.json) before the final render |
| scripts/caption_lint.py CAPS.json [--beats beats.json] | reading speed, line breaks, captions on hits; exit 1 on FAIL |
| scripts/sound_sync.py SOUND.wav BEATS.json | does every visible event have its own sound in the phone band |
| scripts/nlu.py demo OUT.wav | non-linguistic machine utterances, measured against their intended feeling |
| scripts/motion_judder.py VIDEO... [--json OUT.json] | motion speed per stretch vs the SOFT/HARD judder limits |
| scripts/flowmap.py | tileable noise, two-phase flow maps, sky-to-cloud-deck projection (import it; running it does a self-test) |
| scripts/frame_critic.py FRAME.png [--subject x0,y0,x1,y1] | value and colour rules as PASS/WARN/FAIL with a 3-panel sheet |
| scripts/glitter_measure.py PLATE.npy PLATE.json [wind] | sun-glitter width on a water plate vs Cox-Munk |
| scripts/figure2d.py BACKGROUND.png | posed 2D mannequins (7 poses) with contact shadows, moved off rocks |
| scripts/selftest.py | runs every script's self-test or help: do it after changing any script |

## Recording a lesson (keep the skill alive and lean)
- Put the new rule in the topic file it belongs to: extend a section or add the next letter (3w, 1e ...) with its
  sources, numbers and a label. Write the why and the measured numbers, not only the instruction.
- Touch this core only when the lesson changes the workflow or beats a top rule; replace, don't append. Keep the core
  under ~250 lines; split a topic file that passes ~300 lines and give it a contents list.
- A rule moves from STUDIED to TESTED only after it worked in our own render, mix, narration or analytics. Delete or
  mark CORRECTED any rule our own results disprove.
- New scripts go in `scripts/` with a usage docstring, a line in the table above and a case in `selftest.py`.
- Bump the version (minor for a lesson, patch for a fix), add a CHANGELOG line, commit and push.

## Not in this skill
Owner or channel private details, credentials, copyrighted transcripts or frames from others' videos.
