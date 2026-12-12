# Thumbnails and packaging

Read when: making or judging a thumbnail or a title (text size and contrast at 168 px, A/B test rules, the Blender plate for a still).
Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 1 of 18 confirmed as written, 6 corrected - the corrected wording is used here - 11 left marked unverifiable). "(to test)" = not yet tried in our own pipeline. When a rule here was later tested in our own work, its line carries a pointer to the topic file that holds the tested version; the tested version wins.
Ids such as R8, T1 or "Recipe B" are ids of the original study note (a project file, not bundled). The checks that scripts/frame_critic.py really runs are listed in references/values-color.md, "Rule table".
The TESTED thumbnail rules of our own rounds (Long #1, 2026-12-12) are in references/long-video.md 5.

STUDIED + checked against primary sources (2026-12-09):
- Thumbnail file: 3840x2160 for videos (min width 640), JPG or PNG, < 50 MB; design on a 1280x720 grid, export x3 [YouTube Help 72431].
- A/B test ("A/B test titles & thumbnails"): up to 3 titles and/or thumbnails, desktop Studio, advanced features on; not Shorts, not Premieres until converted, not made-for-kids or private videos [YouTube Help 16391400].
- Winner = highest watch-time share, NOT CTR; results Winner / Performed Same / Inconclusive; with no winner the FIRST uploaded option stays, so upload the default first [YouTube Help 16391400].
- Editing the title or thumbnail during a test stops it; if any test thumbnail is under 1280x720, all are downscaled to 854x480 [YouTube Help 16391400].
- Since the test scores watch time, the thumbnail promises only what the video shows in its first ~20 s or finale (to test) [YouTube Help 16391400].
- Legibility floor: fluent reading needs x-height >= 0.2 deg [Legge & Bigelow 2011]. Desktop 168-px sidebar tile, 24in 1080p at 60 cm: 1 px = 0.0264 deg, so 7.6 px at 168 = 58 px at 1280. ALL-CAPS: cap >= 58 px; mixed case: x-height >= 58 px (cap ~80 px). Use this one floor everywhere. (CORRECTED by references/long-video.md 5, Long #1 thumbnails, 2026-12-12: 58 px, 58 / 720 = 8 % of the height, is the STUDIED floor for fluent reading (a minimum), not the working size. TESTED working size: words at >= ~20 % of the height (0.20 x 720 = 144 px at 1280x720) read at 168 px wide; 13 % (0.13 x 720 = 94 px) is borderline. "One floor" still holds in the sense that 50 and 53 px are retired, see the sceptic's note below.)
- A full-width phone feed (~390 CSS px) needs only ~21 px: the desktop sidebar tile is the gate. A 110-150 px cap for a glance is our margin (TESTED in part, see references/long-video.md 5: words at ~20 % of the height, 144 px, read at 168 px wide and 13 %, 94 px, is borderline; the 110 px end, 110 / 720 = 15 %, lies between the two and was not judged on its own; the record does not say whether the 20 % is cap height or the line block).
- Impact cap height = 0.79 em: a 190 px font gives a 150 px cap (185 px gives only 146 px) [font metrics].
- Text contrast: (L1+0.05)/(L2+0.05); WCAG asks 4.5:1 for normal text, 3:1 for large text (>= 24 CSS px, or >= 18.5 px bold) [WCAG 2.2 SC 1.4.3].
- At 168 wide an Impact cap under ~15 px (~112 px at 1280) counts as normal text: >= 4.5:1, measured on the 168x94 Lanczos image against a ring around the text (to test) [WCAG 2.2].
- A 7 px stroke at 1280 is 0.9 px at 168: an outline does not rescue contrast in the small view; WCAG counts only a wide halo that fills the letters as background [WCAG 2.2 Understanding 1.4.3].
- Keep the design simple: YouTube warns that a design that is too complex or too colourful overwhelms. Our limit is at most 2 subjects plus text and no icon grids (to test) [YouTube Help 12340300].
- Titles: hard cap 100 characters; be succinct, put the stake in the first words and branding such as "(Simulation)" at the end; use ALL CAPS sparingly. No length band is proven [YouTube Help 57404, 12340300].
- Negative or danger words raise clicks: about +2.3% CTR per negative word in randomized headline tests, while positive words lower it [Robertson 2023, Nat Hum Behav]. Competitor-title multiples (x1.25-1.34) are observational upper bounds (to test).
- Read packaging results as CTR on Home and Suggested in the first 24 h, on videos with above-average impressions; for subscribers, the Subscriptions-feed CTR [YouTube Help 12340300].
- Blender plate (names in the 5.3 API): lens to fill fraction k of the frame width with an object of angular size theta: f = 36k / (2 tan(theta/2)) mm (sensor_width 36, sensor_fit 'HORIZONTAL').
- Move the horizon without tilting: cam.shift_y = offset_px / frame_width_px (positive moves the view up). The shift unit is not stated in the docs (TESTED, see references/long-video.md 3r: the shift is in units of the LONGER frame side, so dividing by the frame width is right for a 16:9 thumbnail plate; for a 9:16 plate divide by the frame height).
- Cheap look test: render.use_border with border_min/max_x/y in [0,1] and use_crop_to_border False; check where the y origin is on the first crop (to test) [Blender 5.3 API].
- 16-bit PNG plates (image_settings.color_depth '16'): Pillow opens 16-bit RGB as 8-bit, so read them with OpenImageIO and export the final as 8-bit (TESTED, see references/camera-finish.md 3d: a 16-bit RGB PNG opened by PIL came back as 8-bit, 241 levels measured; the remedy tested there is to hand over the float frame in memory, the OpenImageIO read is not yet tried in our pipeline).
- Pointer (added 2026-12-12): end screen and chapters are not in this note. What we use (2 end-screen elements in the last 5-20 s; the chapter rules) is in references/long-video.md 5; what YouTube allows (up to 4 elements at 16:9) is in references/algo.md.

## Also found by the sceptic (not in the first note)
- Recipe 1 saves a 16-bit RGB PNG, but Pillow opens 16-bit-per-channel RGB PNGs as 8-bit RGB, so the PIL text and 168 steps quietly drop to 8 bits. Read the plate with OpenImageIO (it loads here), or render the thumbnail plate at 8 bits. A 3840x2160 16-bit plate is ~50 MB raw on a disk with ~2.5 GB free: delete it after export.
- There are three legibility floors for one rule: 50 px (R3), 53 px (recipe: >= 7 px at 168) and 58 px (R4). The font size is also off: Impact cap height = 0.791 em, so a 185 px font gives a 146 px cap. Use one 58 px floor and a 190 px font for a 150 px cap. (Scope: 58 px is the minimum; the working size is the TESTED ~20 % of the height, see the legibility line above and references/long-video.md 5.)
- The A/B rules that change the plan (YouTube Help 16391400): (a) changing the title or thumbnail mid-test stops the test; (b) if any test thumbnail is below 1280x720, all are downscaled to 854x480; (c) with no winner the FIRST uploaded option stays, so C1 must be uploaded first; (d) the video must not be a Premiere until it converts, and needs advanced features; (e) titles can be tested too, alone or together with thumbnails.
- YouTube's own packaging measure is missing from tests T1-T5: CTR on Home and Suggested in the first 24 h, judged on videos with above-average impressions; for subscribers, CTR in the Subscriptions feed (YouTube Help 12340300).
- Small n gives low power: with 40 vs 20 a medium effect is detected only ~45% of the time. The 'noise' verdicts (R5, R16) mean 'not detected', not 'no effect', and should not be used to drop craft options.

## Exercises (pass or fail from one picture)
- E1 C1 from real plates: At 168x94 'HOW LONG?' reads; the figure is a separate dark mark >=10 px tall on the light glitter path; >=40 px gap from text to glow at 1280; bottom-right badge zone empty
- E2 low camera for the figure: In the 0.5 m version the torso is fully above the horizon and differs from the sky behind it by >=25 L*; the 1.6 m version fails this
- E3 no-text red giant: Disc spans >=60% of the width; lighthouse vertical (lens shift, not tilt; its edges parallel within 1 px per 100 px) and >=120 px tall at 1280
- E4 title rewrite: Superlative + extreme word + '(Simulation)', 55-65 chars, stake in the first 45; no uncited or uncomputed number

## Blender 5.3.0 API checks (run in Blender, factory startup, 2026-12-09)
- TRUE: RenderSettings has resolution_x, resolution_y and resolution_percentage
- TRUE: Render region properties exist (use_border, use_crop_to_border, border_min/max_x/y as floats in [0,1])
- TRUE: Border coordinates are normalized to [0,1] (the bottom-left origin is not documented)
- TRUE: Camera.sensor_fit has the value 'HORIZONTAL'
- TRUE: Camera has sensor_width, lens (mm) and shift_y
- TRUE: Default sensor_width is 36 mm and default lens is 50 mm (the lens formula assumes 36 mm)
- TRUE: ImageFormatSettings.file_format accepts 'PNG'
- TRUE: color_depth has the value '16' (items 8/10/12/16/32)
- TRUE: color_mode has the value 'RGB' (default is RGBA)
- TRUE: Blender 5.x ImageFormatSettings has media_type, default 'IMAGE', so setting file_format='PNG' needs no media_type change
- TRUE: scene.cycles has samples, use_adaptive_sampling, adaptive_threshold, use_denoising and denoiser
- TRUE: adaptive_threshold defaults to 0.01 and samples to 4096 (so the recipe's samples=256 is an explicit cap)
- TRUE: The denoiser value 'OPENIMAGEDENOISE' exists and is the default. It is a dynamic enum (default=4), so static enum_items cannot be used to test it
