# Camera motion and shake

Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 7 of 24 confirmed as written, 11 corrected - the corrected wording is used here - 6 left marked unverifiable). "(to test)" = not yet tried in our own pipeline; rules that worked in our renders move to SKILL.md section 3d as TESTED.

STUDIED + checked against primary sources (2026-12-09):
- Shake is a rotation: px per deg = f/36 x 1920 x pi/180 = 22.3 / 46.5 / 79 at 24/50/85 mm (x1.33 for 2560 wide); a 2 mm translation at 100 m = 0.03 px [own calc]
- Shake profiles from real captures at 24 fps: tripod-like 0.05-0.10 deg rms; handheld still 0.13-0.35 deg rms, 0.2-0.4 deg/s, 74-100 % of power below 0.5 Hz; walk 0.3-0.8 deg rms with stride band 0.5-1.5 Hz; run 1.3-2.2 deg rms [Camera Shakify CC0 data]
- Human handheld/walk keeps <=3 % of shake power above 3 Hz (run 2-7 %); sine-product shakes above 12 Hz alias at 24 fps into jitter. Use band-limited noise; impacts at 2-6 Hz [Shakify data, own calc]
- Pan/tilt <= one image width per 7 s at 24 fps / 180 deg (rule of thumb, any lens): Short 154 px/s = 6.4 px/frame = 6.5 / 3.3 / 1.9 deg/s at 24/50/85 mm; long video 15 px/frame [RED red-101]
- Phones refresh at 60 Hz (uneven 3:2 cadence for 24 fps): simulated 2026-12-12 (60 Hz: 1.2 v peak error, 21 % of it a 12 Hz stutter; 90 Hz: 13 %; 120 Hz: even) and 11 of our Shorts measured with scripts/motion_judder.py; rules in SKILL.md 3u. A real phone A/B is still to do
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
- Secondary motion: screen speed = f_px x v / d. Cumulus at 10 m/s, 3 km away = 4 px/s at 24 mm (static in real time); snow falls 0.5-1.5 m/s [own calc]

## Also found by the sceptic (not in the first note)
- delta_rotation_euler is applied in PARENT space (object.cc: mat = drot x rot): without a rig Empty plus a camera child at (90,0,0), the shake axes mix pitch and roll whenever the camera has yaw.
- Noise F-modifier statistics depend on whether phase is an integer. The default 1.0 and the recipe's integer phases give rms 0.128 and a 50 % higher frequency than the note's calibration, and per-curve rms varies 0.13-0.19, so every curve must be measured with fc.evaluate and rescaled.
- Sub-frame averaging (2.5D motion blur) and any blur or streak must be done in linear light. The pipeline reads 8-bit sRGB PNGs, and averaging display values dims highlights, star streaks and bloom sources. Use 16-bit or EXR, or decode to linear first.
- Phones mostly refresh at 60 Hz, so 24 fps plays with an uneven 3:2 cadence (2-3-2-3 refreshes). Pans can judder below the RED 7-second limit, which assumes 24 Hz projection; test pan speeds on the phone.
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
