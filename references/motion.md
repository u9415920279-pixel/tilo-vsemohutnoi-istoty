# Camera motion and shake

Read when: anything moves: camera shake, pans and pushes, easing and keyframes in Blender, motion blur, 24 fps judder on phones (3u), time-lapse speed of clouds and plumes, flow maps (3v), a walking figure.
Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 7 of 24 confirmed as written, 11 corrected - the corrected wording is used here - 6 left marked unverifiable). "(to test)" = not yet tried in our own pipeline. When a rule here was later tested in our own work, its line carries a pointer to the topic file that holds the tested version; the tested version wins.
Ids such as R8, T1 or "Recipe B" are ids of the original study note (a project file, not bundled). The checks that scripts/frame_critic.py really runs are listed in references/values-color.md, "Rule table".
Tested sections at the end of this file (ids kept from SKILL.md v0.30.0, so a bare "section 3u" anywhere in this skill means the section here):
- 3u. 24 fps on phone screens: judder and safe motion speeds (study 10, 2026-12-12)
- 3v. Making still volumes move honestly: the time-rate test, flow maps, cloud decks (study 11, 2026-12-12)

STUDIED + checked against primary sources (2026-12-09):
- Shake is a rotation: px per deg = f/36 x 1920 x pi/180 = 22.3 / 46.5 / 79 at 24/50/85 mm (x1.33 for 2560 wide); a 2 mm translation at 100 m = 0.03 px [own calc]
- Shake profiles from real captures at 24 fps: tripod-like 0.05-0.10 deg rms; handheld still 0.13-0.35 deg rms, 0.2-0.4 deg/s, 74-100 % of power below 0.5 Hz; walk 0.3-0.8 deg rms with stride band 0.5-1.5 Hz; run 1.3-2.2 deg rms [Camera Shakify CC0 data]
- Human handheld/walk keeps <=3 % of shake power above 3 Hz (run 2-7 %); sine-product shakes above 12 Hz alias at 24 fps into jitter. Use band-limited noise; impacts at 2-6 Hz [Shakify data, own calc]
- Pan/tilt <= one image width per 7 s at 24 fps / 180 deg (rule of thumb, any lens): Short 154 px/s = 6.4 px/frame = 6.5 / 3.3 / 1.9 deg/s at 24/50/85 mm; long video 15 px/frame [RED red-101] (15 fits a 2560-wide frame, our arithmetic: 2560 / 7 / 24 = 15.2; a 1920-wide frame gives 1920 / 7 / 24 = 11.4. TESTED limits SOFT and HARD and the script that measures them: 3u below, which also reasons that the limit holds for motion in any direction)
- Phones refresh at 60 Hz (uneven 3:2 cadence for 24 fps): simulated 2026-12-12 (60 Hz: 1.2 v peak error, 21 % of it a 12 Hz stutter; 90 Hz: 13 %; 120 Hz: even) and 11 of our Shorts measured with scripts/motion_judder.py; rules in section 3u below (references/motion.md 3u). A real phone A/B is still to do
- Dolly D toward a layer at d scales it by d/(d-D); frame-edge shift ~960 x D/d px, so layers nearer than ~960 x D need their own scale; beyond that a push is a zoom [own calc]
- Blender AUTO_CLAMPED handles between holds = 0.390 of the interval (1/2.5614): peak speed 1.64x, 13.8 % done at 25 % time; fcurve.auto_smoothing='CONT_ACCEL' gives 1/3 = smoothstep (1.50x) [Blender 5.3 source curve.cc]
- SINE/CUBIC/QUINT/EXPO keys default to easing 'AUTO' = ease-in only (end at full speed), BACK 'AUTO' = ease-out. Set 'EASE_IN_OUT' explicitly; in-out peaks are 1.57 / 3 / 5 / 6.9x, so cameras use BEZIER or SINE in-out only [Blender 5.3 source fcurve.cc]
- keyframe_points.insert() and .add() give BEZIER + AUTO_CLAMPED and ignore user prefs; insert() sets back 1.70158 (= 10 % BACK overshoot), amplitude 0.8, period 4.1; add() leaves them 0 [Blender 5.3 source]
- Overshoot maths: zeta 0.7 -> 4.6 %, 0.8 -> 1.5 %; BACK s=1.0 -> 3.7 %; critically damped spring halflife 0.2 s -> 95 % in 0.68 s. Use no overshoot on tripod moves; 2-5 % on handheld/drone stops is taste (to test) [own calc]
- Noise F-modifier: blend_type 'REPLACE' is zero-mean; 'ADD' adds +0.5 x strength. Use NON-integer phases: depth 0 then averages rms 0.155 x strength at ~0.36 cycles per `scale` frames (integer phase: 0.128 and 0.54). Measure each curve with fc.evaluate and rescale (to test) [Blender 5.3 fmodifier.cc, noise.cc]
- Shake rig: delta_rotation_euler turns about the PARENT axes. Put the move on a parent Empty; camera child at rotation (90,0,0); shake on its delta_rotation_euler: X pitch, Z yaw, Y roll [Blender 5.3 object.cc]
- Motion blur: render.motion_blur_shutter is in frames (0.5 = 180 deg), position 'CENTER'; blur = 0.5 x px/frame, so skip below 24 px/s. Object blur off does not stop camera-motion blur. In-render cost on our CPU (to test) [Manual 5.3]
- Vector Blur fallback: inputs Image, Speed, Depth (id 'Z'), Samples (32), Shutter (0.5) are sockets in 5.x; the Vector pass is unavailable while render motion blur is on [Blender 5.3 source, Manual]
- 2.5D sub-frame blur: average K = ceil(blur)+1 sub-frames in LINEAR light (never on 8-bit sRGB values) [own calc]
- Skin-modifier figures: disable deformation blur (object.cycles.use_deform_motion False) or build rigid limb pieces parented to bones [Manual 5.3 Object Motion Blur]
- Time-lapse sky: real stars move 15.04 deg/h x cos(dec) (<=0.09 px/s at 24 mm), so any visible star motion means time-lapse. 10/20/30 s intervals = 1/2/3 deg/s x cos(dec) on screen; streak = 0.75-0.9 of each star's per-frame motion, arcs about the pole; ground locked [own calc]
- Tiny figure: 1 px = 4.6 / 3.0 / 1.8 cm at 2 / 3 / 5 % of a 1920 frame. Steps, arm swing and head pitch read; bob and weight shift are 1-3 px; whether sub-pixel motion survives compression (to test) [own calc]
- Walk: ~118 steps/min at ~1.3 m/s = 12 frames/step at 24 fps, step ~0.38-0.41 h; keys contact 0, down 3, passing 6, up 9; shoulder swing ~20-40 deg total; a planted foot drifting >1 px reads as skating [gait literature, own calc]
- Head-turn timing: 7 inbetweens between extremes = 'tries to get a better look', 6 = sees something inviting, 9 = appraising; on twos 7 inbetweens = 16 frames (0.67 s); use 0.7-1.2 s for awe [Lasseter 1987]
- Anticipation: a fast action needs anticipation long enough to read; slow actions need little [Lasseter 1987]
- Secondary motion: screen speed = f_px x v / d. Cumulus at 10 m/s, 3 km away = 4 px/s at 24 mm (static in real time); snow falls 0.5-1.5 m/s [own calc] (4 px/s = 1280 x 10 / 3000 with f_px = 1280; in a time-lapse multiply by the rate: the time-rate test, TESTED in 3v below, where f_px is worked out)

## Also found by the sceptic (not in the first note)
- delta_rotation_euler is applied in PARENT space (object.cc: mat = drot x rot): without a rig Empty plus a camera child at (90,0,0), the shake axes mix pitch and roll whenever the camera has yaw.
- Noise F-modifier statistics depend on whether phase is an integer. The default 1.0 and the recipe's integer phases give rms 0.128 and a 50 % higher frequency than the note's calibration, and per-curve rms varies 0.13-0.19, so every curve must be measured with fc.evaluate and rescaled.
- Sub-frame averaging (2.5D motion blur) and any blur or streak must be done in linear light. The pipeline reads 8-bit sRGB PNGs, and averaging display values dims highlights, star streaks and bloom sources. Use 16-bit or EXR, or decode to linear first. (History: "the pipeline reads 8-bit sRGB PNGs" was the state on 2026-12-09; renders and plates now go into the finish as float, EXR / .npy or in memory, references/camera-finish.md 3d. "16-bit" must not mean a PNG opened by PIL: that comes back 8-bit, same section.)
- Phones mostly refresh at 60 Hz, so 24 fps plays with an uneven 3:2 cadence (2-3-2-3 refreshes). Pans can judder below the RED 7-second limit, which assumes 24 Hz projection; test pan speeds on the phone. (TESTED by simulation and by measuring 11 Shorts, 2026-12-12: section 3u below; the real phone A/B is still to do.)
- Easing 'AUTO' on SINE/CUBIC/QUINT/EXPO is ease-IN only (and BACK is ease-OUT): a one-sided curve that ends at full speed. Any non-BEZIER camera key needs easing='EASE_IN_OUT' set explicitly.

## Exercises (pass or fail from one picture)
- X1 Look-up beat at 4% height: Onion-skin of every 4th frame: feet gap >= 0.3 h at contacts, no planted foot drifting > 1 px, reaction starts 5-8 frames after the event, head pitch change >= 35 deg visible as chin/throat line in lost profile, visible overshoot then settle
- X2 Push with settle: Speed curve is one smooth bell, peak/average 1.3-1.7, no kink, overshoot 2-5% settling within 0.8 s, interpolation BEZIER/SINE only
- X3 Shake fingerprint: 5-s yaw trace + band bars: rms 0.2-0.3 deg, >= 85% power below 1.5 Hz, nothing above 6 Hz, frame-to-frame step <= 0.6 px at 24 mm
- X4 Time-lapse night frame: Concentric arcs around the celestial pole at altitude = latitude, streak length 0.75-0.9 of per-frame motion (20 s interval -> 1.4-1.7 px at 24 mm), ground sharp, only the brightest star clips

## Blender 5.3.0 API checks (run in Blender, factory startup, 2026-12-09)
- TRUE: ActionChannelbagFCurves.ensure(data_path, index, group_name) exists for slotted actions
- TRUE: Action has slots and layers; the legacy Action.fcurves was removed in 5.0
- TRUE: AnimData.action_slot exists for explicit slot assignment
- TRUE: Action.fcurve_ensure_for_datablock exists
- TRUE: FCurve.auto_smoothing offers CONT_ACCEL (1/3 handles = smoothstep)
- TRUE: FModifierNoise.blend_type has REPLACE and ADD
- TRUE: FModifierNoise has scale/strength/phase/offset/depth and the 4.2+ lacunarity/roughness
- TRUE: FModifier.influence exists and only applies when use_influence is True
- TRUE: Keyframe has back/amplitude/period/easing/interpolation/handle types
- TRUE: Handle type AUTO_CLAMPED, easing EASE_IN_OUT and interpolation BACK exist
- TRUE: Motion blur settings live on RenderSettings with position CENTER
- TRUE: object.cycles.use_motion_blur / use_deform_motion / motion_steps exist
- TRUE: scene.cycles.rolling_shutter_type exists with NONE
- TRUE: ViewLayer.use_pass_vector exists (needed by Vector Blur; disabled while motion blur is on)
- TRUE: In 5.x Vector Blur settings are input sockets (Samples, Shutter), not node properties

# Tested on our own renders (moved from SKILL.md v0.30.0)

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
- pipeline/tools/motion_judder.py (project file, not bundled) (copy: scripts/motion_judder.py; phase correlation, whole frame + 4x6 blocks, p90,
  stretches >= 0.5 s) read a synthetic 8 px/frame pan as 8.0. Limits in frame-width terms: SOFT = width/(7 x fps)
  (6.4 px/fr on a 1080-wide Short, 11.4 on 1920), HARD = 2.5 x SOFT (16 px/fr = 4.7 deg/s on a phone at 30 cm).
  Any direction (our own reasoning from that angular definition, not a separate test; the docstring of
  scripts/motion_judder.py says the same): HARD is an angular speed,
  4.7 deg/s, written in pixels, so the same SOFT and HARD hold for motion in any direction. A vertical drift in a
  9:16 frame is judged against the same 6.4 and 16 px/fr; the frame HEIGHT (1920) does not enter. The script takes
  the length of the motion vector.
- 11 of our Shorts: tripod timelapses (black hole near the Sun, Tanis) never pass HARD; the risky shots are a fast
  zoom into a star field (SN 1054: sharp stars jump 15-80 px/fr for 2.6 s), a star field turning ~16 px/fr (Pluto
  end) and old flights (dust devil 58-78 px/fr for 12 s, comet 20-49 px/fr).
Rules:
- Keep sustained motion (>= 0.5 s) under SOFT; flashes, cuts and whips do not count.
  SOFT is the TARGET for sustained motion; HARD is where a fix is REQUIRED. Between them (WARN) look at the stretch
  at phone size, and shorten or slow it if it is the subject.
- Above HARD pick one: slow it / spread it over more time; draw point sources (stars) as streaks along the motion
  (blur = 0.5 x px/frame at 180 deg) so a still eye sees a line, not a stepping dot (our reasoning, to test on a
  phone); or make that Short at 30 fps (comp-only cost, our plates are stills; a camera that moves in Blender renders
  every frame, so there 30 fps costs 25 % more render time, and the tested encode block's -framerate 24 becomes 30).
- What 30 fps buys (from the numbers above, not a new test): an even cadence on 60, 90 and 120 Hz screens, so the
  12 Hz stutter (60 Hz) and the 6 Hz beat (90 Hz) go, and each step is 0.8x as long (24 / 30). The px-per-second
  limit itself does not rise: SOFT = width / 7 px per second at any frame rate (1080 / 7 = 154 px/s = 6.4 px/fr at
  24 fps = 5.1 px/fr at 30 fps). So 30 fps cures the cadence, not a move that is many times too fast: slow that one.
- Do not relax the rule because the phone screen is small: phones are brighter than cinema.
- Run motion_judder.py on every final next to the eyes check; CHECK = a HARD stretch exists, fix it (earlier wording:
  "look at it"). Verdicts of scripts/motion_judder.py: PASS = no stretch >= 0.5 s above SOFT, nothing to do; WARN = a
  stretch above SOFT but under HARD (SOFT is the target for sustained motion; look at it at phone size); CHECK = a
  stretch above HARD, must fix (slow it, streak point sources, or 30 fps).
- Not in this skill yet: a procedure for the real phone A/B (see the STUDIED list above: "still to do").
Notes: learning/2026-12-12-judder-24fps.md (project file, not bundled; the same holds for the learning/ note named in 3v).

## 3v. Making still volumes move honestly: the time-rate test, flow maps, cloud decks (study 11, 2026-12-12)
STUDIED: flow maps (Vlachos, Portal 2, SIGGRAPH 2010, via Catlike Coding): slide a texture along a 2D flow field for
one period, restart with a jump (<= 0.25) while its weight 1 - |1 - 2p| is 0, a second phase half a period later,
per-pixel phase offsets from low-frequency noise. Variance-preserving blend (Heitz & Neyret 2018).
TESTED (scripts/flowmap.py, numpy; eyes + motion_judder on every probe):
- Time-rate test first: apparent motion = v / d x rate / fps x f_px. < ~0.2 px/frame reads still; 0.2 .. SOFT
  (3u) = stream it; > ~25 px/frame = steady streaks in a long exposure (draw static) or boiling in a short one (avoid).
  This holds for a cloud deck or any volume, not only for point sources: draw the deck static with soft streaks
  along the motion (the long-exposure look); the streak remedy of 3u names stars, this one covers volumes.
  Enceladus grains (~100 m/s at ~600 m) [the ~100 m/s is the speed assumed in this example; references/volumes.md gives a mean of ~35 m/s and an escape speed of 235-239 m/s, so put in the speed of the grains you show: 35 m/s is 9 x 35 / 100 = 3.2 px/frame in real time] are 9 px/frame even in real time and 400+ at our 46-670x: frozen plumes are
  the honest picture; get the change from light, cuts, counters. Mars twilight clouds (65 km, 38 m/s) at 53x: 0.3
  px/frame measured on 1920 (eyes: no visible change in 3 s); at 170x (dusk compressed to 8 s): 0.9 px/frame, eyes:
  first change 0.75 s, never still > 2 s.
  Scope of the ~0.2 floor (MEASURED, that Mars probe): a soft cloud texture still read as still at 0.3 px/frame and
  as moving at 0.9, so between ~0.2 and ~0.9 check with eyes, and aim for >= ~0.9 when the motion must be seen.
  A moving camera (geometry only, not tested in a render): v = the camera's speed across the line of sight
  relative to that layer, d = the distance to it; work out the nearest visible layer (it moves fastest) and the
  far layer separately. When the limits disagree (our reading of two tests, not tested together): SOFT/HARD (3u)
  hold for anything the eye follows; a time-lapse texture first obeys the ~1/4 feature size per frame and the
  ~x500 clock cap below, and the on-screen counter carries the real rate.
  Where f_px comes from: f_px = lens / sensor width x the LONGER frame side in px (sensor 36 mm, sensor_fit AUTO;
  rule in references/values-color.md). On a 1920-long frame (a 1080x1920 Short or a 1920x1080 long video):
  24 mm -> 24 / 36 x 1920 = 1280; 35 mm -> 35 / 36 x 1920 = 1867; 50 mm -> 50 / 36 x 1920 = 2667;
  85 mm -> 85 / 36 x 1920 = 4533. x 1.333 on a 2560-long frame (2560 / 1920). v in m/s, d in m, rate = the
  time-lapse factor (1 in real time). Check with the Enceladus line above: 100 / 600 x 1 / 24 x 1280 = 8.9 px/frame.
  Between SOFT and ~25 px/frame this test names no action of its own. The limits of 3u apply to it as to any
  sustained motion (WARN above SOFT, fix above HARD), and the tested way to slow a texture is its own capped clock
  (next paragraph). No probe of ours covers that band for a volume.
  Fast time-lapse textures (a cloud deck at x20,000, tested at x30,000): a texture may move at most ~1/4 of its
  feature size per frame; give the clouds their own clock capped at ~x500 and let the on-screen counter carry the
  real rate. TESTED 12-11, the full record is in references/long-video.md 3r (CORRECTED block). The STUDIED advice
  just above it there, a 180-deg shutter at x20,000, is superseded by that test: with the shutter the deck smeared
  into an even haze, without it, it strobed.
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
