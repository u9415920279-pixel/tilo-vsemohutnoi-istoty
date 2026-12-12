# Looking captured, not rendered: camera realism, the cinematic shot checklist, finish and encode tests, pipeline lessons

Read when: composing a shot (9:16 layout, black level, horizon, push size), finishing frames (float in, bloom, grain, shake), encoding with BT.709 tags, measuring frame 0, sun glitter on water, pipeline bugs (RAM, JPEG frames, resizing data plates).
History: moved verbatim from SKILL.md v0.30.0 on 2026-12-12; section ids were kept, so a bare "section 3d" anywhere in this skill means the section with that id (the core's index says which file holds it).
Sections:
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
  halation ring ~14-17.5 px, strength modest (references/grade.md R20-R21; R-ids are ids of the original study note,
  a project file, not bundled; the lines of grade.md that hold these sizes start "Halation ring" and "Grain scale").
  Scope: this grain is the general film look of a camera-POV finish. Against banding in a dark sky it is NOT the
  fix (CORRECTED by references/lookdev-night.md 3t: grain renewed every frame scored worse after a VP9 encode than
  dither alone; use grain held 12 frames, rms 2.5 levels, 1.5 px clumps, on a locked camera, and judge after a
  YouTube-like encode).
- Camera rig: Focal Target empty (Damped Track, -Z) + Focal Point empty for DOF (Copy Location with offset) +
  Follow Path ABOVE Damped Track in the constraint stack; high curve resolution; animate Evaluation Time so the camera
  eases, lags and catches up instead of moving at constant speed.

## 3a+. Cinematic shot checklist (from film VFX breakdowns)
STUDIED (7 studio breakdowns read frame by frame: The Martian, Interstellar, Gravity, Guardians 3, DNEG space reel,
Dune analysis; luma measured on key frames):
- One motivated key light, planned first; in space no fill except planetshine; fill takes the environment's colour.
- Subject against the light, exposed for the sky so it falls to silhouette; scale cue (person, rover, ship) >= 2.5%
  of frame height on a Short (48 px of 1920); 1.5% reads only against the brightest band (section 2).
  TESTED (references/figures.md 2): the 2.5 % is necessary, not sufficient. The background decides: a 58 px figure
  (58 / 1920 = 3.0 %) vanished in front of rocks, a 29 px one read against the brightest haze band. Put the cue
  against the brightest haze band or the sky, then check the size.
- Black level by medium: with air the darkest 1% sits at 20-50/255 and shadows take the sky's colour (Mars grade:
  shadows ~RGB 60,25,14); in vacuum ~8-10. Only the hottest source clips and blooms; the rest stays under ~200
  (needs 16-bit/EXR frames into the finish, not 8-bit PNG). Night with air: p1 ~8-18.
  This bullet is the canonical black-level rule of the skill: with air p1 20-50 tinted like the sky (dusty Mars air:
  aim for 20-40, see the TESTED line at the end of this section), vacuum 8-10, night with air 8-18. Pass-bands in
  the exercises of the deep notes (grade.md E2 "20-45", E3 "6-12") are those exercises' own bands. A measured p1 one
  code outside a band is "borderline", not "follows the rule".
  (History wording: "16-bit/EXR ... not 8-bit PNG". Since 3d the finish takes the FLOAT frame, EXR / .npy or in
  memory; a 16-bit PNG opened by PIL is 8-bit, see 3d.)
- Exposure and eye-adaptation target by scene (whole view, black ground left out, ground and sky separately): the
  tested cases are listed in references/lookdev-skies.md, "Eye adaptation targets used in the cases".
- >= 3 depth planes fading into haze (none on airless bodies; use a mist pass).
- Horizon 80-90% down for sky-object shots in 16:9, ~30-35% for journey shots, never 50%. CORRECTED for 9:16 Shorts:
  rows below ~0.65 sit under the title/buttons, so keep the subject and any figure inside y 0.15-0.65 of the height
  and put the horizon at 0.55-0.70 (0.60-0.70 when the lower frame is a reflection). The giant object runs out of
  frame or gets >= 60% empty space. Long lens (25-50 deg FOV) makes sky objects huge.
  LAYOUT OF A 1080x1920 SHORT, stated once (other places point here):
  - Subject and figures inside y 0.15-0.65 of the height = 288-1248 px (0.15 x 1920 = 288, 0.65 x 1920 = 1248; the
    same box as the safe box of references/values-color.md and check R17 of scripts/frame_critic.py).
  - A one-line clock sits at 90-140 px from the top; a two-line info block reaches 165 px (TESTED, 3l and 3d).
  - Captions start at >= 190 px under a one-line clock and >= 210 px under a two-line block (TESTED, 3l and 3d);
    keep that top in the caption SPEC (3d). Caption wording, size and fill: references/shorts.md 1 and 1c; its
    STUDIED "~200-230 px from the top" is the studied starting value that these tested numbers refine.
  - Horizon at 0.55-0.70 of the height (0.60-0.70 over a reflection); R18 of frame_critic.py passes 0.55-0.70.
- One hue family + one accent; warm key vs cool shadow; render neutral, then split-tone grade.
- Camera moves a crew could make: slow push <= 3-5%, pan, drift; no swoops. Lens effects only on the brightest source.
  A push is texture, not the change: 3% over 10 s moves the frame edge ~3 px/s, nobody notices it. The visible change
  every 3-5 s must be an event, a cut or a counter.
  Two push sizes, two cases: 3-5 % = this STUDIED limit (film breakdowns) for a camera move planned into a shot,
  where the push is only texture. z 1.08-1.10 (8-10 %, smoothstep) = TESTED 2026-12-12 as a POST fix on rendered
  chunks of a narrated long video whose length the narration fixes (references/long-video.md 3r++): there the push,
  anchored on the burned-in CGI label, is the change a dead stretch needs. Any push must still pass the speed
  limits of references/motion.md 3u.
- Light wrap 3-10 px over silhouette edges (needs a matte pass).
- Cheap on a laptop: render static layers once as stills, volumes/geysers on black at half resolution, composite and
  push in 2.5D. Hero simulations (destruction, fluids) are out of reach: fake with 2D elements.
- TESTED (measured on our own finished Shorts 12-09): Mars shot crushed its shadows to 0 (p1 = 0) although Mars has
  dusty air; the red-giant beach (p1 = 51) and Betelgeuse (p1 = 25) already follow the rule. Lift black to 20-40 with
  the sky's tint on every world with air.
  (CORRECTED wording: p1 = 51 is one code above the 20-50 band = borderline, not "follows the rule"; p1 = 25 is
  inside it. "20-40" is the aim that came out of this Mars case, dusty air; the band for any world with air stays
  20-50, see the black-level bullet above.)

## 3d. Tested on our own pipeline (2026-12-09 evening)
TESTED (measured on our renders and tools, not only read):
- 16-bit frames are not 16-bit if PIL opens them: a 16-bit RGB PNG comes back as 8-bit (241 levels measured), so the
  Sun, white sand and a cloud edge bloom the same. Hand the compositor's float frame (values above 1.0 kept) straight
  to the finish in memory; then a 10x brighter light blooms wider (43 / 102 / 134 px for 1 / 10 / 100x measured).
  TWO STAGES, do not mix them up: (1) INTO the finish: renders and plates arrive as float (EXR / .npy or in
  memory), so bloom, halation and the tone map see values above 1.0. (2) OUT of the comp, to the encoder: the
  finished display frames are written as JPEG q97 4:4:4 to a .tmp and renamed (3l). "Float frames into the finish"
  and "JPEG q97 frames" are these two stages, not two opposite rules.
- Camera shake is a ROTATION, set in degrees, and lives below 3 Hz. Products of 7-13 Hz sines alias at 24 fps: our
  old jolt put 49 % of its power above 6 Hz (peak 10.7 Hz) = digital jitter. Band-limited noise with measured gyro
  profiles fixed it (impact jolt peak 2.7 Hz, 7 % above 6 Hz; tripod 0.35 deg/s; standing handheld 88 % below
  0.5 Hz). Pick by story: tripod for sky events, handheld-still when "someone is there", walk only for POV.
  px per degree = focal/36 x frame long side x pi/180 (46.5 px/deg at 50 mm, 1920 px).
- Sun glitter: Principled water roughness 0.03 is a mirror (path 0.73 deg wide at a 3.9 deg source); 0.40 matched
  Cox-Munk for 3 m/s (1.5-1.8 deg measured vs 1.72 predicted: FWHM = 270 deg x sqrt(0.003 + 0.00192 U) x sin h).
  Measure, don't guess: scripts/glitter_measure.py on the plate.
  Case of these numbers: Principled BSDF on open water, source 3.9 deg high, wind 3 m/s.
  0.03 = a mirror (water-ice.md: roughness 0-0.1 = a windless pond only); 0.40 = a 3 m/s sea. The STUDIED far-sea
  table of references/water-ice.md gives 0.42 for Principled at 3 m/s (0.50 / 0.57 at 7 / 12 m/s), a studied
  value beside the tested 0.40, not a second rule. 0.003 + 0.00192 U is the crosswind slope variance, as
  glitter_measure.py computes it; water-ice.md writes the width as 270-290 deg x sqrt(MSS / 2) x sin h with
  MSS = 0.003 + 0.00512 U. At U = 3 m/s, h = 3.9 deg both agree: 270 x sqrt(0.00876) x sin 3.9 = 1.72 deg and
  270 x sqrt(0.00918) x sin 3.9 = 1.76 deg. This and the next two bullets are the tested water rules; water-ice.md
  repeats them for water jobs.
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
  (CORRECTED by the next bullet, 2026-12-12: "the three -color tags" given as CLI options do not survive a -vf /
  -filter_complex chain; set them with setparams INSIDE the chain. The matrix part of this bullet stands.)
- TESTED 2026-12-12 (ffmpeg 9.1): after a -vf/-filter_complex chain, the CLI options -color_primaries/-color_trc are
  overridden by the frames' own (unset) properties: every Long #1 chunk came out tv,bt709,unknown,unknown (only the
  matrix tagged by scale=out_color_matrix). Fix inside the chain: `...,format=yuv420p,setparams=color_primaries=bt709:
  color_trc=bt709:colorspace=bt709:range=tv`; on an existing file without re-encoding: `-c copy -bsf:v
  h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1`. Never concat (stream copy)
  chunks whose tags differ: the MP4 keeps one SPS. Decoding stays right meanwhile (matrix + range are what decode uses).
  `scripts/av_check.py VIDEO` reads the colour tags, frame size, audio stream, loudness and true peak of the encoded file and, with --cambi, the banding after a YouTube-like encode: run it on every final before upload. ffprobe prints the tags in the stream's own order (pix_fmt, color_range, color_space, color_transfer, color_primaries), so 'yuv420p,tv,bt709,unknown,unknown' means transfer and primaries are missing (re-tested 2026-12-12 on ffmpeg 9.1: CLI colour options after a -vf chain gave exactly that; setparams at the end of the chain gave bt709 three times).
- TESTED 2026-12-12: chunks of a long video that were encoded with command-line colour options carry
  `yuv420p,tv,bt709,unknown,unknown`. The two missing tags can be written without re-encoding (the h264_metadata
  bitstream filter: labels only, right when the pixels already are BT.709); do it before the final assembly, and
  do not join chunks whose tags differ by stream copy. Commands: references/commands.md, "Fix an existing file".
- Re-encoding a chunk (a brightness step where a fixed chunk meets an old one in the dark): decode AND encode with
  scale flags=accurate_rnd+full_chroma_int. TESTED 2026-12-12, the full record is in references/long-video.md 3r++:
  without the flags each yuv->rgb->yuv trip darkened Y by 1.27 levels; with them 0.02 levels, PSNR Y 51.2 dB.
- Where the other pieces of an encode line live (no single tested command is recorded in this skill): matrix and
  tags = the two bullets above; scale flags = the bullet above; long-video chunks are 5-s H.264 at crf 15
  (long-video.md 3r); dark skies = held grain, judged with CAMBI after the test encode (references/lookdev-night.md
  3t, scripts/held_grain.py, av_check.py --cambi); loudness = references/sound-voice.md 3c (scripts/loudnorm.py).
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
  (210 = under a TWO-line block that reaches 165 px; under a one-line clock at 90-140 px the top is >= 190, 3l.
  The whole layout is stated once in 3a+.)
  (2) a queue script wrote Blender logs to a RELATIVE path inside a subshell that had cd'd into the scene folder:
  the redirect failed before Blender started, so 4 of 7 skies rendered nothing while the log said only 'FAIL'.
  Use absolute paths for every output and log once a script cds; never edit a bash script while it runs (bash
  reads it as it goes): fix a copy and swap it in when the run ends.
- scripts/frame_critic.py: values/colour rules as PASS/WARN/FAIL with a 3-panel sheet (frame | notan | contrast heat).
  Its rule ids and thresholds: references/values-color.md, "Rule table".
  scripts/glitter_measure.py: sun-glitter width on a water plate vs Cox-Munk.
  scripts/av_check.py: tags, size, audio, loudness, true peak and (--cambi) banding of the encoded file.

## 3l. Pipeline lessons (2026-12-10, a full disk and a black-hole Short)
- TESTED: three heavy numpy jobs at once on 8 GB RAM grew the pagefile until C: was full; two renders died ("No
  space left", MemoryError). Run at most two heavy jobs; check free RAM and disk before the second.
- TESTED (three long renders, 2026-12-04, 12-05, 12-07): a laptop that idles into Modern Standby (S0) stops
  background jobs. The renders froze for 10 h, 6 h and 10 h, and one frame "took" 37,237 s. An app-level
  keep-awake alone lapsed overnight. Start `scripts/hold_awake.ps1 -WaitPid <pid>` together with every long job,
  every time (a per-process request that ends with the job; no setting is changed). No standby event since it
  runs with every job (System log read 2026-12-12). A timing that looks absurd: list Kernel-Power events 506 / 507
  (references/commands.md, "Keep the laptop awake").
- TESTED: comp frames as JPEG q97 4:4:4 are ~0.65 MB vs ~1.7 MB PNG at 1080x1920 and look the same after the
  finish's grain; write to a .tmp and rename, so a crash never leaves a half frame.
  Stage: these are the comp's display frames (already tone-mapped, 8-bit) on their way to the encoder; as the
  line above says, the finish's grain still lies on top of them. Renders and plates still go INTO the finish as
  float (EXR / .npy or in memory), see the two stages in 3d.
- TESTED (black hole, Schwarzschild ray tracer): the crowded myth is "your friend freezes at the horizon forever".
  The true view: the direct image slips just inside the shadow edge (~9 deg of a 14.3 deg shadow), reddens and
  fades by e every ~20 s of flux; a second image (light round the far side) appears ~3 min older on their watch,
  bluer at first, outshines the first for minutes, then fades too. "You'll see them twice" is new AND correct.
- TESTED: an on-screen clock lives at 90-140 px from the top (1080 wide); captions start at >= 190 px; keep the
  subject between 0.2 and 0.65 of the height. Fade labels with the light they label (alpha from log flux).
  Scope: 0.2 (0.2 x 1920 = 384 px) is the top limit used in this layout, a clock plus captions above the subject;
  the general box is y 0.15-0.65 (288-1248 px, 3a+). The line gives no reason for 0.2; our reading: with a caption
  that starts at 190 px the subject has to start below the caption block. ">= 190" is under a ONE-line clock; under
  a two-line info block that reaches 165 px it is >= 210 (3d). The whole layout is stated once in 3a+.
- TESTED (Tanis seiche, 2026-12-12): resize DATA plates (distance, class masks, ids) with NEAREST, never Lanczos or
  bilinear. Interpolation blended a 3 m stem's distance with the 200 m bar behind it, the stem's world height fell
  under the rising water and every thin plant got a bright dotted "flooded" outline (Lanczos ringing also speckled
  the river). Only colour plates are filtered. Check a still of the END state (all effects on) at 1080 px, zoomed on
  thin foreground objects, before rendering frames.
  (This corrects the older option "or resize masks bilinear" of references/lookdev-night.md 3o, 2026-12-11.)
- Pointers to pipeline lessons that sit in case files: comp speed (compute trails, glows and dust only inside a
  bounding box; map_coordinates instead of np.roll against a seam) = references/lookdev-skies.md 3j; the black-hole
  double image above is also a fact lesson, references/facts.md 6 points back to it.
