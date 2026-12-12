# 2.5D parallax and plate compositing

Read when: a shot built from plates: pan, zoom or slide from one still, card layers and disocclusion, camera projection, light-group relighting, eclipse dimming factors from one plate, shadow catcher, multilayer EXR, overscan.
Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 14 of 23 confirmed as written, 8 corrected - the corrected wording is used here - 1 left marked unverifiable). "(to test)" = not yet tried in our own pipeline. When a rule here was later tested in our own work, its line carries a pointer to the topic file that holds the tested version; the tested version wins.
Ids such as R8, T1 or "Recipe B" are ids of the original study note (a project file, not bundled). The checks that scripts/frame_critic.py really runs are listed in references/values-color.md, "Rule table".
In this file: R18 (exercise E4) is, by its content, the "Real drift" bullet; Recipe B (compositor setup) and Recipe E (numpy splat) exist only in the original study note.

STUDIED + checked against primary sources (2026-12-09):
- Pan/tilt from one still = warp by H = K R K^-1, exact, no depth needed. A 2D shift errs at the corners by 9+15 px at 2 deg and 62+93 px at 10 deg (x+y, Short, f_px 1280). Overscan for 5/10 deg: +137/+287 px on the leading side AND +41/+93 px top and bottom [Hartley-Zisserman; own calc]
- Zoom = exact 2D scale; render at final size x max zoom. A dolly that grows a 10 m layer 3 % moves 0.29 m and grows a 1 km layer 0.03 % [H-Z; own calc]
- Slide parallax = f_px T / Z, with Z = depth along the optical axis. T 0.3 m: 51 px at 7.5 m, 19 px at 20 m, 3.8 px at 100 m, 0.4 px at 1 km: everything past ~1 km is one layer [own calc]
- Horizon 80 % down (1.7 m camera, 24 mm, tilted): ground starts 7.6 m away, so a 0.3 m slide reveals ~62 px at the bottom edge (~68 px with shift_y). At 90 % down: 16 m, ~29 px [own calc]
- Fronto cards go evenly in 1/Z. Cards needed = disparity range / (2 x tolerance): 26 cards for ground from 7.5 m at T 0.3 m and 1 px, so model the ground as one tilted plane (exact if flat) [Srinivasan CVPR 2019; H-Z]
- Ground-plane relief error: a 0.5 m rock at 20 m is off 5.7 px, a 1 m rock 11 px (T 0.3 m). Put an object on its own card only if f_px T r / Z^2 <= 1 px [own calc]
- Disocclusion strip = f_px T (1/Z_near - 1/Z_behind): 32 px for a 12 m rock against sky, 19 px against ground at 30 m. Best fill: a clean plate rendered with the near objects visible_camera = False (they still cast shadows) [Mark 1997; Blender manual]
- numpy splat: never rely on repeated-index assignment order (undefined). lexsort by (target, depth) and write each target once [NumPy docs]
- Camera-projection texel stretch ~ (d1/d2)^2 (h2/h1): dolly 2 m toward ground at 20 m = 1.23x; crane +0.5 m = 1.29x. Keep <= ~1.25x, or render the plate at higher resolution (to test) [own derivation]
- UV Project: perspective swims on low-poly faces and vertices behind the projector are mis-mapped, so subdivide. aspect_x/y (min 1) and scale act only for camera projectors; portrait: aspect_y = 1920/1080 [Blender 5.3 manual + source]
- Light groups: scaling Combined_<group> by (r,g,b) = re-render with that light's colour and strength, ONLY if Clamp Indirect = 0 (default 10 breaks it) and Clamp Direct = 0, every emitter incl. world is in a group, and nothing moves or resizes. Equal in expectation; noise differs [Blender manual; Cycles properties.py] (The same two clamps at 0 hold for any plates that are summed, relit, scaled or cross-faded: references/blender.md 3. "Clamp indirect ~4" in references/render-eng.md is only for a final beauty frame used as it is.)
- Light-group passes are NOT denoised (PassMode::NOISY). Turn on denoising_store_passes and denoise each Combined_<group> with the Denoise node (Image, Albedo, Normal; HDR/Prefilter/Quality are sockets) [Cycles sync.cpp; denoise node source]
- 5.3 compositor = effects stack: scene.compositing_node_group is deprecated (removal planned in 6.0). Use scene.compositor_effects.new(name).node_group; the default tree has no Render Layers node (to test) [5.3 release notes; API] Complete rule: `eff = scene.compositor_effects.new(name); eff.node_group = tree; eff.enable_for_render = True`; enable_for_render defaults to False, and then the File Output never runs at render time (references/volumes.md: rule, sceptic note and API check; also references/blender.md 3 "5.x API").
- Not from light groups: moving or resizing lights (penumbra = distance x angle: 9 mm per metre under the 0.53 deg Sun, 0.35 m under a 20 deg giant), Sky Texture elevation/turbidity. Render one plate per state [own calc]
- Eclipse from one plate (limb-darkened, Moon/Sun 1.03), Sun-group factor: mag 0.5 0.60, 0.8 0.21, 0.9 0.089 (3.5 stops), 0.95 0.038, 0.98 0.011, 0.99 0.0044 (7.8 stops). The crescent turns warmer (B/R 0.87 at 0.9, 0.72 at 0.99). Scale the sky group too [NASA magnitude def.; own integration]
- Relight in float EXR before any 8-bit step: factors down to 0.002 band in 8-bit PNG [IEEE half: 0.049 % error] (Stage: renders and plates go into the finish as float, EXR / .npy - TESTED, references/camera-finish.md 3d; only the finished comp frames go to the encoder as JPEG q97, references/camera-finish.md 3l.)
- Overscan keeping f_px: sensor_width = 36 mm x new long side / old long side (AUTO fit uses the long side) [Blender API] Lens shift uses the same long side (TESTED, see references/long-video.md 3r: cam.shift is in units of the LONGER frame side, height for 9:16, WIDTH for 16:9; a comp that projects with shift * sensor_h is right for portrait only; px per radian = focal / 36 x the LONG side).
- Real drift = f_px v / Z: a cloud 20 km away at 15 m/s moves ~1 px/s (29 px per Short), but a 2 km-high cloud 3 km away moves ~6 px/s. Faster reads as time-lapse [own calc] (TESTED form with a time rate, see references/motion.md 3v: apparent motion = v / d x rate / fps x f_px; < ~0.2 px/frame reads still; Mars twilight clouds, 65 km, 38 m/s, at 53x: 0.3 px/frame measured on 1920. Judder limits for faster motion: references/motion.md 3u.)
- Heat shimmer at 24 mm is sub-pixel: sigma^2 = 1.09 Cn^2 L D^-1/3 (spherical wave) gives 0.03-0.3 px. Visible shimmer needs >= ~100 mm or a lava/boiling band [turbulence optics]
- Twinkle only under air. It grows with airmass (5.6 at 10 deg altitude): ~X^0.9 for an eye-sized pupil vs X^1.5-1.75 for telescopes; set the amplitude by eye (to test) [Osborn 2015]
- Multilayer EXR channels are stored alphabetically: read by name, split at the last '.'. Light groups are Combined_<group> [OpenEXR file layout; Cycles engine.py]
- Moving element over a still plate: plate ground is_shadow_catcher + use_pass_shadow_catcher (exact indirect only with the pass on). Comp = plate x ShadowCatcher, then Combined over. Depth, Position and Index passes are not anti-aliased [Blender 5.3 manual]
- Water loop crossfade: out = m + ((1-w)(A-m) + w(B-m))/sqrt(w^2+(1-w)^2) keeps the variance of noise-like ripples; check glints [Heitz-Neyret 2018]

## Also found by the sceptic (not in the first note)
- Blender 5.3 version drift: the compositor is now an effects stack (release notes, commit a45205780d). Scene.compositing_node_group is deprecated (removal planned in 6.0); use scene.compositor_effects.new(name).node_group. The default 5.3 tree is Group Input -> Group Output with no Render Layers node. The File Output default name is now {blend_name}. Recipe B and the skill's '5.x API: scene.compositing_node_group' line are dated. (History: that skill line is now references/blender.md 3 "5.x API" and has since been extended with the effects-stack rule. Missing from this note: the effect's enable_for_render defaults to False and must be set True, or the File Output never runs at render time - references/volumes.md.)
- Eclipse relighting: the sky/world light group is scattered sunlight and must be scaled by the same uneclipsed-flux factor as the Sun group (until near totality). Otherwise the sky stays daylit while the ground goes dark.
- Pan homography needs vertical overscan too: keystone at the leading edge is +15/+41/+93 px top and bottom for 2/5/10 deg (Short). Without it the frame corners show the plate edge.
- Recipe E splat depends on undefined NumPy behaviour (repeated-index assignment order). Use an explicit lexsort/first-per-target z-resolve.
- Light-group factors down to 0.0017 (9 stops) and any relighting must be applied to float EXR plates before the 8-bit PNG finishing step. The current finisher reads 8-bit PNG, which would band and clip the relit result (history: the finisher now reads float, camera-finish 3d). Also, disparity and reveal use depth along the optical axis, not ground distance (bottom-edge reveal ~62 px, not 51 px, at T 0.3 m).

## Exercises (pass or fail from one picture)
- E1 Eclipse from one plate: 5-frame strip: frame at magnitude 0.9 is <= 3.6 stops darker than frame 1 and warmer (sunlit sand B/R <= 0.9x frame 1); sky not black before 0.99; every shadow edge on the same pixel in all frames; no frame noisier than another beyond grain
- E2 Skyline pan: horizon straight within 1 px in every frame; verticals at the frame edges converge like a real camera (no shear); no edge reveal; end-of-pan sharpness equals the start
- E3 Push past a sea stack: at 100% crop no smear or stretched streak wider than 2 px along any depth edge; near/far shift ratio matches f_px*T/Z within 10%
- E4 Living still: every frame differs from the previous in >= 3 separate regions; nothing moves faster than its physical px/s (R18); cloud shadows move with the wind, projected along the sun

## Blender 5.3.0 API checks (run in Blender, factory startup, 2026-12-09)
- TRUE: View layers hold light groups; Lightgroups.add(name=) creates one
- TRUE: Objects and the World have a string lightgroup property
- TRUE: Default Clamp Indirect is 10 and Clamp Direct is 0, so the indirect clamp must be set to 0 for exact relighting
- TRUE: view_layer.cycles has denoising_store_passes and use_pass_shadow_catcher
- TRUE: 5.3 has the compositor effects stack; scene.compositing_node_group still exists but is deprecated
- TRUE: ImageFormatSettings.media_type accepts MULTI_LAYER_IMAGE
- TRUE: file_format still has the OPEN_EXR_MULTILAYER identifier
- TRUE: File Output node uses directory, file_name, format and file_output_items (5.x API)
- TRUE: Denoise node options HDR/Prefilter/Quality are input sockets, not node properties
- TRUE: UV Project aspect has a minimum of 1 and at most 10 projectors
- TRUE: Cryptomatte levels range 2-16
- TRUE: Data pass toggles keep their RNA names in 5.3 (Z pass still use_pass_z although the UI says Depth)
- TRUE: Camera.sensor_fit has AUTO (fit to the longer image side)
- TRUE: Layer collection and object holdout/indirect/shadow-catcher/visibility flags exist
- TRUE: AOV.type is COLOR or VALUE; the AOV Output shader node uses aov_name
