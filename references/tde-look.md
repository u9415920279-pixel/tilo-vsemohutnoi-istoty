# A star torn by a black hole: how it would look

Read when: a star torn by a black hole seen from a planet (pass distance, two arms, clock, power, colour, what NOT to draw: no black disc, no ring, no jet); hot-source colours in Blender above 12,000 K.
Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 6 of 20 confirmed as written, 13 corrected - the corrected wording is used here - 1 left marked unverifiable). "(to test)" = not yet tried in our own pipeline. When a rule here was later tested in our own work, its line carries a pointer to the topic file that holds the tested version; the tested version wins.
Ids such as R8, T1 or "Recipe B" are ids of the original study note (a project file, not bundled). The checks that scripts/frame_critic.py really runs are listed in references/values-color.md, "Rule table".
In this file such ids and names are "recipe C", "S2 Table 4", "S4" and "flare_state"; none of them is spelled out in this skill.

TESTED in our own work (pointers only; the tested text lives in the case files):
- A night lit by the flare (nearest-star black-hole Short, 2026-12-11): lookdev-night 3o - sky colour near the source, tinting the light by the source colour, night exposure for "night turns bright", the "full Moons" counter.
- A black hole seen close up (a friend falling in: the direct image fades, a second image comes round the far side) is a different shot: camera-finish 3l (Schwarzschild ray tracer). This file is the tear seen from 1 AU, where no black disc and no lensing ring show (the rule below).

STUDIED + checked against primary sources (2026-12-09):
- Black hole (10 Msun) tearing the Sun: tidal radius r_T = R_sun x 10^(1/3) = 1.50 Gm (0.57 deg from the Sun's centre at 1 AU). A pass at r_T strips only 5-7%; a FULL tear needs r_p <= 0.25-0.3 r_T (0.37-0.45 Gm, through the Sun's body); at 0.5 r_T about half survives [Vynatheya+2024 Table 4; Kremer+2022 Table 2].
- Any wider pass leaves a core that must be shown: it may be captured (back in ~2.5-3.3 d) or escape on a hyperbolic orbit [same].
- Debris = two arms (bound + unbound tail), never one teardrop; outer tip ~900 km/s = 1.25 deg/h seen broadside from 1 AU [Kremer+2022; Stone+2013].
- Clock: passage takes minutes; bound gas returns after t_orb = 2 pi sqrt(r_T^3/GM) = 2.8 h; a torus/envelope forms within several hours [Kremer+2022 eq. 14; Kiroglu+2026].
- Mass: ~50% unbound / ~50% bound; only ~1% (s=0.5) to ~15% (s=0.2) of the bound half is ever accreted, the rest leaves as wind at 0.01-0.1 c (3,000-30,000 km/s) [Kremer+2023].
- Torus bulk radius 1-3 Rsun (0.5-1.6 deg wide at 1 AU), h 0.2-0.5, polar funnels ~15 deg half-angle; envelope scattering-thick out to hundreds of Rsun by 0.5 d [Kiroglu+2026].
- Power: AT LEAST L_Edd = 3.3e5 Lsun; models give 1e41-1e44 erg/s peak (80-80,000 L_Edd) at 1e5-1e6 K. Never quote one number [Kremer+2023].
- Visible share of blackbody power (400-700 nm): 37% at 5,772 K, 4.2% at 30 kK, 0.17% at 100 kK; model optical bands peak at ~1% of bolometric [Planck calc; Kremer+2023].
- Rise: UV over ~1 to a few days, optical over a few to tens of days. No sub-second flash unless labelled "timelapse" [Kremer+2021, +2023].
- The glow is extended (>= 0.5 deg at once; a 3,000 km/s wind front grows 4.1 deg/h in radius at 1 AU). Shadow penumbra = distance x source angle: 8.7 cm per m at 5 deg vs 0.93 cm for the Sun [geometry; Kiroglu+2026].
- Colour: 30 kK = sRGB (162,187,255) high up; at 2 deg altitude the air turns it amber (255,141-176,0-38) and passes only 0.4-6% of the visible (aerosol tau 0.2-0.05) (to test) [Planck x Rayleigh+aerosol, Kasten-Young airmass]. Our comp of the night lit by the flare used ~25,000 K, not 30 kK (TDE_RGB 0.82/0.95/1.35, lookdev-night 3o); the amber at 2 deg is still untested.
- A hot source makes a deeper blue sky; Blender sky textures assume the solar spectrum, so tint in the comp (TESTED, see lookdev-night 3o: tinting works, but only when the LIGHT is tinted - sky, sky-on-ground and direct light x TDE_RGB 0.82/0.95/1.35 for ~25,000 K turned the night blue; CORRECTED there: the sky is NOT a deeper blue near the source, single scattering gave B/R 1.1-1.35 within 45 deg of it and ~2.2 at 75-105 deg, a frame toward the source came out grey) [single-scatter calc].
- No black disc and no lensing ring at 1 AU: shadow 0.21", lensed zone 1-3 px at 400 mm, and lensing keeps surface brightness [Einstein radius].
- No jet beam: a jet needs >~ few x 1e47 erg/s and often fails; beam 0.7-1 deg widening to ~8-10 deg in a day -> 1e-4 to 1% chance it faces Earth [Kiroglu+2026].
- Blender 5.3: the Blackbody node clamps at 12,000 K. For hotter sources put linear Rec.709 straight into Emission Color (luminance 1): 30 kK (0.719,0.985,1.981), 100 kK (0.681,0.978,2.160) (to test) [Cycles math_util.h].
- Blender 5.x: Material.use_nodes is deprecated (no effect, removal in 6.0); materials.new() already builds the node tree. SunLight.angle is in radians, energy in W/m2; Node.type is a legacy string, prefer bl_idname [5.0 release notes; API].
- Ground truth: X/EUV never reaches the ground, so burn and boil numbers use the visible part x air transmission. Tide is 4.6x the Moon's with the hole 1 AU away [own calc].
- Disclose "Earth's orbit ignored": passing within ~1 AU, the hole kicks Earth by ~100 km/s about 8 days earlier [impulse approximation].
- Film precedent for licence: Interstellar dropped the Doppler asymmetry (x1.5/x0.4), slowed the spin to a=0.6 and added veiling flare from measured lens PSFs [James+2015 CQG].

## Also found by the sceptic (not in the first note)
- Cycles' Blackbody node clamps at 12,000 K (intern/cycles/kernel/svm/math_util.h: t >= 12000 returns a constant), so setting Temperature = 30000 in recipe C renders the 12 kK colour. For hot sources put linear Rec.709 into Emission Color directly (luminance 1): 30 kK (0.719,0.985,1.981), 100 kK (0.681,0.978,2.160), 12 kK (0.828,0.994,1.567), 5772 K (1.110,0.976,0.912).
- The air absorbs all X-ray, EUV and UV-C, so a ground observer gets only the visible part times atmospheric transmission (0.4-6% at 2 deg altitude). The absorbed >99% heats and ionises the upper atmosphere (sky-wide glow, ozone loss), a visible effect the note never shows; the burn and boil numbers ignore it.
- S4: optical g/r light peaks only a few to a few tens of days after disruption, at about 1% of bolometric. A 24-h timelapse shows only the rising, UV-dominated phase, so visible brightness in the first day is below its eventual peak.
- S2 Table 4: for the real middle-aged Sun the surviving core can be thrown onto a hyperbolic (escaping) orbit at b=0.33 rather than captured, and at b=0.5 only 51% is stripped. The note's 'captured, back in 3.3 d' and '65% at 0.5 r_T' come from other models.
- Pipeline: flare_state ramps visible brightness from 1x to 3e4x the Sun. 8-bit PNG frames cannot carry that range, so render EXR/16-bit or bake exposure per frame before the numpy finish (stage: this is renders and plates going INTO the finish, as float - camera-finish 3d, where a 16-bit PNG opened with PIL came back as 8-bit; JPEG q97 is the later stage, finished comp frames on their way to the encoder, camera-finish 3l). Material.use_nodes is deprecated in 5.x and should be dropped from recipe C.

## Exercises (pass or fail from one picture)
- E1 Two-arm tear at +0.7 h: Tip to tip 1.6 +- 0.2 deg (590 +- 75 px at 400 mm); arms as bright as the old disc; no black dot or ring
- E2 Wide frame at +12 h: Glow 4-6 deg wide at ~2 deg altitude; glare column; penumbra >= 5x the Sun's, measurable from the frame
- E3 Three-frame growth strip: Sizes within 20%; caption contains 'mostly X-rays and UV'

## Blender 5.3.0 API checks (run in Blender, factory startup, 2026-12-09)
- TRUE: bpy.data.lights.new(type='SUN') is valid: 'SUN' is a Light type enum value
- TRUE: bpy.types.SunLight exists and has an 'angle' property (angular diameter)
- TRUE: SunLight.angle is in radians (default 0.00918 rad = 0.526 deg)
- TRUE: SunLight.energy exists (sun strength in W/m2)
- TRUE: Light data blocks have keyframe_insert(data_path=..., frame=...) to animate angle and energy
- TRUE: Material.use_nodes still exists in 5.3 but is deprecated since 5.0 (always True, no effect, removal planned in 6.0)
- TRUE: Material.node_tree exists (materials.new creates a default node tree in 5.x)
- TRUE: The ShaderNodeBlackbody node type exists (input 'Temperature', output 'Color' per the 5.3 manual; Cycles clamps it at 12,000 K)
- TRUE: The ShaderNodeEmission node type exists (inputs 'Color', 'Strength'; output 'Emission' per the 5.3 manual)
- TRUE: The Material Output node exists (the node the recipe finds via type 'OUTPUT_MATERIAL')
- TRUE: Node.type is a legacy read-only string in 5.3 (redundant with bl_idname), so n.type == 'OUTPUT_MATERIAL' compares strings
- TRUE: bpy.data.lights.new exists
