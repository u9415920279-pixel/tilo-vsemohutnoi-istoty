---
name: space-cgi-artist
description: Self-improving craft notes for making physically accurate space CGI (Blender 5.x from Python, numpy compositing, local TTS narration) for YouTube Shorts and long videos - frame-0 hooks, small human figures in landscapes, landscape render settings, narration prosody, sound, packaging. Every rule carries its evidence and status (TESTED / STUDIED). Use when planning, modelling, rendering, narrating or packaging a space-sky video, or drawing a human/astronaut figure for one; update it after every lesson.
---

# Space CGI Artist (living skill, v0.30.0, 2026-12-12)

One skill that gets better every time. **After each lesson or each finished video: add or correct a rule here,
bump the version, add a CHANGELOG line.** A rule moves from STUDIED to TESTED only after it worked in our own render,
narration or analytics. Remove rules that our own results disprove.

## The learning loop (use for every new craft skill)
1. Study a tutorial frame by frame (transcript -> key timestamps -> ffmpeg frames -> read the values on screen).
2. Pick a real reference (photo, master's work) of the same subject. Study only; never reuse it in a video.
3. Make it (PIL/numpy drawing or a Blender script).
4. Compare side by side at full size AND at the size it appears in the video; list 3 differences.
5. Fix the biggest one, max 3 rounds; keep before/after; write the rule here.

## 1. Frame 0 and the first 3 seconds (Shorts)
Source: 10 breakout space Shorts (Nov-Dec 2026) taken apart frame by frame; our own analytics.
- STUDIED: something moves at frame 0 (no fade, logo or still) - 9 of 10 breakouts.
- STUDIED: frame-0 text = the surprise itself (a claim or "what if"), <= 10 words, top third, 2 lines. A date/place line
  goes second, never alone.
- STUDIED: sound at full level within 0.3 s; a visible change (cut, zoom, number swap) at ~2 s.
- STUDIED: an on-screen counter makes a slow event move within 3 s.
- STUDIED: something familiar (Earth, a person, the Sun) sets the scale; a dark opener needs ONE big glowing subject.
- TESTED (own analytics): ground-POV spectacle ("what you'd see standing there") holds 45-48% of viewers;
  concept/sound/"nothing happens" openers 17-29%. Caveat: since 2025-03-31 Shorts views count every replay (and TV
  co-view estimates since Nov 2026), so engaged/views runs low on loop-heavy Shorts; compare like with like, or read
  Studio's own "stayed to watch" (references/algo.md).
- TESTED: a re-cut with the payoff + text at frame 0 got ~6x the views of the first cut.
- TESTED (our 28 Shorts, retention curves): the 80k hit was not the best in swipe-stay rate (37.5% vs a 35-48%
  normal) but 60% watched to the last frame and many rewatched (average view 96%). Judge a Short by end retention and
  rewatches, not only by the swipe rate. Loop-friendly endings (last image leads back into frame 0) get 115-155%.
- TESTED (Mercury Short, eyes on the final 2026-12-10): a frame-0 "glimpse of the climax" fails when the climax IS a
  stop. The glimpse of the Sun stalled at its peak held 4.3 s with nothing moving (first change 4.7 s). Fix without new
  plates: glimpse the span that runs INTO the stop (bead breaks the horizon -> disc swells for 1.8 s -> eases to the
  stall over 2.8 s). Motion from frame 0, the counter ticks, and the frame still says "it stops". For any slow or
  stalling event, choose glimpse keys where the subject moves >= half its own size in the first 2 s.
- TESTED: the three worst formats: a lab experiment (6.6% stayed), a sound concept with nothing to see (18%), an
  event where nothing visibly happens for most of the Short (28.5%, steady slide after ~5 s). Show a visible change
  every 3-5 s.
- STUDIED (values study): captions are often the brightest thing in the frame; set them at ~200-230 px from the top
  of a 1920 frame with fill ~230, not 255, so the subject owns the brightest pixels.

## 1b. The viewer trap (gate -> promise -> pace -> loop)
Sources: YouTube Help 12220281 (definitions), Galloway/Gileta 2023 (5,400 Shorts, 3.3 B views), Jenny Hoyos (Creator
Science 167), vidIQ loop case, Loewenstein's information-gap theory. Creator numbers, not YouTube's: YouTube publishes
no thresholds. Run `scripts/trap_check.py SHORT_DIR` on beats.json + caps_spec.json BEFORE the final render.
- Facts: a view = every start incl. replays; an engaged view = stayed past the first seconds, no loops; "stayed to
  watch" (Studio only) is the real gate number. Our engaged/views proxy (30-48 %) is diluted by replays.
- STUDIED: viewed-vs-swiped < 60 % rarely spreads, 70-90 % is where breakouts sit; first second "like a thumbnail".
- STUDIED, 1 GATE (0-1.5 s): frame 0 = the payoff's most striking moment, moving; 3-10-word text = the surprise; first
  spoken word <= 0.5 s (a silent opening under the text wastes the gate); words a 10-year-old reads. Voiceless Shorts
  (owner, 2026-12-12): the first SOUND event <= 0.3 s and the frame-0 caption carries the surprise instead.
- STUDIED, 2 PROMISE (by 3 s): curiosity needs a SPECIFIC open question - tell the viewer what to wait for and put a
  counter on screen that runs toward it (clock, distance to closest approach, day count, separation closing).
- STUDIED, 3 PACE: a turn every 3-5 s ("but / then / so"); no silent hold > 0.8 s unless the picture changes hard in
  it; payoff at 75-90 % of the length.
- STUDIED, 4 LOOP: end <= 1-1.5 s after the payoff (Hoyos: one second cut from the end lifted retention 83 -> 88 %);
  the last line (read aloud, or the last caption in a voiceless Short) must run into the first; the last picture leads
  into frame 0.
- TESTED (14 own Shorts, 2026-12-11): a pixel match between the last and first frame did NOT go with average % viewed
  (rho +0.19, p 0.52): the best pixel loop got 84 %, the best viewing (155 %) had no pixel loop but a question loop
  (viewers rewatch to count "five images"). Build the loop in the story, not only in the pixels.
- TESTED (trap_check on 4 Shorts in production, 2026-12-11): every one ran 1.9-4.0 s past the last word, and the
  Apophis cut opened with 2.3 s of no voice. These are now fixed before render, not after.

## 1c. Voiceless Shorts: captions carry the facts, sound carries the feeling (2026-12-12)
Sources: Szarkowska & Gerber-Moron 2018 (PLoS ONE, eye tracking at 12/16/20 cps); Mayer's modality principle (17/17
tests, median d 1.02; failed to replicate on a lightning animation, Erasmus); silent-film intertitle practice.
Run `scripts/caption_lint.py CAPS.json --beats beats.json` before film_finish (exit 1 on FAIL).
- STUDIED: with a caption on screen viewers spend ~40-60 % of its time READING it, not watching. Comprehension was
  equal at 12, 16 and 20 cps, but slow captions get re-read (2 of 3 vs 1 in 5). Read once, then leave: hold about
  the 15-cps reading time, at most ~2.6x it.
- STUDIED: animation + voice is understood better than animation + text, most of all when the content is fast and
  dense (both text and picture use the eyes). Voiceless costs comprehension; shrink the cost, don't ignore it.
- STUDIED: <= 15 cps for an international feed (same-language norm ~15; fluent readers 17-20; ~28 breaks
  comprehension). 2 lines (3 at most), one idea per caption, change it on a cut or beat.
- STUDIED: "text sets up, picture pays off" - a NEW caption appearing pulls the eye, so no caption onset from 0.5 s
  before a big event to 1.0 s after it. Put the line before the event ("6 minutes later, the ground shakes" lands
  0.75 s before the shake), or after its first second.
- STUDIED: block captions, not word-by-word: scrolling word-for-word text drew ~2x the fixations (Martinez & Linder
  2010). Break lines at phrase boundaries, never after "the / of / in / over" (equal comprehension, higher load).
- TESTED (lint on 3 Shorts in production): narrated scripts turned 1:1 into captions ran at 15-17 cps, and 3 of 3
  had a caption appearing on a hit. Rewritten to 10-15 cps with >= 1 s of no new text at every hit (0 FAIL, 0 WARN).
- TO TEST: voiceless vs voiced on this channel (15 scheduled Shorts keep their voice, the new ones have none):
  compare stayed-to-watch, average % viewed and end retention by topic type from 12-28.

## 1d. A machine with a character in a voiceless Short (Philae, 2026-12-12)
Sources: Juslin & Laukka 2003 (Psychol Bull, 104 vocal + 41 music studies: one shared emotion code); Read & Belpaeme
2014 (HRI: robot non-linguistic utterances are read through the situation; aligned sound + action amplifies) and
2015/16 (heard as prototypical categories); Scholl & Tremoulet 2000 + Heider & Simmel 1944 (self-propelled change
reads as alive). `scripts/nlu.py demo OUT.wav` makes 5 utterances and measures them against the intent.
- STUDIED: the feeling comes from the shared code: joy = fast, high, wide, bright, rising end; sadness/tired = slow,
  low, narrow, dull, falling, soft; alarm = fast, high, irregular; a rising end = a question.
- STUDIED: the picture decides how a machine's sound is read. One short utterance per story beat (<= ~5 in 30 s), ON
  the frame it belongs to, its feeling agreeing with what we see; replace a generic ping there, don't stack on it.
- STUDIED: show self-propelled change where the facts allow it (Philae's real spin-up after touchdown, flywheel off,
  ~13 s per turn) - it reads as alive without any sound.
- MEASURED (nlu.py): a small glassy radio tone (partials 1-3, 7 Hz vibrato, a consonant tick per syllable, log
  glides) met all 5 cue checks: alarm 2182 Hz / 12.8 syl/s, tired 676 Hz / 2.0 syl/s / centroid 1026 Hz, joy and
  question end +21 / +36 st/s, uh-oh and tired -18 / -6.7 st/s.
- MEASURED (Philae mix, phone band 300-4000 Hz): the first gains sat 1-10 dB UNDER the bed (breathing, heart, drone)
  = gone on a phone; +3.4 to +4.7 dB over it shows each utterance as its own contour. Silences and peak unchanged.
- Own timbre, never a film robot's voice; the description says the machine's voice is sound design.
- TO TEST: the owner's ear; after 01-05, retention around the beats vs the voiceless Tanis/DART (n = 1, a hint).

## 2. Small human figures in landscapes
- TESTED (2D test on a Mars frame): a 29 px figure reads only against the brightest haze band; in front of rocks
  it vanishes even at 58 px. Background beats size.
- TESTED (owner feedback "monsters"): ball head on a thin neck + stick limbs + square shoulders = alien/robot.
  Use: head ~1/7.5 of height (0.23 m of 1.75 m), neck hidden, sloped shoulders, tapered limbs, hands and feet.
- TESTED: gaps of light (arms 10-15 deg off the body, legs apart) make the silhouette read as a person.
- STUDIED: from the front a walking person looks like a standing one; the stride reads from the side.
- On airless/thin-air worlds show an astronaut (round helmet, bulkier suit, backpack): more readable and true.
- STUDIED + TESTED in 2D (6 figure-drawing lessons, 3 look-and-fix rounds; reads at 29 px and 90 px):
  - Proportions as fractions of height: head 0.13 (draw it small: a big head reads as child/alien); chin 0.87;
    shoulder joint 0.80-0.82; elbow and waist 0.63; hip 0.53; crotch ~0.48; fingertips 0.38; knee 0.285.
  - Shoulders slope 20-30 deg from the neck (0.85 h) to the shoulder point (0.79 h); arm joints sit inside/below that
    line (arm balls above it = "epaulette monster").
  - Gaps of light: wrists 0.12-0.14 h from the centre line, feet 0.13-0.18 h apart.
  - Never symmetric (contrapposto): pelvis tilts 4-8 deg up on the weight leg, shoulders 2.5-5 deg the other way,
    neck pit plumb line within a foot length of the weight ankle, free knee bent 10-20 deg.
  - Looking up is invisible from straight behind: turn 45-60 deg (lost profile), head pitch 35-45 deg (only ~25% from
    the neck), torso lean back 1-3 deg. For a pure back view add a gesture (hand shading the eyes, hands in pockets).
  - Side view reads action best (stride, lean, astronaut backpack); 3/4 is most natural in a landscape.
  - Walk contact: step 0.41 h, legs +-22 deg, front toes up 15-20 deg, back heel up 25-35 deg, arms opposite, lean 3-5 deg.
  - Astronaut (1.75 m wearer): helmet 0.30 x 0.33 m on the neck ring, no neck; backpack ~0.45 x 0.25 x 0.63 m
    (Apollo PLSS 66 x 45.7 x 25.4 cm), its corners showing beside the helmet from behind; limbs 1.22x thicker,
    knees bent 10-15 deg, arms 10-20 deg out.
  - Small size: limbs >= 1 px at final size; shrink by area averaging from >= 1600 px (Lanczos leaves halos);
    far figures slightly lighter; soft contact shadow 1.05x stance width, 0.045 h tall, blurred.
  - Perspective check: camera height = figure height x (feet_y - horizon_y) / figure_px. Figures of different sizes on
    the same feet line are not one consistent perspective.
- scripts/figure2d.py: a tiny 3D mannequin (skeleton + oval cross-sections as fractions of height), posed by joint
  maths and projected from any angle; 7 poses (look-up 3/4 back, back, shading eyes, contrapposto, walk, astronaut
  back/side); auto-moves figures off rocks; contact shadows. Usage: figure2d.py BACKGROUND.png.
- Blender route: skin modifier on a skeleton at the landmark heights with per-vertex radii from the same tables,
  Subdivision 1-2 (can generate an armature). Metaballs are fine for 20-120 px. The free CC0 "Human Base Meshes"
  bundle is better only for figures larger than ~150 px.
- Camera maths: with a 24 mm lens on a 36 mm sensor at 1920 px frame height, a 1.75 m figure 1.5% of frame
  height (29 px) stands ~77 m away.

## 3. Landscape renders (Blender 5.x Cycles, weak CPU)
STUDIED (8 tutorials), not yet A/B tested on our scenes:
- Adaptive sampling: noise threshold ~0.03, min samples 16-20, max ~256 as a ceiling (a fixed low cap makes the
  threshold do nothing). Reported ~60% faster at equal look.
- OIDN denoise with albedo + normal passes. Seed: animated for a normal animation, but ONE fixed seed for plates that
  are summed, cross-faded or keyframed (else the noise pulses). Plates that are summed, relit or scaled: both clamps 0.
- Light paths split by type: diffuse 2, glossy 1, transmission 0 (2 for ice), volume 0, no caustics.
- Fast GI approximation for distant terrain. Light tree ON as soon as anything emits (glowing cards, lava, a city);
  off only for sun + world (references/render-eng.md R11).
- Simplify + camera/distance culling for scattered rocks.
- Write a Mist pass as 32-bit EXR (not 16-bit PNG) so haze can be tuned in compositing without re-rendering.
- Rock shading: Pointiness -> ColorRamp for dark crevices and light ridges; Gabor texture for wind ripples.
- Shadow terminator geometry offset ~0.1 against faceting at very low sun.
- TESTED (equirect probe + a marker at +X+Y, 12-10): Sky texture sun_rotation is the angle from +Y clockwise toward
  +X (seen from above), i.e. a compass azimuth when +Y = north. With +Y = view azimuth A: sun_rotation = (az_sun - A) mod 360.
- TESTED (12-10, found 62 MB of stray EXRs in new folders at the drive root): with `blender -b --factory-startup` and no
  .blend, a RELATIVE render path ("plates/x.exr") and "//" both resolve against the drive root, not the shell's cwd,
  while Python's np.save in the same script uses cwd: outputs split across two folders and the root fills up. Always
  pass an absolute output path (Git Bash: `$(pwd -W)/plates/x.png`).
- 5.x API: scene.compositing_node_group (not scene.node_tree; itself deprecated since 5.0, removal planned for 6.0,
  still works in 5.3); Sky texture MULTIPLE_SCATTERING; Boolean FLOAT solver. 154 of 158 API claims in references/
  were run in Blender 5.3 (results listed per file).

## 3a. Looking captured, not rendered (camera realism)
STUDIED (3 lessons, one by a VFX compositing supervisor):
- "Too clean, too perfect, too digital" means a missing camera behaviour, not missing model detail. A real camera
  adds lens distortion, depth of field, contrast, flare, softness, colour shifts, sensor grain, motion blur.
- A fake-looking render is often fixed by lower saturation + more contrast; real light is never one even colour.
- Finish every frame like a camera: luma grain (strongest in mid-tones), vignette, slight chromatic aberration,
  bloom/streaks only for point-like lights, optional tiny barrel distortion. If the shot is meant as the human EYE
  (e.g. eclipse adaptation), keep lens effects out and add only faint grain. Decide camera-POV or eye-POV per shot
  BEFORE any film emulation. Sizes on a 1080x1920 Short (film width maps to the 1920 side): grain sigma ~0.9-1.6 px,
  halation ring ~14-17.5 px, strength modest (references/grade.md R20-R21).
- Camera rig: Focal Target empty (Damped Track, -Z) + Focal Point empty for DOF (Copy Location with offset) +
  Follow Path ABOVE Damped Track in the constraint stack; high curve resolution; animate Evaluation Time so the camera
  eases, lags and catches up instead of moving at constant speed.

## 3a+. Cinematic shot checklist (from film VFX breakdowns)
STUDIED (7 studio breakdowns read frame by frame: The Martian, Interstellar, Gravity, Guardians 3, DNEG space reel,
Dune analysis; luma measured on key frames):
- One motivated key light, planned first; in space no fill except planetshine; fill takes the environment's colour.
- Subject against the light, exposed for the sky so it falls to silhouette; scale cue (person, rover, ship) >= 2.5%
  of frame height on a Short (48 px of 1920); 1.5% reads only against the brightest band (section 2).
- Black level by medium: with air the darkest 1% sits at 20-50/255 and shadows take the sky's colour (Mars grade:
  shadows ~RGB 60,25,14); in vacuum ~8-10. Only the hottest source clips and blooms; the rest stays under ~200
  (needs 16-bit/EXR frames into the finish, not 8-bit PNG). Night with air: p1 ~8-18.
- >= 3 depth planes fading into haze (none on airless bodies; use a mist pass).
- Horizon 80-90% down for sky-object shots in 16:9, ~30-35% for journey shots, never 50%. CORRECTED for 9:16 Shorts:
  rows below ~0.65 sit under the title/buttons, so keep the subject and any figure inside y 0.15-0.65 of the height
  and put the horizon at 0.55-0.70 (0.60-0.70 when the lower frame is a reflection). The giant object runs out of
  frame or gets >= 60% empty space. Long lens (25-50 deg FOV) makes sky objects huge.
- One hue family + one accent; warm key vs cool shadow; render neutral, then split-tone grade.
- Camera moves a crew could make: slow push <= 3-5%, pan, drift; no swoops. Lens effects only on the brightest source.
  A push is texture, not the change: 3% over 10 s moves the frame edge ~3 px/s, nobody notices it. The visible change
  every 3-5 s must be an event, a cut or a counter.
- Light wrap 3-10 px over silhouette edges (needs a matte pass).
- Cheap on a laptop: render static layers once as stills, volumes/geysers on black at half resolution, composite and
  push in 2.5D. Hero simulations (destruction, fluids) are out of reach: fake with 2D elements.
- TESTED (measured on our own finished Shorts 12-09): Mars shot crushed its shadows to 0 (p1 = 0) although Mars has
  dusty air; the red-giant beach (p1 = 51) and Betelgeuse (p1 = 25) already follow the rule. Lift black to 20-40 with
  the sky's tint on every world with air.

## 3d. Tested on our own pipeline (2026-12-09 evening)
TESTED (measured on our renders and tools, not only read):
- 16-bit frames are not 16-bit if PIL opens them: a 16-bit RGB PNG comes back as 8-bit (241 levels measured), so the
  Sun, white sand and a cloud edge bloom the same. Hand the compositor's float frame (values above 1.0 kept) straight
  to the finish in memory; then a 10x brighter light blooms wider (43 / 102 / 134 px for 1 / 10 / 100x measured).
- Camera shake is a ROTATION, set in degrees, and lives below 3 Hz. Products of 7-13 Hz sines alias at 24 fps: our
  old jolt put 49 % of its power above 6 Hz (peak 10.7 Hz) = digital jitter. Band-limited noise with measured gyro
  profiles fixed it (impact jolt peak 2.7 Hz, 7 % above 6 Hz; tripod 0.35 deg/s; standing handheld 88 % below
  0.5 Hz). Pick by story: tripod for sky events, handheld-still when "someone is there", walk only for POV.
  px per degree = focal/36 x frame long side x pi/180 (46.5 px/deg at 50 mm, 1920 px).
- Sun glitter: Principled water roughness 0.03 is a mirror (path 0.73 deg wide at a 3.9 deg source); 0.40 matched
  Cox-Munk for 3 m/s (1.5-1.8 deg measured vs 1.72 predicted: FWHM = 270 deg x sqrt(0.003 + 0.00192 U) x sin h).
  Measure, don't guess: scripts/glitter_measure.py on the plate.
- The reflection of a source at altitude h lands h below the horizon. From a camera z m high, water whose near edge is
  D m away covers only atan(z / D) below the horizon: 1.55 m over 46 m = 1.9 deg, so a 3.9 deg source reflected onto
  the SAND (measured: no glitter peak). Keep atan(z / D) > h + 1 deg (we used 3 m over 26 m = 6.6 deg).
- Grazing water smears dark mountains into long vertical columns (reflections stretch along the view direction, not
  across it): physics, not a bug; judge it with the sky comped in.
- Fact-check the ending, not only the numbers: our first black-hole cut showed a 730-Sun flash 2 h after the tear;
  the physics needs ~6 h, and frame 0 (a "glimpse of the end") inherited the error. When the clock is on screen,
  every frame's brightness must fit its clock time: use a timelapse jump hidden in the white-out, not a fast pop.
- Encode colour: RGB->YUV through PyAV/swscale defaults to the BT.601 matrix and leaves the stream untagged, while
  players and YouTube decode untagged HD as BT.709 (greens and blues shift; grey does not). Measured (255,140,0):
  Y/Cb/Cr 152/49/188 before, 149/55/184 after converting with dst_colorspace ITU709 and writing x264
  colorprim/transfer/colormatrix=bt709. Re-encoding an old master: scale=in_color_matrix=bt601:out_color_matrix=bt709
  plus the three -color tags. Check ffprobe shows bt709 three times.
- A climax glimpse at frame 0 measured with scripts/frame_critic.py and the separate `eyes` skill (phone view +
  attention model): old cut - value range 22 L*, the eye lands on the caption, first visible change 6.5 s; with the
  first second replaced by the climax (same caption, audio untouched) - range 42 L*, the eye lands on the subject,
  first change 0.4 s. Measure frame 0 of every Short this way before upload.
- TESTED (28 own Shorts, stay 7-48 %, Spearman vs swipe-stay, permutation p, 68 tests): frame-level eye metrics
  (first visible change, still stretches, frame-0 value/colour critic, first fixation under the UI, an all-rules
  score) did NOT predict stay (rules score rho -0.06; every p < 0.05 hit was within chance, none passed Bonferroni).
  Most of our Shorts already change within 1 s, so the rules stopped separating them; topic and promise do (black-hole
  ray-traces and a ground view of Saturn's rings on top, a sound concept and a lab test at the bottom). A same-topic
  re-cut that moved the first change from 9.8 s to 1.0 s got ~6x the views but only +4 points stay: openings decide
  reach more than stay (n = 1 pair). A loudness link seen in the first 14 vanished at 28: check confounds before
  believing a small sample. Use frame metrics as a defect check, not a retention forecast; next test: per-second
  retention curves against the motion/still timeline.
- TESTED (2026-12-11, two pipeline bugs caught by looking): (1) a caption at the default top 130 px ran into a
  two-line corner info block (y 92-165 px at 1080 wide) for 4.7 s of frame 0: keep caption top in the caption SPEC
  (top 210 under an info block), because regenerating the cards from the voice silently dropped a hand-set value.
  (2) a queue script wrote Blender logs to a RELATIVE path inside a subshell that had cd'd into the scene folder:
  the redirect failed before Blender started, so 4 of 7 skies rendered nothing while the log said only 'FAIL'.
  Use absolute paths for every output and log once a script cds; never edit a bash script while it runs (bash
  reads it as it goes): fix a copy and swap it in when the run ends.
- scripts/frame_critic.py: values/colour rules as PASS/WARN/FAIL with a 3-panel sheet (frame | notan | contrast heat).
  scripts/glitter_measure.py: sun-glitter width on a water plate vs Cox-Munk.


## 3e. One world for every shot (art pass on a two-shot sky Short, 2026-12-10)
TESTED (each fix looked at on a contact sheet before/after, at full size and at phone size):
- Build the sky ONCE as a function (altitude, azimuth from the light) and feed it to every shot: the telephoto comp,
  the wide comp and the 3D render's world. A separate Blender sky per shot never matched the comp at the cut.
  Hand it to Blender as an equirect FLOAT image in the comp's own units (world strength 1, plates in comp units, so no
  per-shot gain). Blender's equirect: u 0.25 = the camera axis (+Y), u grows towards +X, v = 0.5 + elevation/180,
  pixel rows bottom-up (measured with a test image, not assumed).
- Twilight sky palette: 8-9 stops by altitude whose neighbours sit close in hue (gold band -> orange -> rose -> lilac
  -> blue). Jumping straight from orange to blue goes through a grey "muddy mauve". Away from the light, cooler and
  darker (weight exp(-(daz/55 deg)^2)).
- Distant land as silhouettes with aerial perspective: transmission exp(-d/V), V ~40 km for a clean polar sea, haze
  densest at the sea surface, Earth-curvature drop (R_eff = 7/6 R). Three distances (10, 25, 45-70 km) give three
  value steps for free. Near black mountains in a wide shot read as cut-out pyramids, and their reflections in calm
  water turn into black striped boxes: remove them or push them into the haze.
- A thin cloud deck projected on a plane 7 km up (perspective shrinks it to the horizon), streaky, fading out below
  2-6 deg altitude, lit warm near the light and pink far from it, slightly BRIGHTER than the sky behind. Too dim =
  grey dirty smudges.
- A self-luminous subject drawn flat looks like a sticker: limb darkening (I = 1 - 0.6 (1 - mu), mu from the local
  thickness), a 10% cooler edge, a soft aureole of several gaussians instead of one tight white ring. The brightest
  pixels belong to the hero light; a gas gain that pushes it to lemon-yellow white loses the colour.
- Atmospheric seeing on a telephoto: per-row horizontal shift, a new pattern each frame, rms ~0.002 deg. Twice that
  tears notches into the disc edge.
- Lighting a 3D foreground by a drawn sky object: a key sun lamp from the object's centroid (angle = its size, energy
  in comp units, invisible to glossy) plus a glossy-only emissive billboard at the drawn radiance, so the water and
  wet sand reflect exactly the arc you drew.
- Wet sand: a flat film (no bump, roughness ~0.03) with ragged edges reads as wet; a bump on it reads as a road and a
  dark core as a crack. A rivulet curving into the sun glitter is a free leading line.
- Eye adaptation after a white-out starts WITH the white-out, never before it: starting it 0.6 s early darkened the
  scene just before the flash and killed the build-up.
- Text over a white-out: outline strength follows the brightness under the text.
- The 3D probe got 10x faster (6 min -> 11-40 s at 540x960) by dropping the near mountains: cut what the eye does not
  need before buying samples.

## 3f. Architecture under the sky (art pass on a temple-interior eclipse Short, 2026-12-10)
TESTED (four camera probes and before/after composites, looked at on contact sheets; references studied, not reused):
- Looking steeply up a colonnade ALONG its beams makes "balusters": column -> capital (reads as a ball) -> beam (reads
  as a stem) -> the capital behind (a disc). Turn the camera so the beams CROSS the columns (diagonal or across the
  hall); then capitals, beams and window grilles read as a building at once.
- Check the real dimensions in a source before "fixing" proportions from photos: from below, a 5.4 m capital on a
  3.3 m shaft (1.6x) looks 2x wider (perspective). The shape was wrong (bell flare too steep, no rim), not the size.
- A probe that looks much darker than expected: check the encode path first. Our low-res probe path skipped the
  sRGB step and showed linear values (~2x too dark) for a whole round of wrong "relighting" ideas.
- Eye-model exposure with a big foreground: in daylight weight the adaptation to the subject (stone, w 0.65), in
  near-darkness take it from the open sky. A dark foreground otherwise lifts a twilight sky to pale lilac.
  Measured on real wide totality footage: zenith sRGB ~(0,6-10,30-44) navy; the orange horizon band fills only the
  lowest 5-8 % of the sky and turns pink and wider just before the light returns; second contact takes ~4 s.
- A long dark hold (6+ s) needs a change the eye believes: dark adaptation (sensitivity ~ (1 + t/60 s)^0.6) slowly
  pulls the scene out of the dark, plus the returning horizon light before third contact.
- Stone in sun: saturated orange-gold (linear base ~0.50,0.29,0.13 - 0.66,0.42,0.21), not beige; shaded faces stay
  warm and mid-bright from bounce. A mild contrast curve (1.12 around mid grey) reads better than Reinhard alone;
  1.25 crushes the night frames.
STUDIED (Gleb Alexandrov lighting lesson): "a little light and a lot of darkness" - kill the even ambient, add pools
  of near-parallel light (area light, small Spread), angle them so shadows fall towards the camera, make them hot so
  their coloured bounce fills the rest; a noise texture on the light through the Reflection vector breaks it up.
STUDIED (a 10M-view first-person eclipse video): viewers remember sensations in order - light fading ~17 min before,
  a cold wind, razor-sharp shadows at ~90 %, "sunset in every direction", the corona, a planet beside it.

## 3g. A giant object low in the sky over a landscape (look-dev of a rogue-planet pier Short, 2026-12-10)
TESTED (four rounds of 540x960 probes and comps, each looked at on a contact sheet; numbers measured, not guessed):
- Cycles units, measured in Blender 5.3: a Sun lamp of strength 1 lights a white diffuse plane to 1/pi; a world of
  radiance 1 lights it to 1.0. So if the comp's sky is in cd/m2, a key plate (sun strength 1) x illuminance in lux is
  cd/m2, and a dome plate rendered with that same sky as the world (strength 1) needs no scale at all.
- Render one dome plate PER SKY STATE: one dome reused for darker nights made the sea brighter than the sky.
- 135 mm in 9:16 sees only ~15 deg of height; with the horizon at 0.62 the whole sky in frame lies within ~10 deg of
  the horizon. A zenith-to-horizon gradient designed for 0-90 deg never shows: design the sky for the frame's band.
- Long lens beside a pier/jetty/road: offset the camera sideways until the near end leaves the frame far out
  (enters at y = dx / tan(yaw + half FOV)); with 11 m at 135 mm the pier entered at ~106 m and read as a thin
  diagonal to its end, instead of a wall of piles over half the frame.
- Extinction for a clear sea-level night: k = 0.10 / 0.15 / 0.25 mag per airmass (R / V / B). At 2 deg (airmass ~20)
  red/blue ~15x = peach-gold. k_B = 0.38 gave ~100x, a cartoon orange.
- Wet sand vs water: Principled roughness 0.28 on flats reads as water, 0.50 as wet sand. Make pools a separate mirror
  mask (noise + a channel), placed relative to the WATER level of that shot, not to absolute height.
- A bright disc (planet, Moon) needs local adaptation to show its bands, but a separate exposure for the disc draws
  a dark ring at the edge. What worked: an exposure MAP (global level in the sky, the disc level on the disc) softened
  only INWARD and applied to everything in that area, the foreground silhouettes in front of the disc included.
  What failed: using the sky without the foreground as a floor (it erased the pier in front of the disc).
- Shade the anti-aliased edge pixels of a limb-darkened disc half a pixel inside the rim; at the rim itself the
  brightness is 0 and every edge pixel goes dark (a ring).
- Before "fixing" a dark edge, compute it: a phase angle of 8 deg leaves a night sliver R(1 - cos 8) = 2 px on a
  410 px disc, which is real (a Moon one day from full).
- Eye glare (a tight core + a wide faint skirt) only from foreground plates (lamps, glitter on water); stars put
  through the same glare turned into cotton balls.
- A procedural Moon reads at 40-120 px if the maria sit at their real selenographic positions, are UNITED (max, not
  multiplied) with ragged noise edges, and Tycho's rays are soft and short; round separate blobs read as a toy.

STUDIED (12-11: Gurney's seven moonlight tips, day-for-night guides, night-painting tutorials; learning/2026-12-11-moonlight-night-grade.md):
  a moonlit land reads cool grey and LOW chroma (our rod model already does this), shadows unified into one family
  and lifted (crushed black shadows give a fake night away), the whole frame NOT too dark (median ~25-32 L*), the sky
  a mid value above the darker land, darkest darks in the foreground, pale moonlit stone the lightest land, warm
  practicals (windows, fires, lamps) the one accent; bright green foliage betrays a fake night (olive grey-green ok).
## 3h. Airless cratered ground at a grazing Sun (study + numpy exercise for a Mercury Short, 2026-12-10)
STUDIED (a 2-min Geometry Nodes moon-surface tutorial read from captions and frames; a 52k-view competitor Short):
- GN crater: Voronoi distance -> Subtract 0.1 -> Map Range 0-0.2 -> Float Curve (bowl rising to a small rim peak, the
  plain ~0.93) -> Vector Multiply (0,0,s) -> Set Position; noise mixed in (Linear Light, low) for ragged rims; 2 more
  smaller/weaker Voronoi layers; Store Attribute(position) to reuse the same field in the shader (Color Ramp, 2 bumps).
- The competitor's mistakes to avoid: ground glowing BEFORE sunrise (no air = no skylight), camera lens flares and
  rainbow rings on an "eye" view, a tiny Sun, overexposed white ground after sunrise, 8 s of text on black at the start.
- Checked numbers: simple-to-complex crater transition ~8-12 km on Mercury (MESSENGER altimetry ~8 km; another study
  11.7 +- 1.2 km), ~16 km on the Moon (scales inversely with gravity).
TESTED (numpy heightfield, 3 look-and-fix rounds against low-Sun orbital imagery in memory):
- Diameters from a Pareto with alpha 2 (N(>D) ~ D^-2), biggest first, simple profile (bowl ~0.2 D, rim ~0.04 D,
  ejecta ~r^-3), random wear (shallower, softer, raggeder): reads as a real crater plain.
- Round 1 failures: fine fbm (beta 2.2) = "orange peel"; angular rim noise 6-9 % = polygons. Fixes: rolling plains
  from fbm beta ~3.2 (metres) + very weak fine regolith; rim raggedness 1 % for fresh craters, up to 6 % only when worn.
- Shadows: horizon scan along the Sun azimuth (cumulative max minus px*tan(alt)); fill = ~3 % of the mean lit radiance
  times the lit fraction (bounce from sunlit ground), not black and not a constant.
- At Sun 1 deg ~80 % of a cratered plain is in shadow, at 3 deg ~50 %, at 8 deg ~20 %: at sunrise only rims and crests
  light up first; that IS the shot.

- TESTED in Blender (ground POV 1.7 m, 20 deg lens into a 0.6-6 deg Sun, 7 probes of 25 s each at 540x960):
  - A view-adapted grid (log-spaced along the view, ~1400 x 520, wedge a few degrees wider than the lens) over a
    far (6 km, ~3 m/px) + near (400 m, ~0.2 m/px) heightfield, both bicubic-upsampled, with the planet's curvature.
  - Pick the camera spot by search (near-field horizon < 0.15 deg, far rim 0.3-0.8 deg, a notch ahead): our first
    spot was inside a crater whose walls hid a 5 deg Sun.
  - Too rough = black: a saturated crater map (6000 in 400 m) plus metre-scale rolling relief left almost everything
    in shadow looking into the Sun, and overlapping bowls made straight polygonal septa. A real landing plain
    (Apollo 14 toward the Sun) is FLAT between craters and reads silver-grey with long black shadows: an old
    population blurred ~1 m (gardening) + a few fresh craters + 0.5 m rolling + 4 cm fine relief fixed it.
  - Lambert vs a sheen layer (spec 0.6, rough 0.6) barely differ at this phase; boulders must be angular blocks,
    few (~150), capped at ~0.05 x distance, clustered at fresh craters (500 smooth icospheres = a pillow field).
  - Angular rocks = bmesh convex hull of 20-34 jittered ellipsoid points (flattening >= 0.45, flat shading) + a
    2 cm bevel WITH clamp_overlap=True: without it, short hull edges shoot thin black needles across the frame.

## 3i. Sunrise without air: corona + zodiacal light, eye glare, the horizon as an occulter (2026-12-10)
STUDIED (LADEE star-tracker sunrise 2014; Apollo 17 sunrise sketches; F-corona review arXiv 2202.11533):
- Before an airless sunrise the first light is the coronal + zodiacal light (CZL), lenticular, along the ecliptic;
  LADEE saw NO rays or horizon glow (the Apollo-sketch features), so draw CZL only.
- F-corona / zodiacal light: brightness ~ elongation^-2.33 along the ecliptic, ^-2.55 across (5-50 deg); round inside
  ~1.9 solar radii; ~ r^-2.3 with the observer's distance from the Sun (Helios). Consequence: in SOLAR RADII the CZL
  pattern looks almost the same from any planet (brighter by r^-2.3, but the Sun is wider by 1/r): it scales with the
  Sun's apparent size. On a world with ~0 axial tilt, at the equator, the cone stands vertical over the sunrise point.
TESTED (numpy prototype in radiance units of the solar disc, B_sun ~ 1.6e9 cd/m2):
- Corona: Baumbach 1e-6 (0.0532 rho^-2.5 + 1.425 rho^-7 + 2.565 rho^-17) gives ~1.3e-6 at 1.1 R and ~2e-8 at 2 R.
- The CZL is NOT faint near the Sun: ~0.4 cd/m2 with the Sun 8 deg down at Mercury, ~4 cd/m2 at 3 deg (twilight
  levels, ~1000x our night sky). A pre-dawn on an airless world is a colourless glowing cone over a black ground.
- Eye glare (Stiles-Holladay L_veil = 10 E / theta_deg^2) from even a sliver of photosphere outshines the whole
  corona by 1e3-1e5: the cone goes OUT the moment the limb shows and comes back if the Sun sinks again.
- Render the sky with ABSOLUTE eye adaptation (exposure ~ La^-0.735 as in our night comps). Normalising each still to
  its brightest pixel made every pre-dawn sky the same flat grey (round-1 failure). A 16 deg lens shows only a
  gradient; use 40-60 deg for the cone, a long lens for the corona on the rim.
- When the Sun hangs just below a horizon (Mercury's stalled sunrise: limb <= 0.21 deg down for 4.2 days at the right
  longitude) the INNER corona (650-6300 cd/m2) sits on the rim = a days-long total eclipse with a crater rim as the
  Moon; rim notches of ~10 m at 3 km decide where it shines through; chromosphere pink and Baily's beads before the
  real sunrise. Run the numbers BEFORE the storyboard: here they turned "4 days of dark" into the best shot.
- Rounds 2-4 of the prototype: adapt to 0.6 x the brightest-5 % log-mean + 0.4 x the whole field (the viewer looks
  at the glow); the La^-0.735 night slope only below ~10 cd/m2, ~0.95 above (else any frame with the Sun is white).
  Near the Sun the CZL is a broad dome, not a narrow cone. Compute glare from the VISIBLE photosphere (centroid +
  equivalent radius), never from a hidden centre. Full-strength eye glare whites out a 5 deg frame and erases the rim
  silhouette: scale it to 1-3 % (a squint) for the picture. A global tone curve turns the inner corona into a white
  blob: give it its own log/local exposure (as we do for planet discs) and a ~2 deg lens for prominences and beads.

- TESTED (Mercury comp, 5 beats judged by eye, 12-10): plate x E_disc (the lamp of strength 1 gives a cos i / pi)
  + sky radiances x B_sun, then the eye:
  - Leave black ground OUT of the adaptation mean (a 1e-4 floor dragged La 4x down and greyed the dawn sky).
  - Risen Sun: picture veil <= 0.05 % of Stiles-Holladay; 0.6-2 % turned the airless sky and the shadows into fog.
  - Local adaptation (geometric-mean blur ~0.5 deg) only DARKENS: La_loc = sqrt(La_loc^2 + La^2); a plain local mix
    lifted the dark sky to grey, a hard max left a ring.
  - A smooth corona reads as "the Sun is about to rise"; ~26 random angular cosines (k 18-140) as fine radial rays
    made it read as a corona.
- TESTED (Mercury animation, 1080x1920, 12-10 afternoon):
  - Glare SHAPE matters as much as level: even 0.05 % of Stiles-Holladay with the physical theta^-2 falloff greyed the
    whole airless sky above a half-risen Sun (25 cd/m2 at the frame top vs 0.2 from the corona); theta^-3 at 0.025 %
    keeps a halo round the Sun and a black sky above it.
  - A bead's glare spilling 1 deg onto the dark hills below the rim reads as a lamp ON the slope, not a Sun behind
    it: for bead frames weight the picture veil on the ground to ~10 % (back to 100 % as the disc clears).
  - A multi-day timelapse must move the stars: they rise at the sidereal spin rate (Mercury 6.14 deg/day = 150 deg in
    our 24-day Short); pixel-fixed stars are wrong. Draw each as a streak one frame's motion long, flux conserved.
  - Speed: a fixed camera with the Sun moving only along one line makes the corona a lookup - compute it once on a
    grid of offsets from the Sun and sample it per frame (8.5 s -> ~0.4 s); disc and chromosphere only in a box round
    the Sun; the local-adaptation blur at 1/4 size (3 s -> 0.2 s). Check every refactor pixel-identical first.
  - Cross-fade Sun plates by altitude only between close neighbours (every 0.05 deg near the rim, ~7 % steps in
    the climb): with sparse plates the ground lit at the half-Sun level leaked into the bead frames.
  - Story words vs light: as the Sun climbs, shadows SHORTEN and retreat from the viewer; what races toward you is
    the light front off the rim ("sunlight sweeps toward you", not "shadows race toward you").

- TESTED (Tunguska look-dev, 8 probes, 2026-12-10):
  - Check the SKYLINE ELEVATION before building a ground-POV event scene. An 18 m forest edge 90 m away stands
    10 deg high and hid a 6.8 deg airburst. Keep skyline depression/elevation < event elevation - 3 deg: push the
    trees across a river or valley, or raise the eye.
  - To see water below a bank, the eye height h must satisfy (h + drop) / d_far < h / d_edge. A seated eye 1.55 m up
    could not see a river 9 m below a bank 25 m away; a high porch (eye 2.2 m) shows a strip 2.3-5.0 deg down.
  - Sun lamp strength must match the physical sky: Sky Texture (multiple scattering) at strength 1 lit the ground
    like ~13 W/m2. A sun lamp of 1 was invisible and the scene went flat grey and shadowless. Sun 100 gave
    direct:diffuse ~3.5:1 at 27 deg elevation. Measure ground pixels in the linear plate (L = albedo x E / pi).
  - Grass: 45 thin bent blades per instanced clump (5,000 clumps) read as a meadow at 540 px; squashed icosphere
    tussocks read as white pyramids.
  - A sitting witness reads best on the LEFT third (Shorts buttons are on the right), head on the skyline, the event
    1/5 of the frame away from the head.
  - Flash comp: put the scattered glow only where the light pass has alpha 0 (the sky). A veil over everything
    erased the witness, who should go to silhouette.

## 3j. A giant world eclipsing the Sun over a lava plain (look-dev of an Io Short, 11 probes, 2026-12-10)
- TESTED: a giant body near the Sun, seen from a moon at a finite distance, is a hair-thin crescent; its night side
  is NOT visible against the glare. It becomes the subject only once the Sun is gone and the eye dark-adapts: then it
  is a black hole in the stars. That needs stars down to mag ~7.5 (~0.7 per square degree) and a faint Milky Way
  (~21 mag/arcsec2 = 4e-4 cd/m2); with stars to mag 6.8 alone the 20 deg hole did not read.
- TESTED: adapt the ground and the sky separately once the Sun is hidden (the eye looks up and adapts to the sky).
  Ground target = max(geomean, 3 % of the p99.5 crack luminance, 0.8 x mean): the geomean of a dark plain blew the
  lava into a white band at the horizon, and the geomean of half dark flow / half sulphur turned the sulphur to snow.
  Sky target = the sky's geomean with a floor of 0.02 cd/m2 and 1.5 % of its p99.9 (a lit haze ring or plume holds
  it up), dark adaptation tau ~6 min of story time: the stars come out gradually, as they would. Blend the two
  exposures per pixel with the plate alpha.
- TESTED: from an eye 1.7 m up, everything past ~40 m squeezes into the 2 deg under the horizon. A ground feature
  that should read (a lava flow) must start 4-8 m away; at 35 m+ it was invisible.
- TESTED: a boundary that runs through the viewer projects as a VERTICAL line on screen and splits the frame in two.
  Use a band that meanders toward the subject (a lava river leading under the eclipse point: a leading line).
  Domain-warp the band coordinate (|y - yc(x)| / w + fbm); adding fbm to a 0/1 field and thresholding left perfectly
  straight edges, because the noise never crossed the threshold gap.
- TESTED: grazing specular on dark rough basalt read as water against the light; Specular 0 on the flows. Even a
  6 cm step between flow and plain drew a dark rim line at a 3.5 deg Sun: no step at all.
- TESTED: hide the Sun behind the moon's own horizon (light x clip((alt + r_sun) / 2 r_sun)); without it the ground
  was sunlit before sunrise. A volcanic plume 450 km away: the horizon drop d^2 / 2R = 56 km hides its stem, only the
  dome shows ~5 deg up, and its top is sunlit before YOUR sunrise (it stands ~13 deg closer to the subsolar point): a
  glowing dome in the pre-dawn dark. Keep its radial rays faint (+-18 %): +-40 % read as a barcode / jellyfish.
- TESTED (speed): HD plates 1080x1920 at 64 spp, a 1500x700 terrain grid + 180 rocks: ~3 min per sun plate on the
  Pentium (-t 3); the emission-only lava pass ~2x that.
- STUDIED (phrase check, public YouTube search read in the in-app browser when the paid search API is out of
  credits): "Jupiter swallows / swallowed" is the cartoon planet-balls genre (1 M-view "what if Jupiter swallowed
  Earth"); a precise verb ("eclipses") keeps the title out of that audience and is what people search.
- TESTED (comp speed, Tunguska): compute expensive elements (trails, glows, dust) only inside a bounding box of where
  they can be; 4 stills dropped from minutes to 15 s. A seam from np.roll streaming disappears with map_coordinates
  zoom-streaming of one big noise texture.

## 3k. Under Saturn's rings, above the clouds (physics + look-dev of a winter-day Short, 2026-12-10)
STUDIED (Cassini/JPL releases PIA02241, PIA07551, PIA08948, PIA08253, PIA17176):
- The rings' UNLIT face looks like a photographic negative: the dense B ring dark, the thin C ring and Cassini
  Division glowing, A in between. Model per radius: I/F = (w P / 4) mu0/(mu0 - mu) (e^-tau/mu0 - e^-tau/mu)
  + Saturnshine ~0.003 x albedo x (1 - e^-tau/mu); a 5 km tau profile with the real gaps (Maxwell, Colombo,
  Huygens, Encke, Keeler) gives the fine banding for free.
TESTED (numpy renders + calculation):
- In daylight the rings are faint, like the Moon by day; they become the subject only in ring shadow: dark sky,
  stars, a glowing arch. Build the drama around the shadow, not around noon.
- Find the day before the look: scan latitude x solar declination for the sequence of rings in front of the Sun.
  At 40 S, declination 24: the Sun rises behind the B ring (65 min of dark day), rides the Cassini Division for
  108 min around noon (T 0.5-1.0), and goes back behind B 65 min before sunset.
- Average sunlight over the Sun's DISC, not its centre: at the B edge a point sample jumped 0.006 -> 0.78 in 15 s,
  but the 0.056 deg disc covers ~190 km of ring (80,000 km away, stretched by 1/sin 24 deg) and the line to the Sun
  crosses the edge at ~154 km/min, so the true switch takes ~65 s. The same averaging (plus smoothing only the
  invented sub-150 km noise of the tau model) stopped a 17 %-per-frame strobe in a 4.7 min/s timelapse.
- Through the B core (tau 4.5, slant x2.5) the Sun is ~1.6e-5 of itself: magnitude ~ -10, a brilliant star in the
  dark ring band. Through the thinner parts of B it is a dim sun (T 0.005-0.008). "Almost no light" is true;
  "no light" is not.
- The ring-shadow edge on the clouds is a near east-west line that moves ~2 km/s across it (the planet turns
  under a pattern fixed to the Sun at 7.4 km/s). Looking north at the Sun, the light arrives from BEHIND you and
  runs across the deck to the horizon in ~11 min; the high air is lit before the deck, like twilight overhead.
  Ray-march the ring transmission at every scatter point and every surface hit and these effects appear by
  themselves.
- 1-bar air: Rayleigh tau ~0.22 at 550 nm (H2 column 2.5e30 /m2 x ~1e-31 m2) + haze; near the deck extinction
  e-folds in ~100 km, so beyond ~100 km everything goes milky. That is physics: keep a strong foreground.
- A Lambert direct term already has n.l in it; multiplying it again by sin(sun altitude) made our noon dim and flat.
- Cloud tops as a heightfield: round sqrt-domes read as rocks. Warped Worley domes (height x0.6, edge exponent
  0.7) inside a cluster mask, puffs everywhere, rare tall towers read as cloud. Backlit tops need a silver-lining
  term (Henyey-Greenstein g 0.75 x grazing^4); without it every cloud facing away from the Sun is a dark rock.
- Dome light measured, not guessed: integrate the sky and the glowing rings over the hemisphere (irradiance on a
  horizontal plate) and scale the sky part by the local ring transmission. The ring glow alone lights the deck at
  ~5e-4 of full sunlight.
- Exposure for a day that swings x130: per-frame eye adaptation La = max(geomean, 0.07 p99.5, 0.6 x clipped mean),
  filtered causally in log luminance (brightening tau 0.45 s, darkening 1.6 s, reset at cuts), so a burst flashes
  white and settles and a switch-off sinks into black before the arch emerges.

## 3l. Pipeline lessons (2026-12-10, a full disk and a black-hole Short)
- TESTED: three heavy numpy jobs at once on 8 GB RAM grew the pagefile until C: was full; two renders died ("No
  space left", MemoryError). Run at most two heavy jobs; check free RAM and disk before the second.
- TESTED: comp frames as JPEG q97 4:4:4 are ~0.65 MB vs ~1.7 MB PNG at 1080x1920 and look the same after the
  finish's grain; write to a .tmp and rename, so a crash never leaves a half frame.
- TESTED (black hole, Schwarzschild ray tracer): the crowded myth is "your friend freezes at the horizon forever".
  The true view: the direct image slips just inside the shadow edge (~9 deg of a 14.3 deg shadow), reddens and
  fades by e every ~20 s of flux; a second image (light round the far side) appears ~3 min older on their watch,
  bluer at first, outshines the first for minutes, then fades too. "You'll see them twice" is new AND correct.
- TESTED: an on-screen clock lives at 90-140 px from the top (1080 wide); captions start at >= 190 px; keep the
  subject between 0.2 and 0.65 of the height. Fade labels with the light they label (alpha from log flux).
- TESTED (Tanis seiche, 2026-12-12): resize DATA plates (distance, class masks, ids) with NEAREST, never Lanczos or
  bilinear. Interpolation blended a 3 m stem's distance with the 200 m bar behind it, the stem's world height fell
  under the rising water and every thin plant got a bright dotted "flooded" outline (Lanczos ringing also speckled
  the river). Only colour plates are filtered. Check a still of the END state (all effects on) at 1080 px, zoomed on
  thin foreground objects, before rendering frames.

## 3m. A point Sun, a giant fixed moon and a thin blue haze (Pluto look-dev, 12 probes, 2026-12-11)
TESTED on our own comp (sky in numpy, ground from Blender plates, eye adaptation):
- A Sun that must read as "a blinding star", not a disc: put its whole flux in a ~1 px splat, then CLAMP before the bloom
  (L x expo <= 40). Unclamped, a 1e7 cd/m2 pixel through an 18 px bloom made a flat white 14 px disc = a full Moon.
  The glare is the eye's: a veil ~0.10 E / theta^2 (theta in deg, E in lux) plus a ciliary corona of thin radial
  streaks (0.05 E C(phi) / (theta^2 + 0.15), fading out by ~7 deg). The streaks show over dark ground, not over sky.
- Squeeze a bright disc for the eye with ONE factor over the whole disc. A per-pixel blend (compress only the bright
  pixels) is not monotonic: it painted a bright rim along Charon's terminator.
- Adapt to the geometric mean of the WHOLE view: a black day sky lets the ground look normal; a bright twilight sky
  holds the eye down and the land falls to silhouette, as it should.
- Rods: desaturate only below ~0.0003-0.012 cd/m2. With the old 0.001-0.1 a 0.01-0.03 cd/m2 twilight haze went flat grey;
  now it stays deep blue (mesopic vision keeps some colour down to ~0.005).
- Do not modulate a haze in altitude to fake "layers": with log-spaced ray samples it painted horizontal bands, and
  thin layers are invisible from the ground anyway (seen edge-on only from space).
- Place the sunset first: the Sun set behind a 1.3 km ridge at ~10 deg altitude until we moved the ridge 23 deg aside.
  Compute the setting azimuth, keep the horizon clear there; a 2 km horizon (small world) is the drama.
- Forward-scattering haze (two-lobe HG, g 0.85 / 0.45) gives a large blue aureole round a high Sun and a blue dome
  over the setting point: the whole "blue sunset" needs no tricks.
- Physics that became the story: where the Sun only dips ~20 deg at midnight, high haze (> R(1/cos 20 - 1) = 76 km on
  Pluto) stays sunlit all night: a blue twilight with only stars brighter than ~mag 3-3.5, not a black starry sky.
- Phrase check caught a 9-day-old Short with nearly our title and our "the Sun is just a dazzling star, dusk" line.
  Search the title AND each narration line's key image; retitle by the angle only we have (here a whole day and night).

## 3n. A naked-eye asteroid crossing a night sky (Apophis 2029 look-dev, 9 test frames, 2026-12-11)
STUDIED (2012 DA14, 27,700 km, 2013: Brisbane video at 50x, KPNO tracked frames; a Teide-from-La-Palma photo):
- A close asteroid is just a moving dot among still stars in a time-lapse, and a straight even line in a star-tracked
  long exposure. No glow, no tail: those would be a lie.
- A volcano 133 km away over a sea of clouds is a small, pale-blue, low-contrast cone sitting on the cloud tops.
TESTED on our own comp (numpy sky, sky-only test plates, 360-1080 px):
- The physical moonless sky (airglow + zodiacal light + stars) tone-maps to neutral grey (~RGB 36,37,40) and looks dead.
  Use a camera white balance of ~4000 K at night: (0.84, 0.97, 1.28), luminance-normalised, blended in as adaptation
  falls from 0.05 to 0.001 cd/m2, with dusk left neutral. The result is navy at the same brightness.
- After Y/(1+Y) every star above ~mag 4 clips to the same 2 px dot (Regulus 1.35 = a mag-3 star). Add a lens halo to
  the point layer BEFORE the tone map (0.05 x Gauss 2.5 px + 0.03 x Gauss 8 px at 1920 px height). The halo is ~4x the
  sky at mag 1.3, ~1x at mag 2.8 and gone by mag 4, so size follows magnitude.
- Sample a moving point's trail at least once per pixel of motion: 12 samples over 4 min gave a dotted line at 1080 px,
  48 a smooth fading tail.
- Align a stacked path on the sky you show, at a moment chosen so both ends of the path stay in frame. Aligning on the
  last moment threw the newest end out of the frame.
- Two labels meet when the hero passes a named star (Regulus at 0.9 deg = 24 px apart). Keep the hero's label fixed and
  move the star's label up-left, with a leader line, whenever it is within 90 px of the hero.

## 3o. A night lit by a new point source (nearest-star black-hole look-dev, 2 comp rounds, 2026-12-11)
- TESTED: a sky lit by a source in frame is NOT blue near it. Single scattering with clean-air aerosol (tau 0.05,
  g 0.72) gives B/R 1.1-1.35 within 45 deg of the source and ~2.2 at 75-105 deg; a frame that looks toward the source
  came out grey. Colour the LIGHT by the source's spectrum, not only the sky model: a ~25,000 K flare (TDE_RGB
  0.82/0.95/1.35, B/R 1.65) multiplies sky, sky-on-ground and direct light, and only then the night turned blue.
- TESTED: for "night turns bright" stories keep a night exposure: expo ~ La^-0.80 (not the eye's ~0.69). From 2e-4 to
  1,700 cd/m2 the sky goes from near-black to a mid slate blue (display ~0.3), never to grey day; day shots keep 0.69.
- TESTED: a sky that is linear in the source's illuminance (bh_sky.point_sky) is computed once per view at 1 lux and
  scaled per frame; the static star layer too. Only the point, its glare and the lake mirror change per frame.
- TESTED (bug, 215 px in one view): Lanczos-resized mask plates ring below 0 at edges; a distance channel divided by a
  near-zero mask sum then gives exp(+huge) = inf and NaN pixels (black specks on cloud edges in JPEG). Clip every
  resized mask to [0, 1] and distances to >= 0, or resize masks bilinear; check np.isfinite on the first HD frame.
- TESTED: a still lake = the composited image mirrored about the horizon, sampled at the projected mirror direction
  (exact for distant land and sky), times Schlick Fresnel (0.02 + 0.98 (1 - sin|alt|)^5), plus 2 px of anisotropic
  ripple noise (finer toward the far shore). The specular point itself is often off frame: at 36 deg up with a frame
  bottom at -27 deg its reflection is not in shot - do not fake it.
- TESTED (trap): a "full Moons" counter is the promise device for a brightening: Day 1 brighter than Venus -> 10,000
  full Moons exactly when the voice says "ten thousand times" -> 48,000 at the peak. The counter must agree with the
  narration at the moment the number is spoken.
- TESTED (probe v1, a lake under far mountains): a ridged-noise range (5 octaves, amplitude near the hero spires'
  height) rendered as a picket fence of equal teeth, doubled by the lake mirror. Check the horizon silhouette BEFORE
  Blender: for each azimuth take the max elevation angle over the far distances of relief() minus the curvature drop
  (scripts in the video folder: skyline.py, numpy only, seconds per variant). Fix that worked on the silhouette: fewer
  ridged octaves at a lower frequency, a broad azimuth envelope (0.65-1.0) for massifs and saddles, and only 2-3 hero
  spires, grouped, not evenly spaced. (Render check pending.)

## 3p. A historical sky, a crescent beside a dazzling star, a telescope zoom (1054 supernova look-dev, 2026-12-11)
- TESTED: astropy has no UT1 before 1962 and its builtin ephemeris (erfa epv00 + moon98) is good from ~1000 AD. For a
  medieval dawn compute the Sun and Moon at TT = UT1 + dT yourself (dT ~1,290 s in 1054, Espenak-Meeus, +-100 s) and
  rotate to the horizon with your own GMST + IAU 1976 precession; make the Moon topocentric (subtract the observer
  vector: the parallax is ~1 deg near the horizon). Our pair came out 3.3-4.3 deg apart vs the published ~3 deg.
- TESTED: "today" is not the same calendar date with the old sky: precession moved the Crab 13.5 deg along the
  ecliptic in 970 years and the Julian date is 6 days off the Gregorian, so on 11 July today the star is lost in the
  twilight. Show "today" as a dark winter night with the Sun opposite the target (zodiacal light ~ gegenschein).
- TESTED: a thin crescent (8 % lit, mag -7) through a global tone map or log compression shows as a FULL white disc:
  its earthshine (1/2,000 of the bright limb) still clips. An eye adapts to the Moon: map the Moon's own range with a
  gamma ~0.48 to a peak ~3.2 (2,000:1 -> ~40:1), then a small glow. Crescent and ashen disc both read at 15-30 px.
- TESTED: a dazzling point (mag -6 at night = 10^5 x the sky per pixel) = a hard core whose peak grows with sqrt(flux)
  (capped) + three Gaussian glows (2, 6.5, 22 px at 1920) with an amplitude ~ log(flux); a 30-px glow at full weight
  read as a fuzzy Sun, not a star. In daylight the same star needs a 1.3 px core and a ring to be found on a phone.
- TESTED: a faint star field kept inside a radius (for a zoom) is a visible grey DISC when thousands of sub-threshold
  stars are summed at a wide FOV. Gate it by FOV (fade in below 2.5 deg). Draw magnitudes from real counts: N(<V)
  rises 0.3 dex per magnitude in the galactic plane (5 % brighter than V 11.7 in V 7-16); our first power law gave
  82 % bright stars and a "polka dot" field.
- TESTED (bug): refraction must be the same for every layer. Stars were lifted by refraction and the nebula texture
  was not: at alt 13 deg (3.3') and a 0.3 deg FOV that is ~500 px; the nebula sat at the frame bottom. Sample extended
  textures along the true (unrefracted) ray.
- TESTED: a telescope zoom = log FOV (32 -> 0.3 deg over 3 s), the target slides from its frame-0 spot to y ~0.42,
  exposure boost x40-60, and the sky glow subtracted per channel with black = 1 - 1.2/boost (the background stays at
  night level; a grey "black" or a neutral subtraction from a blue sky turned the field olive).
- TESTED: a procedural supernova remnant that reads as the Crab: blue-white synchrotron as a Gaussian (sigma 0.62 of
  the ellipse) fading before the edge, a filament cage of warped-noise ridges, radial only away from the centre (radial
  sampling everywhere draws rays from the core), integer angle repeats with grid-wrap (else a seam at +-180 deg), a
  ragged edge where fingers poke out, [O III] green only in the outer half. 3 rounds: emoji-blob -> flames -> remnant.
- STUDIED -> used: rock art in a twilight frame faces away from the dawn glow and drops to silhouette; lift the near
  rock (distance < 12-60 m from the mask pass) x2.5 like an eye looking at it, keep the sky exposure.
- TESTED (probe stills 12-11): with the zoom's x40-60 boost the field stars swelled into golden balls that fought the
  nebula. Star reduction, as astrophotographers do: the star layer gets only boost^-0.5 of the stretch (and less
  seeing blur), the nebula keeps all of it.
- TESTED (stills): a 5-s daylight shot of an empty blue sky with one faint point is dead air. A dark foreground
  silhouette in a lower corner gives the place at a glance (a Song-hall eave: tile ends along a sweeping edge, a
  sky-lit fascia, the corner projecting free over the sky, a wind bell on a chain) and the star stays the only object
  in the sky. A straight cut from the corner down read as a blade; bow the hip line.
- TESTED (probe v1): a block modelled as a smooth superellipse column with a faint ripple read as a loaf of bread.
  Sandstone needs a boxier plan (exponent ~4.5), bedding layers 0.45-1.1 m set back/out by a few % with eroded notches
  at their base, and fractured corners; a bare floor read as a beach - scatter dark sage tufts. (Render check pending.)

## 3q. A sky lit by giant rings: horns, Earth's shadow with a refracted rim, fireworks (rings New Year look-dev, 2026-12-11)
- TESTED (geometry): compute the view before writing the script. From 34 S at solar midnight in late December, Earth's
  rings are not an arch with a black bite: the lit parts are two HORNS rising from the E and W horizons, and Earth's
  shadow takes the whole middle (az -45..+45). The shadow edge on the sky runs nearly PARALLEL to the ring bands (from
  az 50 / alt 4 on the B ring to az 23 / alt 31 on the A ring), so the coloured rim is a thin line along each horn's
  inner side. Our first script and description were wrong on all three counts.
- TESTED (photometry): lit-face I/F = w P(alpha)/4 * mu0/(mu0+mu) * (1 - exp(-tau(1/mu0 + 1/mu))). At grazing view the
  B ring saturates (uniformly bright; structure only in low-tau rings and gaps). Backscattering phase law
  P = 6.5 exp(-(alpha - 20)/50) gives 3,000-12,000 cd/m2 for the horns and ~300 lux on the ground: sunset, not "a
  cloudy afternoon". Check every brightness claim in the script against the numbers.
- TESTED: Earth's shadow on a distant screen = Sun's disc (penumbra) + refraction beta(h) = 0.0204 exp(-h/7.5 km) +
  limb Rayleigh, aerosol, ozone (Chappuis) and clouds below ~12 km + defocusing. The edge reads lilac (ozone), then
  copper, then deep red ~100 km inside (0.7 deg on the sky). Aim the telephoto at the rim/B-ring crossing.
- TESTED: add our own air in front of a giant sky object: Kasten-Young air mass + ozone air mass turn the horn feet
  gold -> orange (the biggest beauty win), and the sky glow the object causes (89 cd/m2 low, 10 at the zenith) makes a
  shadowed part VANISH into twilight rather than go black. Opaque parts still hide the stars (cov = 1 - exp(-tau/mu)).
- TESTED: sub-pixel ringlets alias into dotted lines; 4 radial sub-samples per pixel only made dashes. Filter the
  source instead: a mip chain of the tau profile (Gaussian sigma 0.5 x the pixel's radial footprint, from the gradient
  of the hit radius on an 8x coarse pass) gave a clean thread.
- TESTED: one log shoulder for sky + rings put every ring at sRGB 0.92-0.95 (a flat cream slab). Split the curve:
  below 120 cd/m2 the blue-hour sky curve 0.27 (Y/95)^1.1; above it yk + (0.97 - yk)(0.35 q + 0.65 q^1.8),
  q = log(Y/120)/log(25,000/120); plus clarity (log Y minus its 5 px blur, x0.9) only above ~300-1,500 cd/m2.
- TESTED: point sources in a bright twilight sky vanish when their flux is spread by a 0.7 px Gaussian (Jupiter at
  -2.6 came out at the sky's level): use the eye's point-source contrast (gain ~10, a faint 3 px glow).
- STUDIED -> used: fireworks at 1 km: shells burst at 250-350 m and open 150-220 m wide (v0 ~100 m/s, drag tau ~1 s),
  0.24 s streaks (eye + shutter), willows 0.8 s, ~25,000 cd per star so they read as colour; the reflection mirrored in
  the water with a vertical ripple smear; the sound arrives ~3 s after the light (343 m/s) with an echo off the far
  shore. A clock counter (23:59:44 -> 00:00:00) is the promise device; the glimpse shows 00:00:02 "2027".

## 3r. One long video from Short comps; small debris; clouds at x20,000; light under an M dwarf (2026-12-11)
- TESTED (code): Blender's lens shift is in units of the LONGER frame side (height for 9:16, WIDTH for 16:9). A comp
  that projects with shift * sensor_h is right for portrait only. Keep SHIFT in frame heights in the scene, set
  cam.shift_y = SHIFT * 9/16 for 16:9, write the height-unit value and the focal into the plate json, and let the comp
  read its lens from the json. With a horizontal sensor fit, px per radian = focal / 36 x the LONG side.
- TESTED: a chapter driver that imports each Short's comp and plays a window [t0, t1] of its timeline, stretched over
  the narration (skip the frame-0 glimpse and the end card), reuses old comps without rewriting them. Encode straight
  into 5-s H.264 chunks (crf 15, BT.709 tags): thousands of PNG frames fill a small drive.
- TESTED (failed look): numpy debris (7,500 grains, leaves, clods) pulled by a 1/r^2 hole, seen from 24 m: the gravel
  is sub-pixel and sprite dust merges into a flat brown wall. Angular size decides, not particle count: small-scale
  destruction needs volumetric dust and a telephoto from >= 100 m.
- STUDIED (time-lapse practice): real cloud time-lapses use 0.5-3 s intervals (x12-x72 at 24 fps) and a shutter of
  about half the interval (180 deg); sharp frames of fast clouds look choppy. At x20,000 (an Earth day in ~5 s) a cloud
  moves km per frame: use a 180-deg shutter (sub-samples over half the interval), octaves drifting slightly differently
  so the deck morphs, and ramp the speed up from a legible x600.
  CORRECTED (TESTED, Proxima probe clip 12-11): at x30,000 a 6 m/s deck moved 7 km a frame, more than a 4 km cloud
  system: with the shutter it smeared into an even haze ("nothing moves"), without it, it strobes. Rule: a texture may
  move at most ~1/4 of its feature size per frame. Give the clouds their own clock capped at ~x500 (tabulated integral of
  min(rate, cap), so any frame renders alone); the on-screen counter carries the real x30,000. Measured: sky change per
  frame median 2.1 -> 0.24 levels, and the deck now visibly races across the frame.
- STUDIED (computed): under a ~3,000 K star the sky looking INTO the star is mostly aerosol forward scatter in the
  star's own colour; with 60 % chromatic adaptation it reads brown, not pale grey-blue (0.6 -> 0.8 moved blue by
  7 levels). Brown is dark orange: lift the exposure so it reads cream; judge adaptation on the real plate.
- TESTED (synthetic): a stellar flare = a hot blackbody added to the quiet star, plus an eye adaptation state
  integrated over the whole video (fast up, slow down, reset at a flash-forward cut), gives the flash and the slow
  recovery with no fake effect. Draw a resolved sun with its own highlight curve, or its glare flattens it to a blob.
- TESTED (Proxima look-dev 12-11, before/after stills): (1) a highlight curve applied per channel clips R, G and B to 1
  and a 3,000 K disc goes white while the narration says "warm orange": compress LUMINANCE and keep the hue
  (out = x/Y * (1 - e^-Y)), spill only ~35 % of any clipped channel. (2) Point stars added BEFORE the global Reinhard
  curve lose their contrast: a point 4x brighter than the sky came out 0.89 vs 0.69; add points AFTER the curve with
  their own 1 - e^-x curve, a sharp core + a ~4 px irradiation glow (Venus-bright points look bigger than they are).
  (3) A flare glimpse at frame 0 at full exposure washed the whole frame to cream and the eye landed on the horizon;
  on the telephoto with a squinting eye (exposure x0.2, starting partly adapted) the sky reads blue-white, the white-hot
  patch erupts on the giant disc and the disc is the first fixation. (4) Changing any clock (here the cloud clock)
  moves every derived frame, frame 0 included: re-check the approved glimpse after it (a cloud band slid over the star).

## 3r+. The first 30 seconds of a long video (2026-12-12, Long #1 open rebuilt)
- STUDIED (YouTube Help + vendor data): Studio's "Intro" = share still watching at 0:30; a high value means the open
  matched the title/thumbnail promise. Early drop grows with length (Wistia via Async: -4.9 % in the first 2 % of 1-2 min
  videos, -17.3 % for 5-10 min). Benchmarks (60-70 % at 0:30) are vendor numbers: compare with our own longs.
- TESTED (eyes on our v1 open): a chapter driver that stretches a Short's window over a long narration can leave the
  open as ONE slow shot: 27 s of a round Sun, first visible change 8.4 s, the promised tear only at ~24 s (after the
  Intro window). Check every open with eyes before assembly: first change <= 2 s, no still stretch > 4 s in 0:00-0:30.
- STUDIED (applied, untested on analytics): open = the promise at frame 0 (the torn Sun), then a preview with ONE
  shot per coming chapter, cut on the words that name it ("your own backyard" -> Geminids). Cut it from the finished
  chapters at assembly (build_open.py + open_montage.json): no extra render, frame-exact trims.
- TESTED (sound_sync on the no-voice bed): give each previewed world its own air and its note in the phone band (Mars'
  thin-air bed is below 300 Hz: use a wind band; vacuum gets a shimmer, not air): +3..+12 dB at each onset. A tele <->
  wide cut inside one scene keeps the scene's sound (a new angle is not a new event). sound_sync under-rates events
  < ~2 s apart (it compares with the +-2 s median): use per-cut phone levels for montages.

## 3r++. Words and pictures in a narrated long video (say-see)
STUDIED (Mayer temporal contiguity: 8/8 tests, median d = 1.31; Mital et al. 2011: gaze clusters on motion) +
TESTED on Long #1 (learning/2026-12-12-say-see.md):
- A Short's comp stretched linearly under new narration drifts off its words: measured +14.7 s (red giant showed 10x
  while the voice said "a hundred and fifty times"), +9.7 s (Geminid stack), +7.5 s (Mars dusk).
- Anchor every visible event to the word that names it (long_comp time_map anchors, PCHIP); check with saysee.py.
  Picture may lead its word by up to 3 s, never lag it by more than 1 s (our window; the source says simultaneous).
- Events nobody names go in pauses, not under a sentence about something else.
- Re-check every shot reused by time (montage, thumbnails) after a time map changes.
- Give each named event a small sound through the same time map (ping / glass fifth / swell peaking ON the event);
  under narration the ducking keeps them 14-15 dB below the mix (measured), inside the 12-16 dB rule.

## 3s. Ejecta as a sunlit dust medium; a moving body over static plates (DART hybrid, 7 comp rounds, 2026-12-11)
TESTED on analytic stand-in plates (the Blender plates were still queued); the physics part is STUDIED:
- Render ~300k mass packets as a medium, not as dots: splat optical depth T and T*S per packet, then
  L = L_behind * exp(-T) + (sum T*S / sum T) * (1 - exp(-T)), with S = w * P_HG(theta) / 4 pi (w 0.3, g 0.45) and
  theta from each packet's own sun-camera geometry. Self-dimming, a bright opaque base and see-through rays come free.
- Give each packet ONE blur scale by the packet count around it (fine 1.6 px, 3x, 8x). Choosing the scale per PIXEL
  let the coarse blur spread the opaque core (T ~ 1000) over half the frame: a bright "bowl" with a dark arc.
  Measure before redesigning: a count of packets in the bowl region found none, so it was the renderer, not the
  physics. Tilting the cone to "fix" it first only turned one filament into a vertical beam.
- A packet near the camera is a cloud tens of metres across: cap its surface density as if it were >= ~260 m away,
  or it becomes a wall.
- Keep the fast fine dust faint (area per mass ~ v^0.2; v^0.55 made the cone full-size at 3 s and left the time-lapse
  nothing to grow). The growth that reads: narrow jets at 1 s, wide rays at 20 s, half the sky at 2 min.
- Fine grain only where packets are dense (the rays); everywhere else a smooth medium. Uniform per-packet blobs read
  as snow at 1080 px.
- STUDIED, crater scaling for a porous target (mu 0.4): v ~ x^(-1/mu), launch time ~ (x/R)^(1+1/mu) * T_crater,
  mass faster than v ~ v^(-3 mu). In 5e-5 m/s2 a 25 m crater grows for ~10 min, so slow ejecta keep leaving for
  minutes and the base stays bright through a time-lapse. Sample speeds log-uniform with mass weights, or the fast
  tail gets a few hundred packets out of 300k.
- A body that moves across the sky over static plates: cut it out by its mask, move it in 2D with its depth, the
  airless black sky behind it needs no fill. Do positions in the inertial frame and rotate into the ground's frame
  (from Didymos, spin 2.26 h: Dimorphos sinks 2.15 deg/min, the sky drifts 2.65 deg/min). The ground's own lighting
  stays as rendered; keep the time-lapse short enough (the Sun moved ~10 deg in our 3.5 min).
- Vacuum at a fixed exposure for sunlit rock: no stars (the brightest are ~1/300 of a rock pixel), Earth at mag -8.5
  ~2.5x a rock pixel (one honest bright point). A ~1 ms impact flash giving ~0.2 of the Sun's irradiance is a lens PSF
  (Gaussian core + power-law halo) that whites the frame out for 2-3 slow-motion frames.
- Hypervelocity needs slow motion, labelled: at 6 km/s from 1 km a spacecraft crosses the frame in ~0.03 s; x100
  gives ~3 s. A 19 m craft at 950 m is ~26 px: render it once through a narrow lens (3 deg, 512 px), lit by the
  scene's sun, and use it as a scaled sprite.
- In a 9:16 frame a cone seen side-on opens UPWARD from the impact: put the body at ~0.39 of the height with a
  wide lens (74 deg) so the fan has sky above it; at 60 deg it ran into the title block.

## 3t. Night skies that survive YouTube compression (study 9, Hawaii 1859 chapter, 2026-12-12)
STUDIED: CAMBI (Netflix banding index, arXiv 2102.00079; in libvmaf: `-lavfi libvmaf=feature=name=cambi`; 0 = none,
~5 = visible); banding hurts perceived quality most in dark flat areas and PSNR/VMAF miss it (arXiv 2202.11038);
GoT "The Long Night" (2019): a fine dark master still broke into blocks on streams.
TESTED (synthetic sky + 2 real chunks, encoded like YouTube: H.264 3 Mbit/s and VP9 2 Mbit/s at 1080p):
- Judge a night AFTER the encode, never in the master: per-frame grain scored 0.07 in the master and 13.3 on VP9
  (worse than dither only, 11.7). The encoder chases changing noise, then smooths it and the bands come back.
- Grain that holds still is texture to the codec: static grain 0.32 (H.264) / 7.0 (VP9); one pattern held 12
  frames 0.47 / 6.5, as good as static and still alive. On the real Hawaii chunks held-12 grain cut CAMBI
  5.5 -> 1.4 and 4.5 -> 0.8 (H.264), 12.4 -> 5.8 (VP9), keeping 83-90 % of the stars.
  Recipe: rms 2.5 levels, 1.5 px clumps (gaussian), weight max(4L(1-L), 0.35), new pattern every 12 frames, TPDF
  dither, round (do not truncate).
- Held grain needs a locked camera; on a moving shot the still pattern slides like a dirty window (move it with the
  background or use a brighter grade instead).
- A dark lift bands less on VP9 (2.4) but turned a deep red aurora pink and the sky milky grey: a lift is a grade
  decision checked by eye, not a codec fix. Beauty first: no lift on that chapter.
- Prove test variants differ (cmp / hash) before reading a table: a branch bug gave two "different" rows identical
  files. Notes: learning/2026-12-12-dark-scenes.md.

## 3u. 24 fps on phone screens: judder and safe motion speeds (study 10, 2026-12-12)
STUDIED: Chapiro, Atkins, Daly 2019 (ACM TOG 38(5) 142, Dolby): pans of 17/11/7/5 s across the screen = 2/3/4.7/6.6
deg/s at 3 picture heights; frame rate is the strongest judder factor, then luminance and speed (brighter = more
judder); contrast 0.5-0.95 and shutter angle 0/180/360 deg were NOT significant for the judder score; a 7-s pan at
24 Hz and 2.5 cd/m2 mean was their upper bound of acceptable cinema judder. RED/Sony rule: one frame width per >= 7 s.
Android players switch the screen rate only when seamless (Media3 default), so a 60 Hz phone shows 24 fps as 3:2.
How the YouTube app handles 24 fps on phones: no official source (unknown).
TESTED (own simulation + measurement):
- Refresh maths (eye tracking a pan of v px per frame): 48/120/144 Hz hold every frame evenly (error 1.0 v, 0 % below
  20 Hz); 60 Hz (3:2) 1.2 v with 21 % of the error power as a 12 Hz stutter; 90 Hz (4,4,4,3) 1.2 v, 13 % as a 6 Hz beat.
  30 fps divides 60, 90 and 120 Hz evenly; 24 fps divides only 48, 120 and 144.
- pipeline/tools/motion_judder.py (copy: scripts/motion_judder.py; phase correlation, whole frame + 4x6 blocks, p90,
  stretches >= 0.5 s) read a synthetic 8 px/frame pan as 8.0. Limits in frame-width terms: SOFT = width/(7 x fps)
  (6.4 px/fr on a 1080-wide Short, 11.4 on 1920), HARD = 2.5 x SOFT (16 px/fr = 4.7 deg/s on a phone at 30 cm).
- 11 of our Shorts: tripod timelapses (black hole near the Sun, Tanis) never pass HARD; the risky shots are a fast
  zoom into a star field (SN 1054: sharp stars jump 15-80 px/fr for 2.6 s), a star field turning ~16 px/fr (Pluto
  end) and old flights (dust devil 58-78 px/fr for 12 s, comet 20-49 px/fr).
Rules:
- Keep sustained motion (>= 0.5 s) under SOFT; flashes, cuts and whips do not count.
- Above HARD pick one: slow it / spread it over more time; draw point sources (stars) as streaks along the motion
  (blur = 0.5 x px/frame at 180 deg) so a still eye sees a line, not a stepping dot (our reasoning, to test on a
  phone); or make that Short at 30 fps (comp-only cost, our plates are stills).
- Do not relax the rule because the phone screen is small: phones are brighter than cinema.
- Run motion_judder.py on every final next to the eyes check; CHECK = a HARD stretch exists, look at it.
Notes: learning/2026-12-12-judder-24fps.md.

## 3v. Making still volumes move honestly: the time-rate test, flow maps, cloud decks (study 11, 2026-12-12)
STUDIED: flow maps (Vlachos, Portal 2, SIGGRAPH 2010, via Catlike Coding): slide a texture along a 2D flow field for
one period, restart with a jump (<= 0.25) while its weight 1 - |1 - 2p| is 0, a second phase half a period later,
per-pixel phase offsets from low-frequency noise. Variance-preserving blend (Heitz & Neyret 2018).
TESTED (scripts/flowmap.py, numpy; eyes + motion_judder on every probe):
- Time-rate test first: apparent motion = v / d x rate / fps x f_px. < ~0.2 px/frame reads still; 0.2 .. SOFT
  (3u) = stream it; > ~25 px/frame = steady streaks in a long exposure (draw static) or boiling in a short one (avoid).
  Enceladus grains (~100 m/s at ~600 m) are 9 px/frame even in real time and 400+ at our 46-670x: frozen plumes are
  the honest picture; get the change from light, cuts, counters. Mars twilight clouds (65 km, 38 m/s) at 53x: 0.3
  px/frame measured on 1920 (eyes: no visible change in 3 s); at 170x (dusk compressed to 8 s): 0.9 px/frame, eyes:
  first change 0.75 s, never still > 2 s.
- Flow map pulse (2 s, uniform flow): plain Catlike blend swings contrast 29-37 % and motion 25-29 % (the texture
  goes soft twice a period everywhere at once); + variance-preserving blend 13-17 / 12-15 %; + uniformized noise
  phase offsets 10-12 / 6 %. Speed set 2.05 px/frame, measured 2.14. Use both fixes.
- Uniform wind: no flow map; slide the texture in the layer's own plane and project rays onto a spherical shell
  (flowmap.deck_coords): clouds converge to the horizon by themselves. Keep a flow map for plumes, vortices, curtains.
- Twilight clouds: shadow height R(1/cos d - 1) (Mars, Sun -4.5 deg: ~10 km), so 50-80 km clouds stay fully sunlit
  through a whole dusk; their light grazes high (white), the path down to us crosses the dust (tau x airmass, blue
  eaten most): low clouds dimmer and warmer. Look-dev 3 rounds: whole-sky iridescent fbm = oil slick; banded streets x
  fine fbm = clouds in perspective but cotton edges; soft fbm (beta 3) with 1:6 fibres along the wind and pastel
  colour only on thin edges within ~45 deg of the Sun = the side streaks match NASA's photos, central clumps still
  read as cumulus. Keep a clear window around the story object (Earth as the evening star).
Notes: learning/2026-12-12-flowmaps.md.

## 3b. Modeling (Blender 5.x from Python)
STUDIED (7 modeling tutorials, read from frames + captions; bpy untested):
- Silhouette first, at real scale: a 1.8 m reference in front and side views before any detail.
- Characters/astronauts: Skin-modifier skeleton (~20 vertices, per-vertex radii from the figure tables, branch
  smoothing 0, symmetry X) + Subdivision 2; it can generate an armature for posing.
- Rock masses: Remesh voxel ~0.15 m -> Displace 0.32 (midlevel 0.5, normal) -> apply -> sculpt -> second image
  Displace on UVs. Strata: push vertices out with a sawtooth in height on steep faces only (layer ~0.6 m, ledge
  ~0.12 m, dip ~5 deg).
- Hard surface: low cage + Subdivision with creases picked by face angle; Bevel (offset ~0.016 m, 4 segments,
  30 deg limit, harden normals) + Weighted Normal (face area, weight 50, keep sharp).
- Topology: poles, triangles and n-gons only on flat areas; Shrinkwrap (vertex group) + Data Transfer of custom
  normals blends greebles into a hull.
- Railings, cages, trusses: Wireframe modifier (even thickness, replace original).
- Buildings/kits: Geometry Nodes Resample Curve -> Mesh to Points -> Instance on Points (collection, pick instance)
  -> Duplicate Elements for floors.
- Practice curriculum (in order): astronaut readable at 30-120 px; person from behind; sea stack with strata;
  topology drills; lunar lander; lighthouse; temple portico; rover; GN habitat + rock field; hero spacecraft.
  Pass checks: silhouette match >= 0.85 at 120 px vs a reference, zero non-manifold edges, triangle budget,
  render-time budget at 50% resolution.
- TESTED (exercise 1, astronaut, 2026-12-11; work/_training/astronaut/astro_build.py): a pressurised suit from the
  CC0 Blender Studio male base mesh (assets_dl/human-base-meshes, 10.6k verts, A-pose arms ~23 deg out = fine for a
  standing astronaut): scale to 1.75 m, push every vertex out along its normal, voxel-remesh, smooth, cut the head off
  at the neck ring. Inflate 0.026 m read as a white bodysuit (calves, buttocks, pecs); 0.040 m + voxel 0.014 m +
  Smooth 0.8 x 24 reads as a pressurised suit (fingers merge into mittens, anatomy washes out); +0.022 m extra below
  z 0.2 m gives lunar overshoes. Bellows: sin^2 rings (0.032 m pitch, 0.010 m deep) at knees/elbows show only close up.
  Helmet shell + gold visor cap + neck ring + PLSS 0.46x0.25x0.64 m with OPS on top, top at the helmet centre: the
  helmet + pack silhouette alone carries the read at 30 px. ~49k tris, built + 4 views (480x800, 24 spp) ~3 min.
  A gold visor in vacuum mirrors black sky: it reads gold only where it mirrors the ground (physics, not a bug).
  Material split by face centre leaves jagged cuffs: next time use a distance band or separate cuff rings.
  Blender -b: render.filepath must be ABSOLUTE (a relative path rendered and saved nothing, no error).

## 3c. Sound and music
STUDIED (3 leading space videos measured with ebur128 + numpy; published mixing studies):
- Master -14 LUFS integrated, true peak <= -1 dBTP; LRA 5-8 LU narrated (music-only stretches 10-12).
  TESTED (black-hole Short, 12-10): asking loudnorm for TP -1.0 landed at -0.86 dBTP after the AAC encode; ask for
  -1.5 to land under -1 (measured -1.35, still -14.3 LUFS). Always re-measure the encoded file, not the WAV.
  YouTube turns loud uploads down, never quiet ones up.
- Music 12-16 dB under the voice (target 14; both narrated leaders measure ~14); rises to body level in holds.
- Ducking 8-12 dB, attack 80-150 ms, release 0.6-1.0 s, driven by the narration envelope with gaps < 0.6 s merged.
- Under the voice cut the music 4-6 dB at 2-5 kHz, roll off above 8 kHz, keep the bass. Music-only stretches stay
  dark (pads low-passed at 1.5-3 kHz).
- True silence is rare: one 2-3 s drop-out per 6-8 min at the biggest turn; elsewhere 1-1.5 s dips of 10-20 dB.
- Arc: open ~12 dB under body level and reach it in 10-20 s; one long +10 dB crescendo over 2-3 min; drop 8-12 dB
  at ~80% for the loneliest moment; rebuild into the finale.
- Harmony: warm major/sus2 add9 for home; jump up a major third for wonder; relative minor for far, lonely places;
  dread = no third, a 36-41 Hz drone with slow beating, sparse high pings. 40-60 bpm, no drums. One instrument
  palette for the whole video; change mood by harmony and register.
- Transitions: 2-4 s crossfades on the picture dissolves with the chord change there; risers only into the 2-3 biggest
  reveals, with a 0.3-0.6 s cut to silence before the hit.
- Synth recipes: warm pad (5 saws +-8 cents, low-pass 1.8 kHz, 5 s reverb); cold drone (E1 + beating fifth, stretched,
  swept noise band, random pings, 8 s reverb); low riser (noise 200 Hz -> 4 kHz + saw up an octave, -30 -> -6 dB, cut
  before the hit); sub impact (sine 55 -> 32 Hz, 2.5 s decay, peak -6 dBFS).

## 3c+. The dopamine cycle and dread music for Shorts (2026-12-11)
STUDIED: Salimpoor et al. 2011 (Nat Neurosci 14:257). Dopamine is released twice: in the caudate during the
ANTICIPATION of a peak, and in the nucleus accumbens AT the peak (the chills). Blumstein et al. 2010 and 2012:
chaotic noise and abrupt UPWARD pitch jumps raise arousal (p < 0.0001 and 0.029 in 10-s test pieces). The effect
vanished under a calm video, so the picture must agree with the sound. Further study: Vox on Dunkirk's Shepard tone,
two composer lessons, The Conversation and Scientific American on horror scoring.
TESTED on our channel: our most viewed Short had an ordinary swipe-stay rate, but 60 % watched to the last frame and
the average view was 96 %. Its sound was an 18 Hz bed, breathing, a heartbeat and silence before the impact.
- The cycle, 2-4 times per Short, the biggest at the payoff:
  - ANTICIPATION: rotate the device so Shorts do not sound alike. Options: a heartbeat and breathing that speed up;
    a Shepard-Risset rise (octave partials gliding under a bell-shaped loudness curve, 0.12-0.17 oct/s); a distorted
    bass pulse with accelerating tempo (72 -> 150 bpm); a semitone string cluster with tremolo, an upward glissando
    and 40-70 Hz roughness (Psycho's scream quality); a clock that speeds up.
  - SILENCE: 0.3-0.6 s with EVERYTHING cut, ambience too. Put it in a voice gap; the voice must never be cut.
    A variant cuts only the music and lets the voice alone lead into the hit.
  - HIT: for dread, a braam (detuned saws on root, fifth and octave, a filter that snaps open, saturation) plus a
    stinger (a cluster that jumps up 3 semitones in 0.12 s, plus a noise burst). For awe, a soft felt thump plus a
    warm chord a major third up.
- Bed under the whole Short: a metallic drone. Use a sine plus an octave of 3 detuned voices plus a minor second
  that clashes, through a comb at ~85 % feedback cross-faded by a 0.045 Hz LFO, with a 650-1900 Hz band hard-clipped
  for grit. Never static.
- Gentle or sacred topics (a Nativity sky) get eerie wonder, not horror: glass notes, no clash, a major-third bloom.
- TESTED (our mixes, phone band 180-8000 Hz vs full):
  - A braam with a strong sub sat 9 dB lower on a phone, and its sub ate the peak headroom. Sub at 0.22 plus a
    180-1600 Hz tanh band brought the gap to 3.5 dB. The flare hit came out +4.6 dB louder on phones than the old mix.
  - Heartbeats and impacts need a 200-950 Hz 'skin' transient plus the 3rd partial, or a phone plays nothing.
  - A Shepard tone with harmonics from 55 Hz filled 70 Hz-12 kHz and sat on the voice. Start it at 2x the root,
    use 5 octaves, and keep pure sines for awe. While the voice speaks, cut the music by ~5 dB at 2-5 kHz.
- Pipeline: lay the music on the FINISHED mix (voice plus effects). Read the voice files only to find where speech
  is: duck the music 7 dB under it, keep music 8-9 dB under the voice level in the gaps, and check that no silence
  crosses a word before rendering. This retrofits every Short without rewriting its sound script.
- STUDIED (Ben Burtt, WALL-E): put a sound with everything that moves; build sound and picture together; let a sound
  change with the state of what makes it; the best sound is the one nobody notices was designed.
- TESTED (voiceless Tanis + DART, `scripts/sound_sync.py SOUND.wav beats.json`, phone band 300-4000 Hz):
  - Every visible event needs a sound a PHONE can play: a 25-45 Hz quake rumble left the phone-band level unchanged
    at the shake (-25.5 dB before and after). Fixed with a rustle + pebble rattle (300-3000 Hz) and a 150-600 Hz blow.
  - The event's sound must beat the bed in the phone band: the score sat 6-20 dB above every place sound and buried
    the seiche. Duck the score above ~250 Hz for 1.5 s (6-8 dB) on the event and keep the sub rolling.
  - A breath before a hit is cut on the REVERBERATED mix: cutting the dry tone 0.35 s early left a 2.6 s reverb tail
    in the gap. Ducking the wet score gave -27 -> -42 -> -29 dB, which reads as build -> silence -> hit.
  - The reward lands ON the event: a 4-ping glass chord within 36 ms (+14 dB), not a quiet ping 0.2-0.45 s late.
  - A visual ramp gets a sound ramp; a visual jolt gets a hit. Read the comp before scoring an event (a hit on the
    surface waves would have been unmotivated: the shake ramps over 0.7 s there).
  - A slow-motion entry needs its own cue (a tone falling 220 -> 70 Hz plus a swoosh: onset 6.5x at 1 ms lag); a
    held breath alone is too quiet.
  - Check AFTER the music too: music cycles timed to a narration put a hit on a glow captioned "in total silence"
    and the BIG hit on a cut instead of the payoff. Re-time the build -> silence -> hit cycles onto what the viewer
    SEES, mute the music where silence is the content, one big hit per Short on the payoff (Tanis shake 8.9x on
    time, 1054 nebula +1.5 -> +13.8 dB).

## 4. Narration with a local TTS (Kokoro-82M)
- TESTED: flowing 9-13-word sentences sound better and are heard better than telegraphic lines.
- TESTED: emphasis = a short break BEFORE the key word; "!" does nothing.
- TESTED: splitting every sentence into its own chunk narrows the melody (13 -> 11 semitones).
- STUDIED (model code + measured style vectors): style dims 0-127 = timbre, 128-255 = prosody predictor.
  Blending voices averages the prosody flat (our 3-voice blend was flatter than each voice alone).
  Experiments: keep the blend's timbre but take the prosody half from one voice; push the prosody half away from the
  mean voice (gain 1.2-2.0); pin one style row so short chunks keep the long-line melody.
  Accept only if melody range >= 14.5 st, accents >= 3/s and a speech recogniser still hears every word.
- TESTED (12-10, 9 variants, same 67-word text, WER 0 for all): taking the prosody half from am_fenrir lifts the
  melody of our 3-voice blend from 13.0 to 15.6 st (pro benchmark 15.7). Prosody gain does not help: x1.4-1.8 on the
  blend kept 12.5-12.8 st, and on fenrir x1.3 -> x1.5 lowered accents 2.68 -> 2.51/s. Pinning a style row changed
  nothing (13.1-13.2 st). Range and accents trade off between voices (lewis 3.58/s at 10.3 st, fenrir 2.8/s at
  14.6 st), so no single style vector reaches both targets. Use fenrir prosody x1.3 and carry accents in the TEXT
  (break before the key word).
- Benchmark (pro long-form narrator, measured): 2.7 words/s, 2.6 pauses per 10 words, p90 pause 2.4 s,
  melody range 15.7 st, 3.5 accents/s.

- TESTED: Kokoro phoneme hints with non-ASCII IPA crash on a Windows console (cp1252) unless PYTHONIOENCODING=utf-8.
- TESTED: "moved a moon" was heard as "moved to moon" (the article reduced to a schwa); one more word ("a whole moon")
  fixed it, WER 0. A rare name with an IPA hint ([Didymos](/dˈɪdəmɑs/)) went from "to demos" to "Didamas".

## 5. Long video packaging (first long video of a Shorts channel)
STUDIED (YouTube Help / Creator Insider / third-party data, 2025-2026):
- Shorts viewers are NOT pushed to long videos automatically: build the bridge yourself (Related video on the best
  Shorts, pinned comment, community post). Related video, pinned comments, chapters, Test & Compare and clickable
  description links can require advanced features (ID or video verification).
- Pay off the click within 5-10 s; title card <= 2 s; no logo intro; re-hook mid-video; outro < 25 s.
- STUDIED (YouTube Help + vendor advice, 12-12): end screen = last 5-20 s, 2 elements (one video + subscribe) over a
  calm picture; name ONE specific next video, but say it out loud only if it is already out - an element can be
  swapped after publishing, a spoken line cannot. Read end-screen click rate WITH the retention at the outro.
- Test & Compare: up to 3 titles and/or thumbnails, judged by watch-time share; up to 2 weeks; Premieres qualify
  after they end; editing during the test stops it; with no clear winner the first uploaded version stays
  (references/thumb.md, references/algo.md).
- Order a multi-segment video by rising stakes; never open with the weakest picture right after a big promise.
- TESTED (making the Long #1 thumbnails, 5 rounds with eyes, learning/2026-12-12-thumbnail-make.md):
  - Render thumbnail stills from the comp WITHOUT the burned-in label/clock (switch the overlay off): the label is the
    brightest thing on a still, it fools subject detection, and painting it out next to a glowing Sun leaves boxes.
  - The words never cover the sky object: two lines in the left third beside it, split labels at the horizon's height;
    the lower-right corner stays free (duration badge).
  - Check at 246x138 and 168x94: words at >= ~20 % of the height read at 168 px, 13 % is borderline; a person at ~19 %
    of the height still reads as a person at 246 px.
  - Moving a sun between two frames: mask it, rebuild the sky by normalised convolution, add the other sun's excess
    over ITS local sky (row medians leave stripes). Tint any bloom warm, or an orange sun turns neon yellow-green.

## 6. Facts
- Every number on screen is computed (Python) or cited; competitor numbers are often wrong or over-precise.
  Example checks: "88 million years" for the Sun's vertical bob is too precise (use "roughly 60-90 million");
  "1 million satellites brighter than any star" fails (depends on design; winter midnight shows none).
- Label: "Simulation, not real footage" / "CGI / artist's impression"; disclose synthetic narration.
- TESTED (month prep of 30 videos, 2026-12-10): "the closest since..." / "the first..." claims fail most often against the
  RECENT past, not the distant one. "Jupiter-Saturn 2080, the closest since 1623" was false: December 2020 was 6.1 arcmin
  vs 5.9 in 2080 (astropy builtin ephemeris, minutes to check). Before any superlative, compute the last comparable event.
  Same day: "first colour photos from another planet" (Venera 13, 1982) was false (Viking on Mars, 1976) -> name the place
  exactly ("of the surface of Venus").
- TESTED (Bethlehem, 12-10): astropy's builtin ephemeris (plan94) is only specified 1000-3000 AD; for an ancient sky it
  gave 7' at dusk for the 2 BC Venus-Jupiter conjunction, the truth (DE441) was 80" at dusk and 35" at closest. Use the
  public JPL Horizons API (no install): dates as 'BC 2-Jun-17 18:00' (negative years are refused), CENTER 'coord@399'
  with SITE_COORD 'lon,lat,km', QUANTITIES '2,4,9,10,13'. Planet bodies like 599 have no ephemeris before 1600: ask for
  the system barycenter ('5'), off by < 1". It also gives the Moon: that evening was a FULL Moon rising behind the
  viewer, which changes the whole look (moonlit hills, few stars). Query everything in the sky, not only the subject.
- TESTED: popular "last words" or quotes are often paraphrases (Opportunity's "my battery is low and it's getting dark" is a
  journalist's summary of telemetry). Never voice them as quotes; if the topic is famous for it, say so in the description.
- TESTED: the same hit sequel two days running (two "Your Beach..." Shorts) breaks variety; plan fallback topics with the
  neighbouring days in view, and put franchise words in the plan header (Titan + shore = "Attack on Titan" results;
  write "Saturn's moon Titan").
- STUDIED-free check: a "real" system usually breaks the movie cliche - Kepler-16's second sun gives 1.6 % of the visible
  light (a red spark, not twin suns); Proxima b is probably locked (no sunrise at all). Compute brightness ratios before
  drawing two equal suns or a sunset on a locked planet.

## 7. Deep notes (references/, studied 2026-12-09, every rule checked by a sceptic)
Open the matching file before working on that subject. Each has rules with sources, recipes, exercises with pass
checks, and its Blender 5.3 API claims run in Blender.
- references/grade.md - AgX and other views measured in codes, contrast looks, CDL maths, halation and grain sizes.
- references/volumes.md - haze (Koschmieder), mist pass, volume scattering settings, dust and smoke on a laptop.
- references/water-ice.md - Cox-Munk glitter, Fresnel at grazing angles, the Ocean modifier, ice and frost.
- references/planets-sky.md - sky colours and sizes from other worlds (Mars dusk blue, Saturn from Enceladus...).
- references/parallax25d.md - plates, light groups, shadow catcher, exact relighting, 2.5D pushes.
- references/render-eng.md - Cycles on a weak CPU: sampling, light tree, resumable sample subsets, BVH, tiles.
- references/values-color.md - value range, three value masses, contrast concentration, saturation budget, safe box.
- references/motion.md - camera shake as rotation below 3 Hz, gyro profiles, push speeds, motion blur.
- references/tde-look.md - what a star torn by a black hole looks like: pass distance, arcs, timing, colour.
- references/night-sky.md - limiting magnitudes, star colours and sizes, twinkle, airglow, the eye at night.
- references/story-doc.md - narration structure, words per segment, the claim first, loop endings.
- references/thumb.md - thumbnail text, faces/objects, contrast at small size, Test & Compare.
- references/algo.md - how Shorts and long videos are counted and recommended (2025-26), what to judge by.

## Not in this skill
Owner/channel private details, credentials, copyrighted transcripts or frames from others' videos.
