# Look-dev cases: a big world, rings or an eclipse in the sky over a landscape

Read when: a giant planet/moon/rings/eclipse over ground; keeping several shots in one world; high clouds in an alien dusk.
Moved verbatim from SKILL.md v0.30.0 (2026-12-12); section numbers kept, so old
cross-references like "section 3d" still point here. Sections:
- 3e. One world for every shot (art pass on a two-shot sky Short, 2026-12-10)
- 3f. Architecture under the sky (art pass on a temple-interior eclipse Short, 2026-12-10)
- 3g. A giant object low in the sky over a landscape (look-dev of a rogue-planet pier Short, 2026-12-10)
- 3j. A giant world eclipsing the Sun over a lava plain (look-dev of an Io Short, 11 probes, 2026-12-10)
- 3k. Under Saturn's rings, above the clouds (physics + look-dev of a winter-day Short, 2026-12-10)
- 3m. A point Sun, a giant fixed moon and a thin blue haze (Pluto look-dev, 12 probes, 2026-12-11)
- 3q. A sky lit by giant rings: horns, Earth's shadow with a refracted rim, fireworks (rings New Year look-dev, 2026-12-11)
- 3w. Mars twilight wave clouds: ripples, veils and iridescence (study 12, 2026-12-12, look not finished)

## 3e. One world for every shot (art pass on a two-shot sky Short, 2026-12-10)
TESTED (each fix looked at on a contact sheet before/after, at full size and at phone size):
- Build the sky ONCE as a function (altitude, azimuth from the light) and feed it to every shot: the telephoto comp,
  the wide comp and the 3D render's world. A separate Blender sky per shot never matched the comp at the cut.
  Hand it to Blender as an equirect FLOAT image in the comp's own units (world strength 1, plates in comp units, so no
  per-shot gain). Blender's equirect: u 0.25 = the camera axis (+Y), u grows towards +X, v = 0.5 + elevation/180,
  pixel rows bottom-up (measured with a test image, not assumed).
- Twilight sky palette: 8-9 stops by altitude whose neighbours sit close in hue (gold band -> orange -> rose -> lilac
  -> blue). Jumping straight from orange to blue goes through a grey "muddy mauve". Away from the light, cooler and
  darker (weight exp(-(daz/55 deg)^2)).
- Distant land as silhouettes with aerial perspective: transmission exp(-d/V), V ~40 km for a clean polar sea, haze
  densest at the sea surface, Earth-curvature drop (R_eff = 7/6 R). Three distances (10, 25, 45-70 km) give three
  value steps for free. Near black mountains in a wide shot read as cut-out pyramids, and their reflections in calm
  water turn into black striped boxes: remove them or push them into the haze.
- A thin cloud deck projected on a plane 7 km up (perspective shrinks it to the horizon), streaky, fading out below
  2-6 deg altitude, lit warm near the light and pink far from it, slightly BRIGHTER than the sky behind. Too dim =
  grey dirty smudges.
- A self-luminous subject drawn flat looks like a sticker: limb darkening (I = 1 - 0.6 (1 - mu), mu from the local
  thickness), a 10% cooler edge, a soft aureole of several gaussians instead of one tight white ring. The brightest
  pixels belong to the hero light; a gas gain that pushes it to lemon-yellow white loses the colour.
- Atmospheric seeing on a telephoto: per-row horizontal shift, a new pattern each frame, rms ~0.002 deg. Twice that
  tears notches into the disc edge.
- Lighting a 3D foreground by a drawn sky object: a key sun lamp from the object's centroid (angle = its size, energy
  in comp units, invisible to glossy) plus a glossy-only emissive billboard at the drawn radiance, so the water and
  wet sand reflect exactly the arc you drew.
- Wet sand: a flat film (no bump, roughness ~0.03) with ragged edges reads as wet; a bump on it reads as a road and a
  dark core as a crack. A rivulet curving into the sun glitter is a free leading line.
- Eye adaptation after a white-out starts WITH the white-out, never before it: starting it 0.6 s early darkened the
  scene just before the flash and killed the build-up.
- Text over a white-out: outline strength follows the brightness under the text.
- The 3D probe got 10x faster (6 min -> 11-40 s at 540x960) by dropping the near mountains: cut what the eye does not
  need before buying samples.

## 3f. Architecture under the sky (art pass on a temple-interior eclipse Short, 2026-12-10)
TESTED (four camera probes and before/after composites, looked at on contact sheets; references studied, not reused):
- Looking steeply up a colonnade ALONG its beams makes "balusters": column -> capital (reads as a ball) -> beam (reads
  as a stem) -> the capital behind (a disc). Turn the camera so the beams CROSS the columns (diagonal or across the
  hall); then capitals, beams and window grilles read as a building at once.
- Check the real dimensions in a source before "fixing" proportions from photos: from below, a 5.4 m capital on a
  3.3 m shaft (1.6x) looks 2x wider (perspective). The shape was wrong (bell flare too steep, no rim), not the size.
- A probe that looks much darker than expected: check the encode path first. Our low-res probe path skipped the
  sRGB step and showed linear values (~2x too dark) for a whole round of wrong "relighting" ideas.
- Eye-model exposure with a big foreground: in daylight weight the adaptation to the subject (stone, w 0.65), in
  near-darkness take it from the open sky. A dark foreground otherwise lifts a twilight sky to pale lilac.
  Measured on real wide totality footage: zenith sRGB ~(0,6-10,30-44) navy; the orange horizon band fills only the
  lowest 5-8 % of the sky and turns pink and wider just before the light returns; second contact takes ~4 s.
- A long dark hold (6+ s) needs a change the eye believes: dark adaptation (sensitivity ~ (1 + t/60 s)^0.6) slowly
  pulls the scene out of the dark, plus the returning horizon light before third contact.
- Stone in sun: saturated orange-gold (linear base ~0.50,0.29,0.13 - 0.66,0.42,0.21), not beige; shaded faces stay
  warm and mid-bright from bounce. A mild contrast curve (1.12 around mid grey) reads better than Reinhard alone;
  1.25 crushes the night frames.
STUDIED (Gleb Alexandrov lighting lesson): "a little light and a lot of darkness" - kill the even ambient, add pools
  of near-parallel light (area light, small Spread), angle them so shadows fall towards the camera, make them hot so
  their coloured bounce fills the rest; a noise texture on the light through the Reflection vector breaks it up.
STUDIED (a 10M-view first-person eclipse video): viewers remember sensations in order - light fading ~17 min before,
  a cold wind, razor-sharp shadows at ~90 %, "sunset in every direction", the corona, a planet beside it.

## 3g. A giant object low in the sky over a landscape (look-dev of a rogue-planet pier Short, 2026-12-10)
TESTED (four rounds of 540x960 probes and comps, each looked at on a contact sheet; numbers measured, not guessed):
- Cycles units, measured in Blender 5.3: a Sun lamp of strength 1 lights a white diffuse plane to 1/pi; a world of
  radiance 1 lights it to 1.0. So if the comp's sky is in cd/m2, a key plate (sun strength 1) x illuminance in lux is
  cd/m2, and a dome plate rendered with that same sky as the world (strength 1) needs no scale at all.
- Render one dome plate PER SKY STATE: one dome reused for darker nights made the sea brighter than the sky.
- 135 mm in 9:16 sees only ~15 deg of height; with the horizon at 0.62 the whole sky in frame lies within ~10 deg of
  the horizon. A zenith-to-horizon gradient designed for 0-90 deg never shows: design the sky for the frame's band.
- Long lens beside a pier/jetty/road: offset the camera sideways until the near end leaves the frame far out
  (enters at y = dx / tan(yaw + half FOV)); with 11 m at 135 mm the pier entered at ~106 m and read as a thin
  diagonal to its end, instead of a wall of piles over half the frame.
- Extinction for a clear sea-level night: k = 0.10 / 0.15 / 0.25 mag per airmass (R / V / B). At 2 deg (airmass ~20)
  red/blue ~15x = peach-gold. k_B = 0.38 gave ~100x, a cartoon orange.
- Wet sand vs water: Principled roughness 0.28 on flats reads as water, 0.50 as wet sand. Make pools a separate mirror
  mask (noise + a channel), placed relative to the WATER level of that shot, not to absolute height.
- A bright disc (planet, Moon) needs local adaptation to show its bands, but a separate exposure for the disc draws
  a dark ring at the edge. What worked: an exposure MAP (global level in the sky, the disc level on the disc) softened
  only INWARD and applied to everything in that area, the foreground silhouettes in front of the disc included.
  What failed: using the sky without the foreground as a floor (it erased the pier in front of the disc).
- Shade the anti-aliased edge pixels of a limb-darkened disc half a pixel inside the rim; at the rim itself the
  brightness is 0 and every edge pixel goes dark (a ring).
- Before "fixing" a dark edge, compute it: a phase angle of 8 deg leaves a night sliver R(1 - cos 8) = 2 px on a
  410 px disc, which is real (a Moon one day from full).
- Eye glare (a tight core + a wide faint skirt) only from foreground plates (lamps, glitter on water); stars put
  through the same glare turned into cotton balls.
- A procedural Moon reads at 40-120 px if the maria sit at their real selenographic positions, are UNITED (max, not
  multiplied) with ragged noise edges, and Tycho's rays are soft and short; round separate blobs read as a toy.

STUDIED (12-11: Gurney's seven moonlight tips, day-for-night guides, night-painting tutorials; learning/2026-12-11-moonlight-night-grade.md):
  a moonlit land reads cool grey and LOW chroma (our rod model already does this), shadows unified into one family
  and lifted (crushed black shadows give a fake night away), the whole frame NOT too dark (median ~25-32 L*), the sky
  a mid value above the darker land, darkest darks in the foreground, pale moonlit stone the lightest land, warm
  practicals (windows, fires, lamps) the one accent; bright green foliage betrays a fake night (olive grey-green ok).

## 3j. A giant world eclipsing the Sun over a lava plain (look-dev of an Io Short, 11 probes, 2026-12-10)
- TESTED: a giant body near the Sun, seen from a moon at a finite distance, is a hair-thin crescent; its night side
  is NOT visible against the glare. It becomes the subject only once the Sun is gone and the eye dark-adapts: then it
  is a black hole in the stars. That needs stars down to mag ~7.5 (~0.7 per square degree) and a faint Milky Way
  (~21 mag/arcsec2 = 4e-4 cd/m2); with stars to mag 6.8 alone the 20 deg hole did not read.
- TESTED: adapt the ground and the sky separately once the Sun is hidden (the eye looks up and adapts to the sky).
  Ground target = max(geomean, 3 % of the p99.5 crack luminance, 0.8 x mean): the geomean of a dark plain blew the
  lava into a white band at the horizon, and the geomean of half dark flow / half sulphur turned the sulphur to snow.
  Sky target = the sky's geomean with a floor of 0.02 cd/m2 and 1.5 % of its p99.9 (a lit haze ring or plume holds
  it up), dark adaptation tau ~6 min of story time: the stars come out gradually, as they would. Blend the two
  exposures per pixel with the plate alpha.
- TESTED: from an eye 1.7 m up, everything past ~40 m squeezes into the 2 deg under the horizon. A ground feature
  that should read (a lava flow) must start 4-8 m away; at 35 m+ it was invisible.
- TESTED: a boundary that runs through the viewer projects as a VERTICAL line on screen and splits the frame in two.
  Use a band that meanders toward the subject (a lava river leading under the eclipse point: a leading line).
  Domain-warp the band coordinate (|y - yc(x)| / w + fbm); adding fbm to a 0/1 field and thresholding left perfectly
  straight edges, because the noise never crossed the threshold gap.
- TESTED: grazing specular on dark rough basalt read as water against the light; Specular 0 on the flows. Even a
  6 cm step between flow and plain drew a dark rim line at a 3.5 deg Sun: no step at all.
- TESTED: hide the Sun behind the moon's own horizon (light x clip((alt + r_sun) / 2 r_sun)); without it the ground
  was sunlit before sunrise. A volcanic plume 450 km away: the horizon drop d^2 / 2R = 56 km hides its stem, only the
  dome shows ~5 deg up, and its top is sunlit before YOUR sunrise (it stands ~13 deg closer to the subsolar point): a
  glowing dome in the pre-dawn dark. Keep its radial rays faint (+-18 %): +-40 % read as a barcode / jellyfish.
- TESTED (speed): HD plates 1080x1920 at 64 spp, a 1500x700 terrain grid + 180 rocks: ~3 min per sun plate on the
  Pentium (-t 3); the emission-only lava pass ~2x that.
- STUDIED (phrase check, public YouTube search read in the in-app browser when the paid search API is out of
  credits): "Jupiter swallows / swallowed" is the cartoon planet-balls genre (1 M-view "what if Jupiter swallowed
  Earth"); a precise verb ("eclipses") keeps the title out of that audience and is what people search.
- TESTED (comp speed, Tunguska): compute expensive elements (trails, glows, dust) only inside a bounding box of where
  they can be; 4 stills dropped from minutes to 15 s. A seam from np.roll streaming disappears with map_coordinates
  zoom-streaming of one big noise texture.

## 3k. Under Saturn's rings, above the clouds (physics + look-dev of a winter-day Short, 2026-12-10)
STUDIED (Cassini/JPL releases PIA02241, PIA07551, PIA08948, PIA08253, PIA17176):
- The rings' UNLIT face looks like a photographic negative: the dense B ring dark, the thin C ring and Cassini
  Division glowing, A in between. Model per radius: I/F = (w P / 4) mu0/(mu0 - mu) (e^-tau/mu0 - e^-tau/mu)
  + Saturnshine ~0.003 x albedo x (1 - e^-tau/mu); a 5 km tau profile with the real gaps (Maxwell, Colombo,
  Huygens, Encke, Keeler) gives the fine banding for free.
TESTED (numpy renders + calculation):
- In daylight the rings are faint, like the Moon by day; they become the subject only in ring shadow: dark sky,
  stars, a glowing arch. Build the drama around the shadow, not around noon.
- Find the day before the look: scan latitude x solar declination for the sequence of rings in front of the Sun.
  At 40 S, declination 24: the Sun rises behind the B ring (65 min of dark day), rides the Cassini Division for
  108 min around noon (T 0.5-1.0), and goes back behind B 65 min before sunset.
- Average sunlight over the Sun's DISC, not its centre: at the B edge a point sample jumped 0.006 -> 0.78 in 15 s,
  but the 0.056 deg disc covers ~190 km of ring (80,000 km away, stretched by 1/sin 24 deg) and the line to the Sun
  crosses the edge at ~154 km/min, so the true switch takes ~65 s. The same averaging (plus smoothing only the
  invented sub-150 km noise of the tau model) stopped a 17 %-per-frame strobe in a 4.7 min/s timelapse.
- Through the B core (tau 4.5, slant x2.5) the Sun is ~1.6e-5 of itself: magnitude ~ -10, a brilliant star in the
  dark ring band. Through the thinner parts of B it is a dim sun (T 0.005-0.008). "Almost no light" is true;
  "no light" is not.
- The ring-shadow edge on the clouds is a near east-west line that moves ~2 km/s across it (the planet turns
  under a pattern fixed to the Sun at 7.4 km/s). Looking north at the Sun, the light arrives from BEHIND you and
  runs across the deck to the horizon in ~11 min; the high air is lit before the deck, like twilight overhead.
  Ray-march the ring transmission at every scatter point and every surface hit and these effects appear by
  themselves.
- 1-bar air: Rayleigh tau ~0.22 at 550 nm (H2 column 2.5e30 /m2 x ~1e-31 m2) + haze; near the deck extinction
  e-folds in ~100 km, so beyond ~100 km everything goes milky. That is physics: keep a strong foreground.
- A Lambert direct term already has n.l in it; multiplying it again by sin(sun altitude) made our noon dim and flat.
- Cloud tops as a heightfield: round sqrt-domes read as rocks. Warped Worley domes (height x0.6, edge exponent
  0.7) inside a cluster mask, puffs everywhere, rare tall towers read as cloud. Backlit tops need a silver-lining
  term (Henyey-Greenstein g 0.75 x grazing^4); without it every cloud facing away from the Sun is a dark rock.
- Dome light measured, not guessed: integrate the sky and the glowing rings over the hemisphere (irradiance on a
  horizontal plate) and scale the sky part by the local ring transmission. The ring glow alone lights the deck at
  ~5e-4 of full sunlight.
- Exposure for a day that swings x130: per-frame eye adaptation La = max(geomean, 0.07 p99.5, 0.6 x clipped mean),
  filtered causally in log luminance (brightening tau 0.45 s, darkening 1.6 s, reset at cuts), so a burst flashes
  white and settles and a switch-off sinks into black before the arch emerges.

## 3m. A point Sun, a giant fixed moon and a thin blue haze (Pluto look-dev, 12 probes, 2026-12-11)
TESTED on our own comp (sky in numpy, ground from Blender plates, eye adaptation):
- A Sun that must read as "a blinding star", not a disc: put its whole flux in a ~1 px splat, then CLAMP before the bloom
  (L x expo <= 40). Unclamped, a 1e7 cd/m2 pixel through an 18 px bloom made a flat white 14 px disc = a full Moon.
  The glare is the eye's: a veil ~0.10 E / theta^2 (theta in deg, E in lux) plus a ciliary corona of thin radial
  streaks (0.05 E C(phi) / (theta^2 + 0.15), fading out by ~7 deg). The streaks show over dark ground, not over sky.
- Squeeze a bright disc for the eye with ONE factor over the whole disc. A per-pixel blend (compress only the bright
  pixels) is not monotonic: it painted a bright rim along Charon's terminator.
- Adapt to the geometric mean of the WHOLE view: a black day sky lets the ground look normal; a bright twilight sky
  holds the eye down and the land falls to silhouette, as it should.
- Rods: desaturate only below ~0.0003-0.012 cd/m2. With the old 0.001-0.1 a 0.01-0.03 cd/m2 twilight haze went flat grey;
  now it stays deep blue (mesopic vision keeps some colour down to ~0.005).
- Do not modulate a haze in altitude to fake "layers": with log-spaced ray samples it painted horizontal bands, and
  thin layers are invisible from the ground anyway (seen edge-on only from space).
- Place the sunset first: the Sun set behind a 1.3 km ridge at ~10 deg altitude until we moved the ridge 23 deg aside.
  Compute the setting azimuth, keep the horizon clear there; a 2 km horizon (small world) is the drama.
- Forward-scattering haze (two-lobe HG, g 0.85 / 0.45) gives a large blue aureole round a high Sun and a blue dome
  over the setting point: the whole "blue sunset" needs no tricks.
- Physics that became the story: where the Sun only dips ~20 deg at midnight, high haze (> R(1/cos 20 - 1) = 76 km on
  Pluto) stays sunlit all night: a blue twilight with only stars brighter than ~mag 3-3.5, not a black starry sky.
- Phrase check caught a 9-day-old Short with nearly our title and our "the Sun is just a dazzling star, dusk" line.
  Search the title AND each narration line's key image; retitle by the angle only we have (here a whole day and night).

## 3q. A sky lit by giant rings: horns, Earth's shadow with a refracted rim, fireworks (rings New Year look-dev, 2026-12-11)
- TESTED (geometry): compute the view before writing the script. From 34 S at solar midnight in late December, Earth's
  rings are not an arch with a black bite: the lit parts are two HORNS rising from the E and W horizons, and Earth's
  shadow takes the whole middle (az -45..+45). The shadow edge on the sky runs nearly PARALLEL to the ring bands (from
  az 50 / alt 4 on the B ring to az 23 / alt 31 on the A ring), so the coloured rim is a thin line along each horn's
  inner side. Our first script and description were wrong on all three counts.
- TESTED (photometry): lit-face I/F = w P(alpha)/4 * mu0/(mu0+mu) * (1 - exp(-tau(1/mu0 + 1/mu))). At grazing view the
  B ring saturates (uniformly bright; structure only in low-tau rings and gaps). Backscattering phase law
  P = 6.5 exp(-(alpha - 20)/50) gives 3,000-12,000 cd/m2 for the horns and ~300 lux on the ground: sunset, not "a
  cloudy afternoon". Check every brightness claim in the script against the numbers.
- TESTED: Earth's shadow on a distant screen = Sun's disc (penumbra) + refraction beta(h) = 0.0204 exp(-h/7.5 km) +
  limb Rayleigh, aerosol, ozone (Chappuis) and clouds below ~12 km + defocusing. The edge reads lilac (ozone), then
  copper, then deep red ~100 km inside (0.7 deg on the sky). Aim the telephoto at the rim/B-ring crossing.
- TESTED: add our own air in front of a giant sky object: Kasten-Young air mass + ozone air mass turn the horn feet
  gold -> orange (the biggest beauty win), and the sky glow the object causes (89 cd/m2 low, 10 at the zenith) makes a
  shadowed part VANISH into twilight rather than go black. Opaque parts still hide the stars (cov = 1 - exp(-tau/mu)).
- TESTED: sub-pixel ringlets alias into dotted lines; 4 radial sub-samples per pixel only made dashes. Filter the
  source instead: a mip chain of the tau profile (Gaussian sigma 0.5 x the pixel's radial footprint, from the gradient
  of the hit radius on an 8x coarse pass) gave a clean thread.
- TESTED: one log shoulder for sky + rings put every ring at sRGB 0.92-0.95 (a flat cream slab). Split the curve:
  below 120 cd/m2 the blue-hour sky curve 0.27 (Y/95)^1.1; above it yk + (0.97 - yk)(0.35 q + 0.65 q^1.8),
  q = log(Y/120)/log(25,000/120); plus clarity (log Y minus its 5 px blur, x0.9) only above ~300-1,500 cd/m2.
- TESTED: point sources in a bright twilight sky vanish when their flux is spread by a 0.7 px Gaussian (Jupiter at
  -2.6 came out at the sky's level): use the eye's point-source contrast (gain ~10, a faint 3 px glow).
- STUDIED -> used: fireworks at 1 km: shells burst at 250-350 m and open 150-220 m wide (v0 ~100 m/s, drag tau ~1 s),
  0.24 s streaks (eye + shutter), willows 0.8 s, ~25,000 cd per star so they read as colour; the reflection mirrored in
  the water with a vertical ripple smear; the sound arrives ~3 s after the light (343 m/s) with an echo off the far
  shore. A clock counter (23:59:44 -> 00:00:00) is the promise device; the glimpse shows 00:00:02 "2027".

## 3w. Mars twilight wave clouds: ripples, veils and iridescence (study 12, 2026-12-12, look not finished)
STUDIED (viewed only, nothing reused): NASA/JPL PIA24645 (Curiosity Navcam 2021, water-ice noctilucent clouds),
PIA25739 (2023, CO2 clouds, the first Martian sun rays), NASA's 2025 sol-4426 clip (~480x), iridescence (atoptics, WMO
atlas). Notes, probe and stills: learning/2026-12-12-mars-wave-clouds.md.
- What the photos show: a broad field of PARALLEL wave ripples (gravity-wave billows); thin bright crests with a
  sawtooth profile (sharp bright edge, soft fade), broken into segments, brighter toward the Sun, the field fading at
  its edges, no clumps. CO2 clouds add a thin luminous veil over most of the sky with thread-like ripples and pastel
  pink / pale-green patches tens of degrees wide (not rainbow stripes) plus crepuscular rays.
- Physics: CO2-ice clouds at 60-80 km shed white plumes that fall to ~50 km and evaporate; water-ice clouds near 50 km
  move the opposite way; only the CO2 clouds are iridescent. Iridescence needs uniform small particles: colour within
  ~10 deg of the Sun (up to ~40), banded along cloud edges where the particle size changes.
TESTED (probe on the Long #1 Mars dusk, 3 rounds, eyes on each):
- A strong domain warp (6.4 cycles across a crest) = an Earth storm sky with white "lace"; warp 0.6 cycles = ripples
  read like PIA24645 but too regular (washboard, sand dunes); a 0.7-cycle small-scale warp + a second set at +38 deg =
  camouflage / lichen.
- Rule: ripples read only while the small-scale crest warp stays under ~1/4 wavelength. Break regularity with breakup
  along the crest and slow large-scale bending, not crest wobble. A second set must be nearly parallel (~+12 deg,
  wavelength x1.15, low weight) to give beats, not a cross-hatch.
- Crest profile (1 - exp(-s/0.02)) exp(-s/0.12); fade crest contrast by cycles per pixel (anti-alias); colour on a
  pink <-> green axis only on thin parts near the Sun. Earth stayed visible through the veil in every round.
- NASA's clip runs ~480x, consistent with 3v (53x reads still, 170x moves).
- TO DO: round 4 (nearly parallel second set, softer patch edges) and the owner's look before it goes into the chapter.
