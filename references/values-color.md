# Values and colour: picture structure

Read when: judging a frame's values and colour, running or reading scripts/frame_critic.py (rule table R1-R22), safe areas of a Short and of 16:9, horizon and f_px from the camera, haze by distance, depth of field, a night look.
Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 4 of 22 confirmed as written, 5 corrected - the corrected wording is used here - 13 left marked unverifiable). "(to test)" = not yet tried in our own pipeline. When a rule here was later tested in our own work, its line carries a pointer to the topic file that holds the tested version; the tested version wins.
Ids such as R8, T1 or "Recipe B" are ids of the original study note (a project file, not bundled). The checks that scripts/frame_critic.py really runs are listed in references/values-color.md, "Rule table".

STUDIED + checked against primary sources (2026-12-09):
- Shorts safe box 1080x1920: keep the subject inside x 48-888, y 288-1248; margins top 288, bottom 672, left 48, right 192 px. This is the ads overlay, so it is a conservative bound for organic Shorts [Google Ads video specs, overlay measured]. (y 288-1248 = 0.15-0.65 of the height: 288 / 1920 = 0.15, 1248 / 1920 = 0.65. It is check R17 of the Rule table. The layout of a Short with clock and captions is stated once in references/camera-finish.md 3a+.)
- 16:9 ad-safe area at 1920x1080: x 38-1757, y 39-692, minus top-left 496x183 and top-right (x 1444-1757) x 133 blocks; scale x1.333 for 2560x1440. Organic long video: keep text out of the bottom ~12 % (to test) [Google Ads overlay].
- Horizon from the camera, never by eye: y_h = H/2 + f_px tan(pitch_up), f_px = lens / sensor_width x max(W,H) with sensor_fit AUTO. 24 mm at 1920 px: f_px 1280; horizon at 0.62 H = 10.2 deg up, at 0.85 H = 27.7 deg. Lens shift moves the horizon without tilting verticals; the shift unit and sign need a test render (unit TESTED, see long-video 3r: the shift is in units of the LONGER frame side, height for 9:16, width for 16:9; the sign is not recorded there, still to test) [Blender manual, cameras]. More f_px values (35, 50, 85 mm; 2560-long frames): references/motion.md 3v. Horizon position on a Short: 0.55-0.70 of the height (camera-finish 3a+; R18 of the Rule table).
- Haze in linear light: t = exp(-beta d), pixel = L0 t + L_air (1 - t). beta = 3.912/V for a 2 % visual range, or 3.0/MOR for a weather-report visibility. V = 40 km: dark rock at 0.2/1/3/10 km keeps 98/91/75/38 % of its contrast. Mars beta = tau / 11.1 km (tau 0.3/0.6/1.0 -> V 145/72/43 km). No haze on airless worlds. Mask the sky out of the blend [Koschmieder; WMO CIMO Guide]. (Which V: in this line V is the VISUAL RANGE, the distance where contrast falls to 2 %, so beta = 3.912 / V. A file that writes an e-fold length L, where contrast falls to 1/e, uses beta = 1 / L; the two differ by the factor 3.912: V = 3.912 x L.)
- Mist pass for haze: ViewLayer.use_pass_mist; world.mist_settings start 0, depth = farthest terrain, falloff LINEAR (the default is QUADRATIC). Then d = mist x depth [Blender 5.3 API/manual].
- DOF cannot create an edge hierarchy in wide landscapes. With a 2 px CoC at 1920 px: 24 mm f/8 focused at 30 m blurs infinity by 0.13 px; 24 mm f/2.8 at 5 m by 2.2 px; 85 mm f/2.8 at 30 m by 4.6 px. Soft edges in depth come from haze and the finish; use DOF only for a foreground under 3 m or a long lens [thin lens; Blender DOF defaults f/2.8, 10 m, off].
- Planes of value hold under sky-dominated light (overcast, twilight): mean L* sky > flat ground (normal_z > 0.9) > slopes (0.3-0.9) > uprights (< 0.3). Under direct sun below 45 deg, sun-facing uprights can be lighter than ground; judge by cos(normal, sun). Check with use_pass_normal, which is in world space [Carlson, theory of angles; Blender manual, passes].
- Night look: keep the strong edges and drop texture, with blur sigma = sigma0 (g_strong - g)/g_strong. Shift dark (scotopic) areas toward xy (0.25, 0.25); ten realist night paintings average (0.29, 0.28) +-0.03, which is h_ab ~300 deg, C* 9-13 at L* 20-38. Mesopic weight s = smoothstep of log10 Y over [-2, 0.6] (0.01-4 cd/m2), Y = 0.4468 (1-s) V + s Y. Moonlight is physically redder than sunlight; the blue is perception [Jensen et al. 2000, Night Rendering].
- Saturation budget as a WARN: <= 2 % of pixels above C* 40 and <= 0.5 % above C* 60, with the highest chroma on the subject. 19 of 24 measured masterworks/film frames meet it; saturated sunsets and one-hue grades are deliberate exceptions (to test) [own measure, recounted]. (= R12 of the Rule table.)
- Hue unity: the top-2 30-deg hue bins hold >= 55 % of chroma weight always, and >= 85 % for one-hue mood shots. Build the palette as a gamut mask: 3 subjective primaries at the mask's corners, each premixed in 3-5 values, and paint only inside the mask (to test) [Gurney, gamut masking]. (= R13 of the Rule table. The script now uses these numbers: PASS at >= 55 %, never FAIL, and its line says whether the frame reaches the 85 % of a one-hue mood shot. Its earlier thresholds, PASS 85 % and FAIL under 75 %, contradicted this rule.)
- Frame-critic thresholds taken from reference medians reject masterworks (contrast concentration fails 9 of 24). Validate on references first, then set FAIL at about the reference p10 and WARN at p25 (to test). (State of the script: the Rule table below. Only R13 and R18 were re-set, to the written rules; the p10 / p25 reset of the others is still to test.)

## Rule table (the checks scripts/frame_critic.py runs)
Copied from scripts/frame_critic.py as it is now; change both together. The script reduces the frame so that its longer side is 480 px, 8-bit, works in CIE L*a*b* (C* = chroma), and leaves out the rows given with --caption-band. Each rule prints PASS, WARN or FAIL; "else FAIL" below means anything worse than the WARN column.

| id | what it measures | PASS | WARN (else FAIL) | needs / modes |
|---|---|---|---|---|
| R1 | value range: p99 - p1 of L* | >= 60 L* (fog: >= 30) | >= 45 L* (fog: >= 15) | all modes; prints "refs 75" |
| R2 | value families: L* split into dark / mid / light by a 3-class Otsu threshold; gaps between the group means | light - mid >= 15 and mid - dark >= 10 L* | light - mid >= 10 L* | all modes |
| R3 | masses: pixel shares of those three groups | (a) smallest >= 15 % and largest 40-60 %, or (b) largest >= 74 % and smallest (the accent) <= 6 % | largest >= 38 % | all modes; never equal thirds |
| R4 | contrast concentration: local contrast = standard deviation of L* in a small window; peak / median, and the area at >= half the peak | ratio >= 8 and area <= 5 % (fog: ratio >= 5) | ratio >= 6 and area <= 8 % (fog: ratio >= 3.75) | all modes; prints "refs 10.6" |
| R5 | share of the brightest 0.2 % of pixels (L*) that lies inside the subject box | >= 80 % | >= 50 % | needs --subject; all modes |
| R7 | distance from the sharpest edge to the subject box, as a fraction of the frame | <= 0.10 | <= 0.20 | needs --subject; all modes |
| R12 | saturation budget: share of pixels above C* 40 and above C* 60 | <= 2 % above 40 and <= 0.5 % above 60 | <= 5 % above 40 | all modes |
| R13 | hue unity: among pixels with C* > 8, the share of chroma weight in the best two ADJACENT 30-deg hue bins | >= 55 % | always WARN below 55 % (never FAIL); the line says "reaches" or "below" the 85 % of a one-hue mood shot | all modes; skipped when 20 or fewer pixels have C* > 8; prints "refs 95.5" |
| R17 | subject box inside the Shorts safe area x 48-888 of 1080, y 288-1248 of 1920 (x 0.04-0.82, y 0.15-0.65) | inside | no WARN: outside = FAIL | needs --subject; mode short only |
| R18 | horizon height as a fraction of the frame height | 0.55-0.70 | 0.50-0.75 | needs --horizon; mode short only |
| R22 | median L* of the frame | >= 25 | >= 18 | every mode except night |

- Modes: short = all eleven checks (R5, R7 and R17 only with --subject, R18 only with --horizon). long = no R17, no R18. night = no R17, no R18, no R22; the other thresholds are the same. fog = R1 needs 30 (WARN 15) and R4 needs ratio 5 (WARN 3.75); no R17, no R18.
- Reference medians the script prints or names (24 film / painting frames of the study): value range 75 L* (R1), peak contrast ratio 10.6 with area 5 % (R4), hue unity 95.5 % (R13).
- How the rule lines above map to the table: safe box = R17; horizon = R18; saturation budget = R12; hue unity = R13. R1-R5, R7 and R22 (value range, value families, masses, contrast concentration, the subject owns the extreme, sharpest edge at the subject, median) have no bullet of their own in this file: their numbers live in this table and in the script.
- Other R-ids in the notes (R6, R8, R19, R20, R21 ...) and the T-, C- and Recipe ids are ids of the original study note; no script checks them.
- It is a defect check, not a forecast: across 28 Shorts these numbers did not predict who stayed (references/camera-finish.md 3d). A deliberate one-hue frame, a red-giant sky, fails R12 on purpose: say so in the QA note instead of desaturating it (docstring of the script).
- A WARN is not a defect by itself: R13 below 55 % only reports, and the sceptic's count further down shows that reference frames fail R1, R4 and R12 too.

## Also found by the sceptic (not in the first note)
- 8-bit delivery banding: dark smooth skies (L* < 30, e.g. the Mars dusk) band after YouTube's re-encode. Dither or add grain before 8-bit quantisation, and feed the critic 16-bit frames. (CORRECTED by references/lookdev-night.md 3t: "add grain" as ordinary per-frame grain did not survive the encode, it scored worse on VP9 than dither alone; use grain held 12 frames, rms 2.5 levels, 1.5 px clumps, on a locked camera, and judge after a YouTube-like encode with CAMBI: scripts/held_grain.py, scripts/av_check.py --cambi. "Feed the critic 16-bit frames" is history: frame_critic.py reads 8-bit PNG / JPG at 480 px and has no banding check.)
- Colour-blind safety: the red-giant disc against an orange sky is separated by hue only, which vanishes for red-green colour-blind viewers (~8 % of men). Check R1/R2/R6 on L* alone and on a deuteranope simulation.
- Recipe B hazes the sky as well (mist = 1 there), and anti-aliased silhouettes carry mixed mist values. Mask the world background and blend only in linear light. The mist pass is also clipped at start + depth, so Dmax must exceed the farthest terrain.
- Airlight is not one constant colour: forward scattering (Henyey-Greenstein g ~ 0.7 / Mie) makes haze toward the sun brighter and warmer. Sample horizon_rgb by azimuth sector, not as the frame mean.
- The critic's thresholds equal reference medians/p75, so they fail many masterworks (R4 9/24, R13 11/24, R1 6/24, R12 5/24). Run T1 first, then set FAIL at about the reference p10 and WARN at p25. (State now: R13 was re-set to the written rule, PASS >= 55 %, never FAIL, so the 11/24 count belongs to its old 85 / 75 % thresholds; R1, R4 and R12 are unchanged in the script, see the Rule table; the p10 / p25 reset is still to test.)

## Exercises (pass or fail from one picture)
- E1 Notan first: Final frame's Otsu-3 map matches the chosen thumbnail with IoU >= 0.7 and the subject sits in the minority value group
- E2 Re-light the red giant: In greyscale at 25 % size the disc reads as its own shape lighter than the sky (dL* >= 10); critic reports C*>40 <= 2 %
- E3 Four planes: 3-level posterisation shows 4 distinct bands; each plane >= 8 L* lighter and <= 0.8x the local contrast of the nearer one
- E4 Re-frame Betelgeuse for 9:16: Critic returns PASS for R4, R5, R17, R18

## Blender 5.3.0 API checks (run in Blender, factory startup, 2026-12-09)
- TRUE: Camera.sensor_fit exists with enum AUTO and default AUTO
- TRUE: Camera has lens, sensor_width, shift_y and dof
- TRUE: Default sensor_width is 36 mm and default lens is 50 mm, so a script must set lens = 24 explicitly
- TRUE: Camera.dof is a CameraDOFSettings struct
- TRUE: CameraDOFSettings has use_dof, focus_distance and aperture_fstop
- TRUE: DOF defaults: off, f/2.8, focus 10 m
- TRUE: World.mist_settings is a WorldMistSettings struct
- TRUE: WorldMistSettings has start, depth, falloff (and height, which should stay 0 for Recipe B)
- TRUE: Mist falloff offers LINEAR, but the default is QUADRATIC, so it must be set explicitly
- TRUE: Mist defaults are start 5 m and depth 25 m, so Recipe B must set start = 0 and depth = Dmax
- TRUE: ViewLayer has use_pass_mist, use_pass_z and use_pass_normal (R8 needs the normal pass)
- TRUE: The Volume Scatter phase enum has five options, including HENYEY_GREENSTEIN and MIE
- TRUE: The Volume Scatter phase default is HENYEY_GREENSTEIN
- TRUE: Scene.camera is an Object pointer
- TRUE: Object.rotation_euler is a 3-component Euler, so X = 90 deg + pitch_up for a level camera
