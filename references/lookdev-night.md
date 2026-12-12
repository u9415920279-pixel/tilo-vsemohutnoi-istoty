# Look-dev cases: night skies, a new point source, a historical sky, compression-proof stars

Read when: night skies, a naked-eye event, a sky lit by a new star, a telescope zoom, banding in dark scenes (held grain, CAMBI), stars that must survive YouTube.
History: moved verbatim from SKILL.md v0.30.0 on 2026-12-12; section ids were kept, so a bare "section 3d" anywhere in this skill means the section with that id (the core's index says which file holds it).
Sections:
- 3n. A naked-eye asteroid crossing a night sky (Apophis 2029 look-dev, 9 test frames, 2026-12-11)
- 3o. A night lit by a new point source (nearest-star black-hole look-dev, 2 comp rounds, 2026-12-11)
- 3p. A historical sky, a crescent beside a dazzling star, a telescope zoom (1054 supernova look-dev, 2026-12-11)
- 3t. Night skies that survive YouTube compression (study 9, Hawaii 1859 chapter, 2026-12-12)

## 3n. A naked-eye asteroid crossing a night sky (Apophis 2029 look-dev, 9 test frames, 2026-12-11)
STUDIED (2012 DA14, 27,700 km, 2013: Brisbane video at 50x, KPNO tracked frames; a Teide-from-La-Palma photo):
- A close asteroid is just a moving dot among still stars in a time-lapse, and a straight even line in a star-tracked
  long exposure. No glow, no tail: those would be a lie.
- A volcano 133 km away over a sea of clouds is a small, pale-blue, low-contrast cone sitting on the cloud tops.
TESTED on our own comp (numpy sky, sky-only test plates, 360-1080 px):
- The physical moonless sky (airglow + zodiacal light + stars) tone-maps to neutral grey (~RGB 36,37,40) and looks dead.
  Use a camera white balance of ~4000 K at night: (0.84, 0.97, 1.28), luminance-normalised, blended in as adaptation
  falls from 0.05 to 0.001 cd/m2, with dusk left neutral. The result is navy at the same brightness.
- After Y/(1+Y) every star above ~mag 4 clips to the same 2 px dot (Regulus 1.35 = a mag-3 star). Add a lens halo to
  the point layer BEFORE the tone map (0.05 x Gauss 2.5 px + 0.03 x Gauss 8 px at 1920 px height). The halo is ~4x the
  sky at mag 1.3, ~1x at mag 2.8 and gone by mag 4, so size follows magnitude.
- Sample a moving point's trail at least once per pixel of motion: 12 samples over 4 min gave a dotted line at 1080 px,
  48 a smooth fading tail.
- Align a stacked path on the sky you show, at a moment chosen so both ends of the path stay in frame. Aligning on the
  last moment threw the newest end out of the frame.
- Two labels meet when the hero passes a named star (Regulus at 0.9 deg = 24 px apart). Keep the hero's label fixed and
  move the star's label up-left, with a leader line, whenever it is within 90 px of the hero.

## 3o. A night lit by a new point source (nearest-star black-hole look-dev, 2 comp rounds, 2026-12-11)
- TESTED: a sky lit by a source in frame is NOT blue near it. Single scattering with clean-air aerosol (tau 0.05,
  g 0.72) gives B/R 1.1-1.35 within 45 deg of the source and ~2.2 at 75-105 deg; a frame that looks toward the source
  came out grey. Colour the LIGHT by the source's spectrum, not only the sky model: a ~25,000 K flare (TDE_RGB
  0.82/0.95/1.35, B/R 1.65) multiplies sky, sky-on-ground and direct light, and only then the night turned blue.
  (This is the test of the STUDIED "tint in the comp" line of tde-look.md; that note's colours are for 30 kK, this
  comp used ~25,000 K.)
- TESTED: for "night turns bright" stories keep a night exposure: expo ~ La^-0.80 (not the eye's ~0.69). From 2e-4 to
  1,700 cd/m2 the sky goes from near-black to a mid slate blue (display ~0.3), never to grey day; day shots keep 0.69.
  (La = the adaptation luminance in cd/m2; targets by case: lookdev-skies.md, table "Eye adaptation targets used in
  the cases".)
- TESTED: a sky that is linear in the source's illuminance (bh_sky.point_sky) is computed once per view at 1 lux and
  scaled per frame; the static star layer too. Only the point, its glare and the lake mirror change per frame.
  (bh_sky is a helper script of that video: project file, not bundled.)
- TESTED (bug, 215 px in one view): Lanczos-resized mask plates ring below 0 at edges; a distance channel divided by a
  near-zero mask sum then gives exp(+huge) = inf and NaN pixels (black specks on cloud edges in JPEG). Clip every
  resized mask to [0, 1] and distances to >= 0, or resize masks bilinear; check np.isfinite on the first HD frame.
  (CORRECTED 2026-12-12 by camera-finish 3l, Tanis seiche: "or resize masks bilinear" is NOT a fix. DATA plates
  (distance, class masks, ids) are resized with NEAREST only, never Lanczos or bilinear: interpolation blended a
  3 m stem's distance with the 200 m bar behind it. Only colour plates are filtered. The clip to [0, 1], distances
  >= 0 and the np.isfinite check on the first HD frame stay.)
- TESTED: a still lake = the composited image mirrored about the horizon, sampled at the projected mirror direction
  (exact for distant land and sky), times Schlick Fresnel (0.02 + 0.98 (1 - sin|alt|)^5), plus 2 px of anisotropic
  ripple noise (finer toward the far shore). The specular point itself is often off frame: at 36 deg up with a frame
  bottom at -27 deg its reflection is not in shot - do not fake it.
- TESTED (trap): a "full Moons" counter is the promise device for a brightening: Day 1 brighter than Venus -> 10,000
  full Moons exactly when the voice says "ten thousand times" -> 48,000 at the peak. The counter must agree with the
  narration at the moment the number is spoken.
- TESTED (probe v1, a lake under far mountains): a ridged-noise range (5 octaves, amplitude near the hero spires'
  height) rendered as a picket fence of equal teeth, doubled by the lake mirror. Check the horizon silhouette BEFORE
  Blender: for each azimuth take the max elevation angle over the far distances of relief() minus the curvature drop
  (scripts in the video folder: skyline.py, numpy only, seconds per variant; project file, not bundled). Fix that worked on the silhouette: fewer
  ridged octaves at a lower frequency, a broad azimuth envelope (0.65-1.0) for massifs and saddles, and only 2-3 hero
  spires, grouped, not evenly spaced. (Render check pending.)

## 3p. A historical sky, a crescent beside a dazzling star, a telescope zoom (1054 supernova look-dev, 2026-12-11)
- TESTED: astropy has no UT1 before 1962 and its builtin ephemeris (erfa epv00 + moon98) is good from ~1000 AD. For a
  medieval dawn compute the Sun and Moon at TT = UT1 + dT yourself (dT ~1,290 s in 1054, Espenak-Meeus, +-100 s) and
  rotate to the horizon with your own GMST + IAU 1976 precession; make the Moon topocentric (subtract the observer
  vector: the parallax is ~1 deg near the horizon). Our pair came out 3.3-4.3 deg apart vs the published ~3 deg.
- TESTED: "today" is not the same calendar date with the old sky: precession moved the Crab 13.5 deg along the
  ecliptic in 970 years and the Julian date is 6 days off the Gregorian, so on 11 July today the star is lost in the
  twilight. Show "today" as a dark winter night with the Sun opposite the target (zodiacal light ~ gegenschein).
- TESTED: a thin crescent (8 % lit, mag -7) through a global tone map or log compression shows as a FULL white disc:
  its earthshine (1/2,000 of the bright limb) still clips. An eye adapts to the Moon: map the Moon's own range with a
  gamma ~0.48 to a peak ~3.2 (2,000:1 -> ~40:1), then a small glow. Crescent and ashen disc both read at 15-30 px.
- TESTED: a dazzling point (mag -6 at night = 10^5 x the sky per pixel) = a hard core whose peak grows with sqrt(flux)
  (capped) + three Gaussian glows (2, 6.5, 22 px at 1920) with an amplitude ~ log(flux); a 30-px glow at full weight
  read as a fuzzy Sun, not a star. In daylight the same star needs a 1.3 px core and a ring to be found on a phone.
- TESTED: a faint star field kept inside a radius (for a zoom) is a visible grey DISC when thousands of sub-threshold
  stars are summed at a wide FOV. Gate it by FOV (fade in below 2.5 deg). Draw magnitudes from real counts: N(<V)
  rises 0.3 dex per magnitude in the galactic plane (5 % brighter than V 11.7 in V 7-16); our first power law gave
  82 % bright stars and a "polka dot" field.
- TESTED (bug): refraction must be the same for every layer. Stars were lifted by refraction and the nebula texture
  was not: at alt 13 deg (3.3') and a 0.3 deg FOV that is ~500 px; the nebula sat at the frame bottom. Sample extended
  textures along the true (unrefracted) ray.
- TESTED: a telescope zoom = log FOV (32 -> 0.3 deg over 3 s), the target slides from its frame-0 spot to y ~0.42,
  exposure boost x40-60, and the sky glow subtracted per channel with black = 1 - 1.2/boost (the background stays at
  night level; a grey "black" or a neutral subtraction from a blue sky turned the field olive).
- TESTED: a procedural supernova remnant that reads as the Crab: blue-white synchrotron as a Gaussian (sigma 0.62 of
  the ellipse) fading before the edge, a filament cage of warped-noise ridges, radial only away from the centre (radial
  sampling everywhere draws rays from the core), integer angle repeats with grid-wrap (else a seam at +-180 deg), a
  ragged edge where fingers poke out, [O III] green only in the outer half. 3 rounds: emoji-blob -> flames -> remnant.
- STUDIED -> used: rock art in a twilight frame faces away from the dawn glow and drops to silhouette; lift the near
  rock (distance < 12-60 m from the mask pass) x2.5 like an eye looking at it, keep the sky exposure.
- TESTED (probe stills 12-11): with the zoom's x40-60 boost the field stars swelled into golden balls that fought the
  nebula. Star reduction, as astrophotographers do: the star layer gets only boost^-0.5 of the stretch (and less
  seeing blur), the nebula keeps all of it.
- TESTED (stills): a 5-s daylight shot of an empty blue sky with one faint point is dead air. A dark foreground
  silhouette in a lower corner gives the place at a glance (a Song-hall eave: tile ends along a sweeping edge, a
  sky-lit fascia, the corner projecting free over the sky, a wind bell on a chain) and the star stays the only object
  in the sky. A straight cut from the corner down read as a blade; bow the hip line.
- TESTED (probe v1): a block modelled as a smooth superellipse column with a faint ripple read as a loaf of bread.
  Sandstone needs a boxier plan (exponent ~4.5), bedding layers 0.45-1.1 m set back/out by a few % with eroded notches
  at their base, and fractured corners; a bare floor read as a beach - scatter dark sage tufts. (Render check pending.)

## 3t. Night skies that survive YouTube compression (study 9, Hawaii 1859 chapter, 2026-12-12)
STUDIED: CAMBI (Netflix banding index, arXiv 2102.00079; in libvmaf: `-lavfi libvmaf=feature=name=cambi`; 0 = none,
~5 = visible); banding hurts perceived quality most in dark flat areas and PSNR/VMAF miss it (arXiv 2202.11038);
GoT "The Long Night" (2019): a fine dark master still broke into blocks on streams.
TESTED (synthetic sky + 2 real chunks, encoded like YouTube: H.264 3 Mbit/s and VP9 2 Mbit/s at 1080p):
- Judge a night AFTER the encode, never in the master: per-frame grain scored 0.07 in the master and 13.3 on VP9
  (worse than dither only, 11.7). The encoder chases changing noise, then smooths it and the bands come back.
- Grain that holds still is texture to the codec: static grain 0.32 (H.264) / 7.0 (VP9); one pattern held 12
  frames 0.47 / 6.5, as good as static and still alive. On the real Hawaii chunks held-12 grain cut CAMBI
  5.5 -> 1.4 and 4.5 -> 0.8 (H.264), 12.4 -> 5.8 (VP9), keeping 83-90 % of the stars.
  Recipe: rms 2.5 levels, 1.5 px clumps (gaussian), weight max(4L(1-L), 0.35), new pattern every 12 frames, TPDF
  dither, round (do not truncate).
  `scripts/held_grain.py` applies this recipe to a file or, imported, to float frames; `scripts/av_check.py --cambi` measures the banding after a YouTube-like encode.
  As the two scripts do it: one grain pattern added equally to R, G and B (a luma grain, no chroma grain), L = the
  Rec.709 luma of the display-referred frame; TPDF dither of +-1 level; the CAMBI test encodes are H.264 3 Mbit/s
  (--vp9 adds VP9 2 Mbit/s), --len seconds (default 10) from --at; the target is CAMBI < 5 on H.264; it needs an
  ffmpeg built with libvmaf (without it the check says "not measured").
  Commands, from the scripts' own usage lines:
  python -I scripts/held_grain.py IN.mp4 OUT.mp4 [--from SECONDS] [--rms 2.5] [--clump 1.5] [--hold 12] [--floor 0.35]
  python -I scripts/av_check.py VIDEO --cambi [--at SECONDS] [--len SECONDS] [--vp9]
  This section is the tested grain rule for a dark sky that must survive the encode. Other grain numbers in the
  skill are general finish grain or STUDIED advice and do not replace it: camera-finish 3a (sigma ~0.9-1.6 px),
  grade.md (>= 0.5 code sigma; 2-4 codes), values-color.md ("dither or add grain").
- Held grain needs a locked camera; on a moving shot the still pattern slides like a dirty window (move it with the
  background or use a brighter grade instead).
  (A 2D push in post: add the held grain BEFORE the push so that it moves with the picture, long-video 3r++.)
- A dark lift bands less on VP9 (2.4) but turned a deep red aurora pink and the sky milky grey: a lift is a grade
  decision checked by eye, not a codec fix. Beauty first: no lift on that chapter.
- Prove test variants differ (cmp / hash) before reading a table: a branch bug gave two "different" rows identical
  files. Notes: learning/2026-12-12-dark-scenes.md (project file, not bundled).
