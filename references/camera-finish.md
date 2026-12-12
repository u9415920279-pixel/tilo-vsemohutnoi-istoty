# Looking captured, not rendered: camera realism, the cinematic shot checklist, finish and encode tests, pipeline lessons

Read when: composing a shot, grading/finishing frames, camera shake, encoding (BT.709), measuring frame 0.
Moved verbatim from SKILL.md v0.30.0 (2026-12-12); section numbers kept, so old
cross-references like "section 3d" still point here. Sections:
- 3a. Looking captured, not rendered (camera realism)
- 3a+. Cinematic shot checklist (from film VFX breakdowns)
- 3d. Tested on our own pipeline (2026-12-09 evening)
- 3l. Pipeline lessons (2026-12-10, a full disk and a black-hole Short)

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
- TESTED 2026-12-12 (ffmpeg 9.1): after a -vf/-filter_complex chain, the CLI options -color_primaries/-color_trc are
  overridden by the frames' own (unset) properties: every Long #1 chunk came out tv,bt709,unknown,unknown (only the
  matrix tagged by scale=out_color_matrix). Fix inside the chain: `...,format=yuv420p,setparams=color_primaries=bt709:
  color_trc=bt709:colorspace=bt709:range=tv`; on an existing file without re-encoding: `-c copy -bsf:v
  h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`. Never concat (stream copy)
  chunks whose tags differ: the MP4 keeps one SPS. Decoding stays right meanwhile (matrix + range are what decode uses).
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
