# Night sky realism

Read when: a night sky as the eye sees it: star counts and limiting magnitude, star colours, rod (night) colour, moonlight, twilight depth, dark-sky brightness, point-source light and shadows, meteors, twinkle, aurora, sidereal drift.
Studied 2026-12-09 (one study agent, then a sceptic checked every rule against primary sources: 8 of 25 confirmed as written, 11 corrected - the corrected wording is used here - 6 left marked unverifiable). "(to test)" = not yet tried in our own pipeline. When a rule here was later tested in our own work, its line carries a pointer to the topic file that holds the tested version; the tested version wins.
Ids such as R8, T1 or "Recipe B" are ids of the original study note (a project file, not bundled). The checks that scripts/frame_critic.py really runs are listed in references/values-color.md, "Rule table".
In this file such ids are "R2", "R11" and "recipe A"; stars_eclipse.py (exercise X1) is a project file, not bundled.

STUDIED + checked against primary sources (2026-12-09):
- Star flux: E = 2.54e-6 lx x 10^(-0.4 m) above the air; 2.512x per mag; never compress magnitudes; keep linear float to the finish [Crumey 2014]. TESTED ways to keep the magnitudes readable after the tone map: a lens halo on the point layer before the tone map (lookdev-night 3n), a dazzling point of mag -6 (lookdev-night 3p), points in a bright twilight sky (lookdev-skies 3q), point stars added AFTER the global curve (long-video 3r); stars as one-frame streaks in a multi-day timelapse (lookdev-airless 3i)
- Use the real catalogue, not random stars: Hipparcos V<7.5 = 25 493 stars; B-V has two peaks (~0.0 and ~1.0), median 0.57; 26 % within 10 deg of the galactic plane [Hipparcos I/239]. TESTED need for the faint end (lookdev-skies 3j): a giant dark world reads as a hole in the stars only with stars down to mag ~7.5 (~0.7 per square degree) plus a faint Milky Way; mag 6.8 alone was not enough
- All-sky counts N(<m): 4: 515, 5: 1606, 6: 4992, 6.5: 8785, 7: 15 397. Above the horizon (k 0.2, observed zenith NELM, m_eff = V + k(X-1)): NELM 5: 555, 6: 1715, 6.5: 3017. A 40-deg-HFOV vertical frame = 11.9 % of the hemisphere (~205 stars at NELM 6). Use ONE NELM definition [Hipparcos, calc]
- Limiting magnitude vs sky (above-atmosphere m0, F 2 typical / 1.4 experienced): 22.0 mag/arcsec2 -> 6.25/6.64; 21 -> 5.85/6.24; 20 -> 5.49/5.87; 18 -> 4.92/5.30; 14 -> 4.17; 12 -> 2.90. NELM 7.0 at a dark sky needs F 0.94, so Bortle's 7.6-8 is optimistic [Crumey 2014 eq 53]
- Star colour: T = 4600(1/(0.92BV+1.7) + 1/(0.92BV+0.62)) -> Planck x CIE -> sRGB. Sun as white: Vega 187,210,255; Arcturus 255,230,193; Betelgeuse 255,207,142. D65 white: Vega 204,217,255; Sun 255,241,234. One white per video [Ballesteros 2012, calc]
- Eye night colour: s = 3t^2-2t^3, t = (log10 Y + 2)/2.6. Shift chromaticity toward (0.25, 0.25) by (1-s) at 30-60 % strength; Y' = 0.4468(1-s)V + sY. Add edge-preserving texture blur and grain; darkness alone does not read as night [Jensen 2000]. CORRECTED for our comps by lookdev-skies 3m (Pluto, TESTED): desaturate only below ~0.0003-0.012 cd/m2; this map is already almost fully on its rod side there, s ~0-0.09 at 0.01-0.03 cd/m2 (t = (log10 0.03 + 2)/2.6 = 0.18, s = 3 x 0.18^2 - 2 x 0.18^3 = 0.09; t = 0 at 0.01), and in our comp even a rod range of 0.001-0.1 turned a twilight haze at that level flat grey; with the tested range it stays deep blue. The grain here is a night-look cue; grain against banding that must survive the YouTube encode is lookdev-night 3t (held grain)
- Mesopic range 0.005-5 cd/m2: moonlit soil (0.011 cd/m2) is nearly colourless (s 0), moonlit snow s ~0.17, totality ground (0.32 cd/m2) s ~0.6 [CIE 191:2010, Jensen 2000]
- Dark adaptation: rod-cone break after 5-8 min, full after ~40 min; during totality the eyes are only 2-4 min in, so show planets + bright stars only [Webvision]. Used in our comps (TESTED): dark adaptation tau ~6 min of story time when a giant world hides the Sun (lookdev-skies 3j); sensitivity ~ (1 + t/60 s)^0.6 for a long dark hold (lookdev-skies 3f)
- Moonlight is redder than sunlight (Moon B-V 0.88-0.90 = Sun + 0.26): Moon lamp ~5000 K above the air, ~4700 K at 45 deg, ~4400 K at 20 deg, with the Sun lamp at 5778 K on the same white. Blue comes only from the eye map [Thejll 2014, Jensen 2000] (to test)
- Moon up (Moon at 45 deg, k 0.2): full Moon -> zenith 18.2 mag/arcsec2, ground 0.17 lx, dome:direct ~1:10 (shadows ~3.3 stops under); quarter Moon 20.5 mag/arcsec2 [Krisciunas & Schaefer 1991]
- Dark sky 21.8-22.0 mag/arcsec2 = 1.7-2.1e-4 cd/m2 (B = 1.08e5 x 10^(-0.4 mu)); natural night-sky colour B-V 1.03, V-R 0.74, olive-grey, NOT blue; airglow brightens toward the horizon as 1/sqrt(1 - 0.969 sin^2 z) [Patat 2003, Crumey]. TESTED look (lookdev-night 3n): the physical moonless sky tone-mapped to neutral grey (~RGB 36,37,40) and looked dead; a camera white balance of ~4000 K, blended in as adaptation falls, gave navy at the same brightness
- Twilight zenith V: mu = 11.84 + 1.518(z-95) - 0.057(z-95)^2 (z = 90 + Sun depression, valid 95-105 deg): Sun -6 deg 13.3, -12 deg 19.7, night at -15..-16 deg; a sea-level site is ~0.27 mag brighter [Patat 2006]
- Shadow edge = distance x source angle: Moon 0.52 deg (SunLight.angle 0.0091 rad; the property is the angular diameter in radians, default 0.00918); a point supernova: angle 0.0, razor-sharp [Blender 5.3 API]. Our point-source cases (TESTED): a night lit by a new point source, lookdev-night 3o; the 1054 supernova beside a crescent, lookdev-night 3p
- Point-source illuminance: a mag -10 supernova gives 0.021 lx at the zenith and 0.009 lx at 30 deg altitude (k 0.2); aurora 1 kR at 557.7 nm = 1.93e-4 cd/m2 (~1.1x the dark sky) [calc]
- Drifting-star flicker (pixel-integrated Gaussian core): sigma 0.85 px still loses 26 % of the peak at a pixel corner; keep it under 10 % with sigma >= 1.0 px (motion along one axis) or >= 1.6 px / 2x supersampling [calc] (to test)
- Meteors: PER 59 km/s, r 2.2, ZHR 100; LEO 71 km/s, r 2.5; typical 3-25 deg/s; V 60 km/s at 40 deg elevation, 60 deg from the radiant = 17 deg/s. A real Perseid rate is ~0.6 per 30 s over the whole sky: busy Shorts are stacks, so label them [IMO 2026 calendar]
- Meteor light curve: I/Imax = (9/4) x (1 - x/3)^2, x = exp((t-tmax)/tau), tau = 7 km/(V sin elev). A Perseid at 50 deg stays visible ~0.5 s, peaks at ~73 % of its visible duration and ends abruptly [classical ablation theory] (to test)
- Twinkle colour: R and B beams separate by 4.2e-6 tan z x slant range; R, G, B stay nearly in step at 60 deg altitude and become independent below ~30-35 deg [Edlen, calc] (to test)
- Aurora: green 557.7 nm at 100-150 km, lifetime 0.7 s (sharp, fast); red 630 nm at 200-400 km, ~110 s (soft, slow). Flicker 3-15 Hz in few-km patches; features run along arcs at 0.4-3 deg/s; drift 1-2 deg/min [Kataoka 2021] (to test). Colour limits of red and green aurora under AgX (red peak <= 0.72 linear): references/grade.md. Still untested as motion; the aurora chapter recorded in this skill (Hawaii 1859, lookdev-night 3t) taught a grade and encode lesson only: a dark lift turned a deep red aurora pink

## Also found by the sceptic (not in the first note)
- Blender 5.3 view white balance (ColorManagedViewSettings.use_white_balance / white_balance_temperature) can make the Sun the white point without baking it into every star and lamp colour. Light.temperature defaults to 6500 K (renders white), so a 5778 K Sun lamp renders warm unless white balance is used.
- Crumey's colour correction (sec 2): to dark-adapted (rod) eyes, red stars look fainter and blue stars brighter than their V magnitude. Eye-view star brightness and the NELM cut should use a scotopic magnitude (V corrected for B-V), not plain V. Betelgeuse and Antares look dimmer to the dark-adapted eye than V suggests.
- Inconsistent limiting-magnitude definitions: R2 uses an observed zenith NELM, R11 (Crumey m0) is an above-atmosphere limit, and recipe A uses V + kX. Mixing them changes the star count by ~20 % (1715 vs 1368 at NELM 6). Pick one definition. In this file: the all-sky counts line above uses the observed zenith NELM with m_eff = V + k(X-1) (1715 at NELM 6), the limiting-magnitude line uses Crumey's above-atmosphere m0. The counts given there (555 / 1715 / 3017) hold only for that definition; the files do not record which definition the finished videos used.
- Sidereal drift is 15.04 arcsec/s x cos(dec): 0.125 deg (~3.4 px at 40 deg HFOV / 1080 px) over a 30-s Short. Stars should be almost static in real time, and any visible rotation is a time-lapse that needs labelling and trails. TESTED on another world (lookdev-airless 3i): a multi-day timelapse must move the stars at the sidereal spin rate (Mercury 6.14 deg/day), each drawn as a streak one frame's motion long.
- Visible features of a truly dark sky beyond a flat background: the zodiacal light cone after twilight, airglow bands (green 557.7 nm in camera views), and the totality horizon glow. Only their brightness fractions were given, not their shape or where they appear.

## Exercises (pass or fail from one picture)
- X1 Totality over Luxor (eye convention): Only stars_eclipse.py (project file, not bundled) objects with V<1.6 and alt>20 plus planets visible; Venus the biggest point; Arcturus/Antares visibly orange, Vega/Rigel bluish; nothing fainter than mag 2.5 at 200% zoom; ground saturation <=60% of daylight
- X2 Supernova at mag -10 casting shadows: 2 m post shadow edge <=1 px at 10 m; shadow ~2 stops (not black) under lit ground; landscape nearly colourless; SN a white point with the brightest halo in frame
- X3 Honest meteor shower composite: Labelled 'N hours stacked'; every path extended backwards passes within 2 deg of the radiant; ~2.2x more meteors per magnitude fainter; brightest meteor greenish with a short green train
- X4 Real-time aurora (eye): Green rays move 1-3 deg/s; red top shape unchanged over 10 s; red visible only where 630 nm > ~60 kR; caption 'As dark-adapted eyes would see it'

## Blender 5.3.0 API checks (run in Blender, factory startup, 2026-12-09)
- TRUE: bpy.data.lights.new(type='SUN') is valid: SUN is a Light type
- TRUE: bpy.data.lights.new exists
- TRUE: SunLight.angle is the angular diameter in radians (default 0.00918043 = the Sun's 0.526 deg)
- TRUE: SunLight.angle range is 0..pi, so 0.0 (point source) and 0.0091 (Moon) are allowed
- TRUE: SunLight.energy exists (strength in W/m2)
- TRUE: Light.use_temperature and Light.temperature exist in 5.3
- TRUE: Light.temperature range is 800-20000 K, so 4300-5000 K is valid
- TRUE: Light.temperature default is 6500 K (renders white), so a 5778 K Sun lamp looks warm
- TRUE: Light.use_shadow exists, default True
- TRUE: Light.color is an RGB triple
- TRUE: Scene.view_settings exists
- TRUE: ColorManagedViewSettings.exposure is in stops, range -32..32
- TRUE: View white balance exists (can make the Sun the white point without baking it into colours)
- TRUE: Light.exposure exists (2^exposure scaling of the light)
- TRUE: Light.use_nodes still exists but has been deprecated since 5.1 (setting it has no effect); do not rely on it
