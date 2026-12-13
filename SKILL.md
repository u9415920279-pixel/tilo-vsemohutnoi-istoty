---
name: tilo-vsemohutnoi-istoty
description: Тіло всемогутньої істоти (Body of an Almighty Being) - the whole body of a space-CGI video maker, with a brain (facts, story, plan), eyes (look-dev), hands (Blender renders, comps), skin (finish, BT.709 encode), a voice (sound, music, narration), an immune system (check scripts, troubleshooting, tested commands) and a metabolism (saving the usage limit without losing quality). Tested rules for physically accurate space videos (Shorts 9:16 and narrated long videos) made with Blender 5.x from Python, numpy, ffmpeg and our own sound. Use it whenever you plan, script, look-dev, render, comp, finish, score, caption, check, fix or package a space-sky or "what you'd see there" video, even if the skill is not named (a giant planet over a landscape, a black hole, a dusk on Mars), whenever such a video looks or sounds wrong (banding, judder, washed colours, late sound), and after every lesson to record it. Також для запитів про космічне відео, шортс, рендер у Blender, звук, озвучку чи обкладинку.
---

# Тіло всемогутньої істоти - Body of an Almighty Being (living skill, v2.1.0, 2026-12-13)

One body for the whole craft of space CGI videos. Every organ is a job, and each has its tested rules, its check
scripts and the helper skills it calls. This file is the spine: the map of the body, the workflow, the rules that
decided our videos most often, and an index. The detail lives in `references/` and is read only for the job at
hand, so the skill stays cheap to load while nothing learned is lost.

## How to use it
1. Find your job in the body map or the workflow below and do its checks in order. Name in your plan the
   companion skills and agents of that organ you will load, and the step each one serves.
2. Open only the reference files that step names. Each starts with "Read when:" and a list of its sections. Section
   numbers are stable, so an old pointer such as "3d" still resolves (see the index).
3. Run the bundled scripts instead of rewriting them, and copy commands from `references/commands.md` instead of
   composing them from memory: every block there says where and when it ran. A script's docstring is its manual
   (input format, flags, pass and fail limits): `python -I scripts/<name>.py --help` prints it.
4. Something looks, moves or sounds wrong? Start in `references/troubleshoot.md`: symptom, cause, fix, and where the
   rule lives.
5. When the job is done, record what you learned (last section). That is what makes this body stronger each time.

Evidence labels: **TESTED** = worked (or failed) in our own render, mix, narration or analytics; **MEASURED** = a
number taken from our files; **STUDIED** = from sources, not yet proven here; **TO TEST** = an open experiment;
**CORRECTED** = an earlier rule our results overturned (the old number stays, so nobody re-learns it);
**UNRESOLVED** = two numbers our files could not reconcile: say so, never pick one silently. Trust TESTED over
STUDIED when they disagree.

## The body (which organ does the job)
| Organ | Its job | Reference files | Scripts | Companions, if installed |
|---|---|---|---|---|
| Brain | topic, facts, story, plan | facts, shorts 1-1b, story-doc, long-video, algo | trap_check, saysee | skills astropy, sympy, uncertainty-and-units, viral-hooks, viral-youtube-shorts, yt-script; agents physics-checker, topic-scout |
| Eyes | look-dev, judging every frame | camera-finish 3a+, lookdev-skies, lookdev-airless, lookdev-night, planets-sky, night-sky, tde-look, values-color, figures | frame_critic, glitter_measure, figure2d | skills eyes, blender-lighting-lookdev, lighting, camera-cinematography, watch |
| Hands | build, render, comp | blender, render-eng, parallax25d, volumes, water-ice | hold_awake, flowmap | skills blender-core (load it first), blender-rendering, blender-geometry-nodes, blender-hardsurface-modeling, blender-sculpting, materials, vfx-fx, compositing, sculta, blender-asset-qa; agents blender-artist, render-engineer |
| Muscles | everything that moves | motion | motion_judder, flowmap | skills blender-animation, camera-cinematography |
| Skin | finish, grade, encode | camera-finish 3a, 3d, grade, lookdev-night 3t, commands | av_check, held_grain | skills ffmpeg-llm:ffmpeg, compositing |
| Voice and ears | sound, music, narration, captions | sound-voice, shorts 1c-1d | sound_sync, loudnorm, caption_lint, nlu | skills sound-design-film, eyes, transcribe-so:transcribe |
| Face | titles, thumbnails, chapters, publishing | long-video 5, thumb, algo | - | skills yt-package, yt-seo, yt-chapters, short-video-distribution; agents packager, test-audience |
| Immune system | checks, troubleshooting | troubleshoot, commands | av_check, selftest, skill_lint | skill harness-engineering; agent qa-reviewer |
| Memory | recording lessons | the last section of this file, CHANGELOG.md | skill_lint --against | skill skill-creator |
| Metabolism | spending the usage limit without losing quality | economy | quiet, agent_cost | skill explain-usage |

Companions are optional. The rules here carry the job alone, so never stop because a companion is missing. When one
is installed, load it for its craft and keep this skill's numbers as the brief: where a companion's general advice
and a TESTED rule here disagree, the tested rule wins for our videos.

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
   (`references/shorts.md` 1b). Write the plan as files first (`assets/plan-template/`: beats, captions, music)
   and run `scripts/trap_check.py` on it. LONG: `references/long-video.md`, narration by `story-doc.md`.
3. **Look-dev before any long render** - probes at reduced size; the matching case file (`lookdev-skies.md`,
   `lookdev-airless.md`, `lookdev-night.md`, `figures.md`); the shot checklist (`camera-finish.md` 3a+); the deep
   notes (`planets-sky.md`, `values-color.md`, `volumes.md`, `water-ice.md`, `night-sky.md`, `tde-look.md`). Look at
   every probe as an art director; max 3 rounds per question.
4. **Render** - `references/blender.md` + `render-eng.md`; plates and 2.5D (`parallax25d.md`); a resumable queue
   with absolute paths and `scripts/hold_awake.ps1` on a laptop (`references/commands.md`).
5. **Motion** - time-rate test for every volume, judder limits for every move (`references/motion.md`);
   `scripts/motion_judder.py` on the cut, `scripts/flowmap.py` for drifting clouds and haze.
6. **Finish and encode** - decide camera-POV or eye-POV first, float frames in, grain/halation sizes, BT.709 tags
   written inside the filter chain (`camera-finish.md` 3a, 3d; `grade.md`). Dark scenes: held grain and a banding
   check after a YouTube-like test encode (`lookdev-night.md` 3t; `scripts/held_grain.py`).
7. **Captions and labels** - `references/shorts.md` 1c; `scripts/caption_lint.py`. An on-screen "CGI" label and the
   description line "Simulation, not real footage".
8. **Sound** - build -> silence -> hit cycles, phone band, loudness (`references/sound-voice.md`);
   `scripts/sound_sync.py`, then `scripts/loudnorm.py`. A machine's voice: `shorts.md` 1d and `scripts/nlu.py`.
   LONG: narration first (section 4), its lengths are the timeline.
9. **QA on the encoded file** - `scripts/av_check.py` (tags, size, loudness, true peak; `--cambi` for dark scenes),
   `scripts/motion_judder.py`, frame 0 with `scripts/frame_critic.py`, and the whole video seen at phone size (the
   `eyes` skill: a defect check, not a forecast); captions true at every moment; the ending and the clock
   consistent with physics. LONG: `scripts/saysee.py` on the final timeline.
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
- STUDIED limits, TESTED by the lint on our Shorts: captions <= 15 cps, 2 lines, blocks not word-by-word, no new
  caption from 0.5 s before to 1 s after a hit; fill ~230 not 255. TESTED layout (1080 x 1920): caption top >= 190 px
  under a one-line clock, >= 210 px under a two-line info block that reaches 165 px. [shorts 1c, camera-finish 3a+,
  3d, 3l]
Facts
- TESTED: every number on screen is computed or cited; "the first / the closest since" fails most often against
  the recent past; famous quotes are often paraphrases. Fact-check the ending too: with a clock on screen, every
  frame's brightness must fit its time. Label it "Simulation, not real footage" / CGI. [facts 6, camera-finish 3d]
Look
- STUDIED + TESTED: one motivated key light; black level by medium (with air p1 20-50 tinted like the sky, vacuum
  8-10, night with air 8-18); only the hottest source clips. [camera-finish 3a+]
- 9:16 layout (CORRECTED from 16:9 rules): subject and figures inside y 0.15-0.65 of the height (title and buttons
  sit below), horizon at 0.55-0.70, a scale cue >= 2.5 % of frame height (1.5 % reads only against the brightest
  band). The size is necessary, not sufficient: a 58 px figure in front of rocks vanished; stand it against the
  bright haze band or the sky. [camera-finish 3a+, figures 2]
- TESTED: float frames into the finish (PIL turns a 16-bit PNG into 8-bit and every highlight blooms the same);
  resize DATA plates (distance, masks, ids) with NEAREST only. [camera-finish 3d, 3l]
- TESTED: encode BT.709 with the three colour tags written inside the filter chain (untagged BT.601 shifts greens
  and blues; the same tags given as command-line options after a filter chain left two of them unknown).
  `scripts/av_check.py` must show bt709 three times. [camera-finish 3d]
- TESTED: a dark sky bands after YouTube's encode, and fresh grain on every frame made it worse. Grain held for 12
  frames on a locked camera plus dither fixes it; judge by CAMBI after a YouTube-like test encode (under 5), never
  in the master. [lookdev-night 3t]
Motion
- TESTED: camera shake is a rotation below 3 Hz from measured gyro profiles; fast sines alias into jitter at 24 fps.
  [camera-finish 3d, motion]
- MEASURED: 24 fps on phones - keep sustained motion (0.5 s or more, any direction; flashes, cuts and
  whips do not count) under SOFT = width / (7 x fps) px per frame
  (6.4 on a 1080-wide Short); above HARD = 2.5 x SOFT slow it down, streak point sources along the motion (to test
  on a phone), or make that Short at 30 fps (an even cadence; the px-per-second limit does not rise). [motion 3u]
- TESTED: time-rate test before animating a volume: px/frame = v / d x rate / fps x f_px. Under ~0.2 it reads as
  still (soft clouds, measured: still at 0.3, moving at 0.9); up to SOFT stream it with a variance-preserving flow map; over ~25 a long exposure shows steady streaks
  (draw it static and streaked, clouds too - that is the honest picture). [motion 3v]
Sound
- TESTED: master -14 LUFS; ask loudnorm for TP -1.5 to land under -1 after AAC; re-measure the encoded file.
  [sound-voice 3c]
- TESTED: 2-4 cycles of anticipation -> 0.3-0.6 s of total silence (cut on the reverberated mix) -> a hit ON the
  event, the biggest at the payoff; rotate the anticipation device between Shorts. [sound-voice 3c+]
- TESTED: phones play ~300-4000 Hz: every visible event needs its own sound there, louder than the bed; sub-only
  rumbles and braams vanish. [sound-voice 3c+]
- TESTED: narration in flowing 9-13-word sentences, emphasis by a short break before the key word, checked with a
  speech recogniser (WER 0). LONG: music 12-16 dB under the voice. [sound-voice 3c, 4]
Long videos
- TESTED: anchor every visible event to the word that names it (picture may lead by <= 3 s, never lag > 1 s); the
  open = the promise at frame 0 + one preview shot per chapter, first change <= 2 s, no still > 4 s in 0:00-0:30.
  TO TEST (working number): after 0:30 a stretch with no visible change longer than ~10 s is a defect (26 s of dark
  static dusk under narration failed). [long-video 3r+, 3r++]
- TESTED: thumbnails from a clean comp still (no overlays to paint out), words beside (never on) the sky object,
  readable at 168 x 94. STUDIED: chapters show only if the first is 0:00, there are >= 3 and each lasts >= 10 s.
  [long-video 5]
Pipeline (8 GB laptop)
- TESTED: at most two heavy jobs (a third filled C: through the pagefile); frames as JPEG q97 written to .tmp, then
  renamed; absolute paths for every output and log; never edit a bash script or a comp file while a run uses it.
  [camera-finish 3d, 3l]
- TESTED: a long job on a laptop needs the keep-awake script: in Modern Standby three renders froze for 6-10 hours
  each, and none since it runs with every job (`scripts/hold_awake.ps1`). [camera-finish 3l]
- TESTED: frame metrics (first change, still stretches, the values critic) did NOT predict stay across 28 Shorts;
  topic and promise did. Use them to catch defects, not to forecast. [camera-finish 3d]
Limit (the metabolism)
- MEASURED: every turn re-sends the whole context (274 k tokens a turn on average in a 434-turn session) and a
  helper agent starts at 76-110 k before it reads anything. So batch independent calls in one turn, print only
  verdict lines (`scripts/quiet.py`), and use agents only for blind or truly parallel work, each with one filtered
  17-40 KB input. Never save on facts, eyes or checks of the encoded file. [economy E1-E3, E8]

## Index
The files from grade.md down to algo.md, and motion.md, are the deep notes of 2026-12-09: every rule checked by a
sceptic against primary sources, with exercises that have pass checks, and their Blender 5.3 API claims run in
Blender. The recipes and tests they cite by id belong to the original study notes and are not bundled; each header
says so.

| File | Inside | Read when |
|---|---|---|
| references/economy.md | E1 measured costs of turns, agents, output and images; E2 when helpers pay; E3 quiet output; E4 reading by section; E5 pictures; E6 edits; E7 turns, sessions, handoffs; E8 what never to cut; E9 tools tried | before agents or a long session; when the limit is low |
| references/troubleshoot.md | 58 symptoms in 7 groups, each with cause, fix and where the rule lives | something looks, moves or sounds wrong |
| references/commands.md | tested ffmpeg, ffprobe, Blender, loudness and check commands; the order of steps of a Short and of a long video; project tools that are not bundled | before typing a command |
| references/shorts.md | 1 frame 0, first 3 s, stay-rate data, worst formats; 1b viewer trap (gate, promise, pace, loop); 1c voiceless captions, reading speed, hit window, caption and clock layout; 1d a machine as a character | any Short: hook, captions, layout, pacing, loop |
| references/facts.md | 6 computed or cited numbers, superlatives vs the recent past, ancient skies (JPL Horizons), paraphrased quotes, variety and franchise-word check, the ending and the clock as claims | any number, superlative, quote, title word or ending |
| references/figures.md | 2 people and astronauts at 29-120 px: background beats size, proportions, poses, walk, the suit, distance arithmetic | a person, astronaut or scale cue in frame |
| references/blender.md | 3 Cycles on a weak CPU, what our renders cost, 5.x API traps (absolute paths, compositor, Sky sun_rotation, lens shift unit); 3b modelling from Python | building or rendering a Blender scene |
| references/camera-finish.md | 3a camera realism; 3a+ shot checklist, 9:16 layout, black level by medium, push sizes; 3d finish, encode, BT.709 tags, sun glitter, frame-0 tests; 3l pipeline bugs and laptop limits | composing a shot, finishing, encoding, checking a final |
| references/lookdev-skies.md | eye-adaptation targets by scene; 3e one world for several shots, haze, wet sand; 3f architecture under a sky; 3g giant object low over land; 3j giant world eclipsing the Sun over lava (Io); 3k under Saturn's rings; 3m point Sun, giant moon, thin haze (Pluto); 3q a sky lit by rings; 3w Mars twilight wave clouds | a big body, rings or an eclipse over land; eye adaptation; dusk clouds |
| references/lookdev-airless.md | 3h cratered ground at a grazing Sun (Mercury); 3i sunrise without air, corona, zodiacal light, eye-glare veil, Sun plates; 3x a ground-POV event WITH air (Tunguska): skyline, Sun lamp vs Sky Texture, grass, witness; 3s ejecta as sunlit dust, a moving body over plates (DART) | airless worlds, impacts, eye glare; a ground-POV event with air |
| references/lookdev-night.md | 3n naked-eye asteroid (Apophis), night white balance; 3o a night lit by a new source; 3p historical sky + telescope zoom (1054); 3t banding in the dark: held grain, CAMBI after a test encode | night skies, night events, banding in dark scenes |
| references/long-video.md | 3r a long video from Short comps, chapter driver, cloud clock; 3r+ first 30 s, still-stretch limits; 3r++ say-see window, chunk re-encode, post push; 5 chapters, end screen, thumbnails | planning, assembling, fixing or packaging a long video |
| references/motion.md | shake profiles in degrees, pan limits, easing and keyframe facts, motion blur, walk timing; 3u judder limits SOFT and HARD, 30 fps; 3v time-rate test, f_px, flow maps, cloud clock | anything that moves: camera, clouds, plumes, stars, a figure |
| references/sound-voice.md | 3c loudness, long-video music level and ducking, silence devices, harmony, synth recipes; 3c+ build-silence-hit cycle, dread, the phone band, event sounds; 4 Kokoro narration | any sound, music, mix, loudness or narration job |
| references/grade.md | AgX and other views in code values, EXR output, tone-mapping outside Blender, CDL maths, halation and grain sizes, film grades | choosing a view, tone-mapping, grading |
| references/values-color.md | the rule table of frame_critic.py (R1-R22), safe boxes, horizon and f_px from the camera, haze by distance, DOF limits, night look, saturation budget | judging a frame, reading frame_critic output |
| references/volumes.md | haze from visual range (Koschmieder), Mist pass, height fog, Cycles volume settings and cost, cloud extinction, Enceladus plume, Mars dust and blue sunset, light shafts, Sun energy per planet | haze, fog, dust, clouds, plumes, light shafts |
| references/water-ice.md | water roughness by case, glitter reach rule, Cox-Munk glitter, Fresnel, the Ocean modifier, sea ice and clear ice, Enceladus surface numbers, airless shadow fill | water, wet sand or ice |
| references/planets-sky.md | Sky Texture models and units, the matching Sun lamp, other stars; Mars dust and Titan skies; planet-shine lux; disc shading; Saturn's rings, the view from Enceladus | any alien sky; Sky Texture or planet-shine setup |
| references/parallax25d.md | pan, zoom and slide maths from one still, cards, camera projection, light-group relighting, eclipse dimming factors from one plate, shadow catcher, overscan, lens shift unit | a shot built from plates or stills |
| references/render-eng.md | per-light and Sun-sweep plates, clamps and seed by case, light tree, resumable sample subsets, BVH, tiles and disk, Windows QoS | planning a long or heavy render |
| references/night-sky.md | star counts, limiting magnitude, star colours, the eye at night, moonlight, twilight depth, point-source light and shadows, meteors, twinkle, aurora, sidereal drift | stars, the Moon, meteors or aurora at night |
| references/tde-look.md | a star torn by a black hole seen from 1 AU: pass distance, arms, clock, power, colour; Blackbody clamp above 12,000 K | black-hole events; sources hotter than 12,000 K |
| references/story-doc.md | STUDIED narration rules: anchor line to shot, one quantity per sentence, causal bridges, sentence length, words per segment, claim first, loop endings | writing narration |
| references/thumb.md | STUDIED thumbnail specs, Test & Compare rules, legibility at small size, titles, negative words, plate lens and shift formulas | making or judging thumbnails and titles |
| references/algo.md | STUDIED YouTube system facts 2025-26: views vs engaged views, seed test, decay, cadence, related video, end-screen limits, Test & Compare | reading analytics, deciding what to judge by |

## Scripts (run with `python -I`)
| Script | Does |
|---|---|
| scripts/trap_check.py PLAN_DIR [--voiceless] | viewer-trap check of a Short's plan before the long render: frame-0 sound and text, pace, payoff, loop (voiceless when beats.json has `"voice": []`) |
| scripts/caption_lint.py CAPS.json [--beats beats.json] | reading speed, line breaks, captions on hits; exit 1 on FAIL |
| scripts/sound_sync.py SOUND.wav BEATS.json | does every visible event have its own sound in the phone band |
| scripts/saysee.py PLAN.json | LONG: is each picture event inside the say-see window of the word that names it |
| scripts/av_check.py VIDEO [--short or --long] [--cambi [--vp9] [--at S] [--len S]] | the encoded file: colour tags, size, fps, audio, loudness, true peak, black edges, banding after a YouTube-like encode |
| scripts/loudnorm.py IN OUT | two-pass loudness to -14 LUFS with TP -1.5, then re-measures the result |
| scripts/held_grain.py IN.mp4 OUT.mp4 [--from S] [--to S] | grain held for 12 frames plus dither against banding in dark scenes (locked camera) |
| scripts/motion_judder.py VIDEO... [--json OUT.json] | motion speed per stretch vs the SOFT and HARD judder limits |
| scripts/frame_critic.py FRAME.png [--subject x0,y0,x1,y1] | value and colour rules as PASS/WARN/FAIL with a 3-panel sheet |
| scripts/flowmap.py | tileable noise, two-phase flow maps, sky-to-cloud-deck projection (import it; running it does a self-test) |
| scripts/figure2d.py [BACKGROUND.png] | posed 2D mannequins (7 poses) with contact shadows, moved off rocks |
| scripts/glitter_measure.py PLATE.npy PLATE.json [wind] | sun-glitter width on a water plate vs Cox-Munk |
| scripts/nlu.py demo OUT.wav | non-linguistic machine utterances, measured against their intended feeling |
| scripts/hold_awake.ps1 -WaitPid PID | keeps a laptop out of standby until a long job ends (PowerShell) |
| scripts/skill_lint.py [SKILL_DIR] [--against OLD_DIR] | health of this skill: frontmatter, index, pointers, scripts, version; with --against, proof that no file, number or label was lost |
| scripts/quiet.py [--log FILE] -- CMD ... | runs a command, prints only its verdict lines, the tail and the exit code; the whole output in a log |
| scripts/agent_cost.py DIR [OUT.json] | what each helper agent cost: turns, tool calls, fixed start, peak context, input over all turns, output |
| scripts/selftest.py | runs every script on synthetic data, then the lint: do it after changing any script |

Plan files: `assets/plan-template/` holds a working beats.json, caps.json and music.json of a voiceless Short and a
README with every key and which script reads it. Copy the folder, change the numbers, run the checks.

## Working with helper agents (sub-agents, workflows)
- Give each helper one filtered worklist: the findings and the files it must touch, 20-40 KB. A helper told to
  "read all the reports" spent its whole budget reading and changed nothing (it happened twice).
- One owner per file: two writers never share a file. Freeze a copy of any check script the helpers run.
- A helper's report is a claim. Check it against the files (`scripts/skill_lint.py --against OLD_DIR`, a diff)
  before you build on it.
- Whether a helper pays for itself at all, and what it costs: `references/economy.md` E1-E2.

## Recording a lesson (keep the body alive and lean)
- The law: nothing learned may be lost. Put the new rule in the topic file it belongs to: extend a section or add
  the next letter (3y, 1e ...) with its sources, numbers and a label. Write the why and the measured numbers, not
  only the instruction. A rule our results disprove is marked CORRECTED and keeps its old number next to the new.
- A defect you met goes into `references/troubleshoot.md` as a row (symptom, cause, fix, where). A command you had
  to work out goes into `references/commands.md` with where and when it ran.
- Touch this core only when the lesson changes the workflow or beats a top rule; replace, don't append. Keep the core
  under ~250 lines; split a topic file that passes ~300 lines and give it a contents list.
- A rule moves from STUDIED to TESTED only after it worked in our own render, mix, narration or analytics.
- New scripts go in `scripts/` with a usage docstring, a line in the table above and a case in `selftest.py`.
- Before the commit: `python -I scripts/selftest.py` (it ends with the lint) and
  `python -I scripts/skill_lint.py --against PREVIOUS_COPY`. Bump the version (minor for a lesson, patch for a fix,
  major for a rebuild), add a CHANGELOG line, commit and push.

## Not in this skill
Owner or channel private details, credentials, copyrighted transcripts or frames from others' videos.
