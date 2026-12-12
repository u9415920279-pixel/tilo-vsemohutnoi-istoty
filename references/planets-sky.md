# Skies of other planets

Read when: setting up Blender's Sky Texture (models, units, matching Sun lamp, other stars' colours); skies of Mars and Titan; planet-shine in lux; disc shading of moons and gas giants; Saturn's rings and the view from Enceladus.
Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 15 of 25 confirmed as written, 10 corrected - the corrected wording is used here - 0 left marked unverifiable). "(to test)" = not yet tried in our own pipeline. When a rule here was later tested in our own work, its line carries a pointer to the topic file that holds the tested version; the tested version wins.
Ids such as R8, T1 or "Recipe B" are ids of the original study note (a project file, not bundled). The checks that scripts/frame_critic.py really runs are listed in references/values-color.md, "Rule table".
In this file such an id is "recipe D" (the Sun-lamp stand-in for planet-shine).

TESTED numbers for a world live in the look-dev cases (pointers only; this file has no row for these worlds beyond what is said below):
- Io (Jupiter eclipsing the Sun over lava; this file gives only Jupiter-shine on Io, 70 lx): lookdev-skies 3j.
- Pluto (a point Sun, Charon fixed in the sky, thin blue haze, blue sunset, sunlit haze all night): lookdev-skies 3m.
- Saturn's rings: from the cloud tops under the unlit face, ring shadow, the Sun through the B ring: lookdev-skies 3k. Giant rings round Earth lit by the Sun, Earth's shadow on them: lookdev-skies 3q.
- Mars dusk clouds (wave ripples, veils, iridescence; look not finished): lookdev-skies 3w. Mars black level (dusty air, darkest 1 % at 20-40): camera-finish 3a+.
- Mercury (airless sunrise, corona, zodiacal light): lookdev-airless 3i. A rogue planet low over a sea, extinction and Cycles units: lookdev-skies 3g.

STUDIED + checked against primary sources (2026-12-09):
- Sky Texture 5.3 models: MULTIPLE_SCATTERING (default), SINGLE_SCATTERING, PREETHAM, HOSEK_WILKIE; no NISHITA. Legacy turbidity drives Preetham+Hosek, ground_albedo only Hosek, both aimed by sun_direction [API 5.3, Cycles source]
- The multiple-scattering sky is Earth only: 6371 km planet, 100 km of air, 4 wavelengths, fixed solar spectrum, aerosol g 0.8 / 0.73 km, ground albedo 0.3 fixed. No other planet, dust sky or star spectrum [Blender source]
- Default air is very clean: vertical tau at 560 nm = Rayleigh 0.091, ozone 0.037, aerosol 0.018. A normal clear day (aerosol tau 0.1-0.2) needs aerosol_density 5.5-11 [source, re-computed]
- Units: Color luminance x 683 = cd/m2. Sun 45 deg, defaults: zenith RGB (1.26, 2.48, 4.99) = 1640 cd/m2; disc irradiance (158,134,102) W/m2 = 93 klx (limb darkening keeps 0.8 of the beam). Matching Sun lamp ~134, not the manual's 1000 W/m2 [source + manual]. TESTED neighbours, each with its scope: Sun 100 against Sky Texture (multiple scattering) at strength 1 with the Sun 27 deg up gave direct:diffuse ~3.5:1, and a Sun lamp of 1 left the scene flat grey and shadowless (lookdev-airless 3x, Tunguska); a Sun lamp of strength 1 lights a white diffuse plane to 1/pi, a world of radiance 1 to 1.0 (lookdev-skies 3g)
- sun_intensity scales only the disc. Other distance: Background Strength 1/d_AU^2, sun_size 0.533/d_AU deg (Mars 0.350, Saturn 0.0557). sun_size is clamped >= 0.0286 deg, so Uranus and Neptune suns need a Sun lamp [Cycles sky.h, shader_nodes.h]
- Ozone 1 keeps the twilight zenith blue (B/R 4.3 at sun -3 deg vs 1.8 with ozone 0) [source, re-computed]
- Other stars at equal heating: multiply sky Color by 3500 K (0.569,0.374,0.181), 3000 K (0.355,0.196,0.067), 2500 K (0.160,0.069,0.013); disc 0.533 (5772/T)^2 deg (approximation) [Planck+CIE calc]
- A red-dwarf day is dim, not red: 3000 K = 20.7 lm/W vs Sun 92 -> 28 vs 125 klx (-2.2 stops; 2500 K -3.5). Daylight camera sees the sun 255,185,110; white-balance part of the way (taste: start 70% in mired, about 3580 K) [calc]. Our look-dev under a ~3,000 K star (long-video 3r): the sky looking INTO the star reads brown with 60 % chromatic adaptation (STUDIED, computed); a 3,000 K disc went white under a per-channel highlight curve, compress LUMINANCE and keep the hue (TESTED)
- Mars sky is dust: CO2 Rayleigh tau 0.0027. Dust single-scattering albedo ~0.94 (solar band), asymmetry g ~0.67-0.70: blue-white aureole near the sun, butterscotch elsewhere, white-blue disc, never black shadows [NSSDCA, Wolff 2009, Pathfinder/MSL]
- Titan: tau ~4.5 at 531 nm, so no shadow edges (direct < 2% of ~100-150 lx). The high Sun is still a tiny dazzling point, ~10^4x sky radiance (to test) [DISR, calc]
- Planet-shine E = p x Phi x E_sun x (R/d)^2: full Moon 0.31 lx; full Earth on the Moon 15.3 lx; full Saturn on Enceladus 42-45 lx (5.1 stops under 1397 lx sunlight); Jupiter on Europa 27.6, on Io 70 lx [NSSDCA, calc]. Io look-dev (TESTED): lookdev-skies 3j
- Ice under full Saturn = 10.6 cd/m2: full colour, not blue night. Saturn's disc 222 cd/m2 sits 4.4 stops above it: needs float/16-bit frames, not 8-bit [calc] (stage: renders and plates going INTO the finish; TESTED in camera-finish 3d: hand the float frame to the finish, a 16-bit PNG opened with PIL came back as 8-bit)
- Phase: Lambert half phase 0.32 of full, real Moon 0.09. A Sun-lamp stand-in for planet-shine is valid only near full phase [calc, Krisciunas-Schaefer]. TESTED way to light a 3D foreground by a drawn sky object (lookdev-skies 3e): a key sun lamp from the object's centroid (angle = its size, invisible to glossy) plus a glossy-only emissive billboard at the drawn radiance
- Cycles Diffuse BSDF (5.x Oren-Nayar): flattest full-phase disc (regolith) at Roughness 0.75-0.8 (limb within 10%); Roughness 1.0 brightens the limb ~17-20%. Color = p/0.88 (Moon 0.136) (to test) [Cycles source port]
- Gas giants: Roughness 0 (Lambert); geometric albedo = 2/3 Color, so mean Color = 1.5 p (Jupiter 0.81, Saturn 0.75) [calc]
- Opposition surge: regolith >40% brighter from phase 4 deg to 0 deg. Add a soft +30-40% glow of ~4 deg around the camera's shadow in comp [Clementine, Buratti 1996]
- Rings in Saturn radii (60,268 km): C 1.239-1.526 (tau 0.05-0.35), B 1.526-1.950 (0.4-2.5), Cassini Division to 2.030 (0-0.1), A 2.030-2.270 (0.4-1.0; Encke 2.214), F 2.320; 5-30 m thick [NSSDCA]
- Unlit ring face: B turns black, C and the Cassini Division glow; dust rings show only when back-lit [NASA PIA07559]
- Ring shadows: transmission exp(-tau/sin B'). B' = -10.5 deg in Dec 2026, -13.7 deg Jun 2027, -19.7 deg Jun 2028; always take B' from JPL Horizons [Horizons]
- From Enceladus: Saturn 29.3 deg wide, 26.6 deg pole to pole; rings a 1-2 px hairline reaching 35.1 deg each side; Saturn eclipses the Sun every 32.9 h only until ~May 2027 (up to 2.65 h) [NSSDCA, Horizons, calc]
- 5.x sockets: look up by identifier. Mix Shader / Noise / Color Ramp 'Factor' = identifier 'Fac'; Mix node A_Color, B_Color, Factor_Float, Result_Color [Blender source]

## Also found by the sceptic (not in the first note)
- Cycles clamps Sky Texture sun_size to at least 0.0005 rad (0.0286 deg; shader_nodes.h get_sun_size). The suns of Uranus (0.0278 deg) and Neptune (0.0178 deg) cannot be made with the node: use sun_disc off plus a Sun lamp of the right angle.
- The Sky disc carries only 0.8 of the transmitted beam because of its built-in limb darkening (coefficient 0.6, sky.h). Blender's top-of-air sun is 142.5 klx against the real ~128-134 klx. Matching lamps and exposure must use the disc value (93 klx at 45 deg), not the beam (117 klx).
- A Sun lamp standing in for planet-shine (recipe D) is only right near full phase. At gibbous or crescent phases the light comes from an off-centre lit sliver: move the lamp's direction toward the lit limb and shrink its angle, or light with an emissive mesh, which is noisier.
- Planet-shine and ring scenes span more than 10 stops (sunlight vs Saturn-shine 5.1 stops, Saturn's disc 4.4 stops over the ice, the Sun far beyond). The current 8-bit PNG finishing chain clips this (history: the finisher now takes the compositor's float frame, camera-finish 3d; JPEG q97 is a later stage, finished comp frames on their way to the encoder, camera-finish 3l). Render float or 16-bit frames (OpenImageIO loads on this machine; OpenEXR.pyd is blocked) and grade before quantising.
- Ring tilt, eclipse windows and Saturn's season must come from JPL Horizons (Sun sub-latitude, quantity 15), not a sine fit. The fit was 1.6 deg off for Dec 2026 and 3.1 deg off for mid-2028, and it moved the end of Enceladus' solar eclipses from about May 2027 to 'late 2027'.

## Exercises (pass or fail from one picture)
- X1 Midnight on Enceladus: Saturn width 29.4 +-1 deg; ring line <= 2 px thick reaching 2.4 Saturn radii each side; linear ice mean / Saturn disc mean = 0.03-0.07; ice hue warm (R > G > B); sky black.
- X2 Mars sunset: blue/red > 1 at 3 deg from the sun and < 0.7 at 15 deg; darkest 1% of the frame at 20-40 of 255 with a warm tint; the disc is not red. (20-40 is this exercise's band = the dusty-Mars-air band of the black-level rule in camera-finish 3a+, which is the canonical place: with air 20-50, vacuum 8-10, night with air 8-18. A measured p1 one code outside the band is "borderline", not a pass.)
- X3 Flat Moon beside a limb-darkened gas giant: Moon value at 0.95 R / centre >= 0.8; giant <= 0.4; giant's disc-mean linear value = p x E/pi +-10% (E = lamp irradiance).
- X4 Noon under a 3000 K star, two grades: sun disc 1.97 +-0.1 deg (126 px at 30 deg FOV on 1920); zenith sky in 8-bit sRGB has R > G > B with R/B 1.3-1.7 in the camera grade and B > G > R with B/R 1.4-1.8 in the adapted grade; white card neutral +-5% in the adapted grade.

## Blender 5.3.0 API checks (run in Blender, factory startup, 2026-12-09)
- TRUE: Sky Texture models in 5.3 are exactly these four (no NISHITA)
- TRUE: MULTIPLE_SCATTERING is the default sky model
- TRUE: sun_size default 0.00951204 rad, sun_elevation default 15 deg
- TRUE: air/aerosol/ozone densities and sun_intensity range up to 1000
- TRUE: altitude in metres [0,100000], default 100
- TRUE: legacy turbidity/ground_albedo/sun_direction still exist as properties in 5.3 alongside sun_disc/sun_rotation
- TRUE: Light.exposure, Light.temperature and Light.use_temperature exist
- TRUE: view white balance properties exist; temperature default 6500 K
- TRUE: ShaderNodeMix.data_type includes 'RGBA' (and 'ROTATION' in 5.x)
- TRUE: ShaderNodeMix.blend_type 'MULTIPLY' exists
- TRUE: Volume Coefficients phase has RAYLEIGH, MIE, HENYEY_GREENSTEIN
- TRUE: Volume Scatter phase has MIE and HENYEY_GREENSTEIN
- TRUE: SunLight.angle accepts up to pi rad (a 28 deg planet-shine lamp is legal); energy in W/m2
- TRUE: Environment texture projection 'EQUIRECTANGULAR' exists
- TRUE: Math and Vector Math operations used by the recipes exist
