# Look-dev cases: airless ground, sunrise without air, ejecta as a dust medium

Read when: airless bodies (Moon, Mercury, asteroids), grazing Sun, corona/zodiacal light, eye-glare veil, impact ejecta, moving body over plates; also a ground-POV event on Earth WITH air (3x).
History: moved verbatim from SKILL.md v0.30.0 on 2026-12-12; section ids were kept, so a bare "section 3d" anywhere in this skill means the section with that id (the core's index says which file holds it).
Sections:
- 3h. Airless cratered ground at a grazing Sun (study + numpy exercise for a Mercury Short, 2026-12-10)
- 3i. Sunrise without air: corona + zodiacal light, eye glare, the horizon as an occulter (2026-12-10)
- 3x. A ground-POV event on Earth WITH air: skyline elevation, Sun lamp against Sky Texture, grass, witness, flash comp (Tunguska look-dev, 8 probes, 2026-12-10)
- 3s. Ejecta as a sunlit dust medium; a moving body over static plates (DART hybrid, 7 comp rounds, 2026-12-11)

## 3h. Airless cratered ground at a grazing Sun (study + numpy exercise for a Mercury Short, 2026-12-10)
STUDIED (a 2-min Geometry Nodes moon-surface tutorial read from captions and frames; a 52k-view competitor Short):
- GN crater: Voronoi distance -> Subtract 0.1 -> Map Range 0-0.2 -> Float Curve (bowl rising to a small rim peak, the
  plain ~0.93) -> Vector Multiply (0,0,s) -> Set Position; noise mixed in (Linear Light, low) for ragged rims; 2 more
  smaller/weaker Voronoi layers; Store Attribute(position) to reuse the same field in the shader (Color Ramp, 2 bumps).
- The competitor's mistakes to avoid: ground glowing BEFORE sunrise (no air = no skylight), camera lens flares and
  rainbow rings on an "eye" view, a tiny Sun, overexposed white ground after sunrise, 8 s of text on black at the start.
- Checked numbers: simple-to-complex crater transition ~8-12 km on Mercury (MESSENGER altimetry ~8 km; another study
  11.7 +- 1.2 km), ~16 km on the Moon (scales inversely with gravity).
TESTED (numpy heightfield, 3 look-and-fix rounds against low-Sun orbital imagery in memory):
- Diameters from a Pareto with alpha 2 (N(>D) ~ D^-2), biggest first, simple profile (bowl ~0.2 D, rim ~0.04 D,
  ejecta ~r^-3), random wear (shallower, softer, raggeder): reads as a real crater plain.
- Round 1 failures: fine fbm (beta 2.2) = "orange peel"; angular rim noise 6-9 % = polygons. Fixes: rolling plains
  from fbm beta ~3.2 (metres) + very weak fine regolith; rim raggedness 1 % for fresh craters, up to 6 % only when worn.
- Shadows: horizon scan along the Sun azimuth (cumulative max minus px*tan(alt)); fill = ~3 % of the mean lit radiance
  times the lit fraction (bounce from sunlit ground), not black and not a constant.
- At Sun 1 deg ~80 % of a cratered plain is in shadow, at 3 deg ~50 %, at 8 deg ~20 %: at sunrise only rims and crests
  light up first; that IS the shot.

- TESTED in Blender (ground POV 1.7 m, 20 deg lens into a 0.6-6 deg Sun, 7 probes of 25 s each at 540x960; all tested render costs in one list: references/blender.md 3):
  - A view-adapted grid (log-spaced along the view, ~1400 x 520, wedge a few degrees wider than the lens) over a
    far (6 km, ~3 m/px) + near (400 m, ~0.2 m/px) heightfield, both bicubic-upsampled, with the planet's curvature.
  - Pick the camera spot by search (near-field horizon < 0.15 deg, far rim 0.3-0.8 deg, a notch ahead): our first
    spot was inside a crater whose walls hid a 5 deg Sun.
  - Too rough = black: a saturated crater map (6000 in 400 m) plus metre-scale rolling relief left almost everything
    in shadow looking into the Sun, and overlapping bowls made straight polygonal septa. A real landing plain
    (Apollo 14 toward the Sun) is FLAT between craters and reads silver-grey with long black shadows: an old
    population blurred ~1 m (gardening) + a few fresh craters + 0.5 m rolling + 4 cm fine relief fixed it.
  - Lambert vs a sheen layer (spec 0.6, rough 0.6) barely differ at this phase; boulders must be angular blocks,
    few (~150), capped at ~0.05 x distance, clustered at fresh craters (500 smooth icospheres = a pillow field).
  - Angular rocks = bmesh convex hull of 20-34 jittered ellipsoid points (flattening >= 0.45, flat shading) + a
    2 cm bevel WITH clamp_overlap=True: without it, short hull edges shoot thin black needles across the frame.

## 3i. Sunrise without air: corona + zodiacal light, eye glare, the horizon as an occulter (2026-12-10)
Which eye-glare veil where (added 2026-12-12; a list of the TESTED numbers below, each with its case; the veil is
the share of Stiles-Holladay L_veil = 10 E / theta_deg^2 that is drawn into the picture):
- 1-3 %: the numpy prototype (rounds 2-4), a 5 deg frame where full-strength glare erased the rim silhouette.
  CORRECTED for a risen Sun over an airless sky by the next two lines.
- <= 0.05 %: the Mercury comp (5 beats judged by eye), risen Sun over an airless black sky, the physical theta^-2
  falloff (0.6-2 % made fog).
- 0.025 % with a theta^-3 falloff: the Mercury animation 1080x1920, half-risen Sun; the latest of the three, so the
  one to start from on an airless world. On the ground weight it to ~10 % in bead frames, back to 100 % as the disc
  clears.
- 1 % (0.10 E / theta^2): Pluto's point Sun over a thin blue haze, a sky with air: lookdev-skies 3m.
La in this section = the adaptation luminance in cd/m2 (the level the eye is taken to be adapted to); the targets
used in each case are in lookdev-skies.md, table "Eye adaptation targets used in the cases".
STUDIED (LADEE star-tracker sunrise 2014; Apollo 17 sunrise sketches; F-corona review arXiv 2202.11533):
- Before an airless sunrise the first light is the coronal + zodiacal light (CZL), lenticular, along the ecliptic;
  LADEE saw NO rays or horizon glow (the Apollo-sketch features), so draw CZL only.
- F-corona / zodiacal light: brightness ~ elongation^-2.33 along the ecliptic, ^-2.55 across (5-50 deg); round inside
  ~1.9 solar radii; ~ r^-2.3 with the observer's distance from the Sun (Helios). Consequence: in SOLAR RADII the CZL
  pattern looks almost the same from any planet (brighter by r^-2.3, but the Sun is wider by 1/r): it scales with the
  Sun's apparent size. On a world with ~0 axial tilt, at the equator, the cone stands vertical over the sunrise point.
TESTED (numpy prototype in radiance units of the solar disc, B_sun ~ 1.6e9 cd/m2):
- Corona: Baumbach 1e-6 (0.0532 rho^-2.5 + 1.425 rho^-7 + 2.565 rho^-17) gives ~1.3e-6 at 1.1 R and ~2e-8 at 2 R.
- The CZL is NOT faint near the Sun: ~0.4 cd/m2 with the Sun 8 deg down at Mercury, ~4 cd/m2 at 3 deg (twilight
  levels, ~1000x our night sky). A pre-dawn on an airless world is a colourless glowing cone over a black ground.
- Eye glare (Stiles-Holladay L_veil = 10 E / theta_deg^2) from even a sliver of photosphere outshines the whole
  corona by 1e3-1e5: the cone goes OUT the moment the limb shows and comes back if the Sun sinks again.
- Render the sky with ABSOLUTE eye adaptation (exposure ~ La^-0.735 as in our night comps). Normalising each still to
  its brightest pixel made every pre-dawn sky the same flat grey (round-1 failure). A 16 deg lens shows only a
  gradient; use 40-60 deg for the cone, a long lens for the corona on the rim.
- When the Sun hangs just below a horizon (Mercury's stalled sunrise: limb <= 0.21 deg down for 4.2 days at the right
  longitude) the INNER corona (650-6300 cd/m2) sits on the rim = a days-long total eclipse with a crater rim as the
  Moon; rim notches of ~10 m at 3 km decide where it shines through; chromosphere pink and Baily's beads before the
  real sunrise. Run the numbers BEFORE the storyboard: here they turned "4 days of dark" into the best shot.
- Rounds 2-4 of the prototype: adapt to 0.6 x the brightest-5 % log-mean + 0.4 x the whole field (the viewer looks
  at the glow); the La^-0.735 night slope only below ~10 cd/m2, ~0.95 above (else any frame with the Sun is white).
  Near the Sun the CZL is a broad dome, not a narrow cone. Compute glare from the VISIBLE photosphere (centroid +
  equivalent radius), never from a hidden centre. Full-strength eye glare whites out a 5 deg frame and erases the rim
  silhouette: scale it to 1-3 % (a squint) for the picture (CORRECTED by the Mercury comp and animation below, same
  section: 1-3 % held only for these prototype stills; with a risen Sun over the airless sky 0.6-2 % made fog, use
  <= 0.05 %, and theta^-3 at 0.025 % in animation). A global tone curve turns the inner corona into a white
  blob: give it its own log/local exposure (as we do for planet discs) and a ~2 deg lens for prominences and beads.

- TESTED (Mercury comp, 5 beats judged by eye, 12-10): plate x E_disc (the lamp of strength 1 gives a cos i / pi)
  + sky radiances x B_sun, then the eye:
  - Leave black ground OUT of the adaptation mean (a 1e-4 floor dragged La 4x down and greyed the dawn sky).
  - Risen Sun: picture veil <= 0.05 % of Stiles-Holladay; 0.6-2 % turned the airless sky and the shadows into fog.
    (Scope: the stills of this comp, theta^-2 falloff. The animation below refined it to theta^-3 at 0.025 %.)
  - Local adaptation (geometric-mean blur ~0.5 deg) only DARKENS: La_loc = sqrt(La_loc^2 + La^2); a plain local mix
    lifted the dark sky to grey, a hard max left a ring.
  - A smooth corona reads as "the Sun is about to rise"; ~26 random angular cosines (k 18-140) as fine radial rays
    made it read as a corona.
- TESTED (Mercury animation, 1080x1920, 12-10 afternoon):
  - Glare SHAPE matters as much as level: even 0.05 % of Stiles-Holladay with the physical theta^-2 falloff greyed the
    whole airless sky above a half-risen Sun (25 cd/m2 at the frame top vs 0.2 from the corona); theta^-3 at 0.025 %
    keeps a halo round the Sun and a black sky above it.
  - A bead's glare spilling 1 deg onto the dark hills below the rim reads as a lamp ON the slope, not a Sun behind
    it: for bead frames weight the picture veil on the ground to ~10 % (back to 100 % as the disc clears).
  - A multi-day timelapse must move the stars: they rise at the sidereal spin rate (Mercury 6.14 deg/day = 150 deg in
    our 24-day Short); pixel-fixed stars are wrong. Draw each as a streak one frame's motion long, flux conserved.
  - Speed: a fixed camera with the Sun moving only along one line makes the corona a lookup - compute it once on a
    grid of offsets from the Sun and sample it per frame (8.5 s -> ~0.4 s); disc and chromosphere only in a box round
    the Sun; the local-adaptation blur at 1/4 size (3 s -> 0.2 s). Check every refactor pixel-identical first.
  - Cross-fade Sun plates by altitude only between close neighbours (every 0.05 deg near the rim, ~7 % steps in
    the climb): with sparse plates the ground lit at the half-Sun level leaked into the bead frames.
    (This is the TESTED answer to the STUDIED bullet "Moving sun" of render-eng.md, "keyframe plates every step <=
    the sun's diameter": while the limb crosses a rim one Sun diameter between plates was far too sparse.)
  - Story words vs light: as the Sun climbs, shadows SHORTEN and retreat from the viewer; what races toward you is
    the light front off the rim ("sunlight sweeps toward you", not "shadows race toward you").

- The Tunguska look-dev (a scene WITH air: skyline elevation, Sun lamp against Sky Texture, seeing water below a bank,
  grass, witness, flash comp) sat here until 2026-12-12; it is now section 3x below, no word changed.

## 3x. A ground-POV event on Earth WITH air: skyline elevation, Sun lamp against Sky Texture, grass, witness, flash comp (Tunguska look-dev, 8 probes, 2026-12-10)
Moved here on 2026-12-12 from the end of 3i, word for word: an Earth forest, a river, Sky Texture and a seated witness
are not an airless case, and the title "Sunrise without air" does not lead to them. Search words: sun strength with Sky
Texture, flat grey scene with no shadows, skyline or treeline hides the event, water below a bank, grass, witness,
airburst, flash.
- TESTED (Tunguska look-dev, 8 probes, 2026-12-10):
  - Check the SKYLINE ELEVATION before building a ground-POV event scene. An 18 m forest edge 90 m away stands
    10 deg high and hid a 6.8 deg airburst. Keep skyline depression/elevation < event elevation - 3 deg: push the
    trees across a river or valley, or raise the eye.
  - To see water below a bank, the eye height h must satisfy (h + drop) / d_far < h / d_edge. A seated eye 1.55 m up
    could not see a river 9 m below a bank 25 m away; a high porch (eye 2.2 m) shows a strip 2.3-5.0 deg down.
  - Sun lamp strength must match the physical sky: Sky Texture (multiple scattering) at strength 1 lit the ground
    like ~13 W/m2. A sun lamp of 1 was invisible and the scene went flat grey and shadowless. Sun 100 gave
    direct:diffuse ~3.5:1 at 27 deg elevation. Measure ground pixels in the linear plate (L = albedo x E / pi).
  - Grass: 45 thin bent blades per instanced clump (5,000 clumps) read as a meadow at 540 px; squashed icosphere
    tussocks read as white pyramids.
  - A sitting witness reads best on the LEFT third (Shorts buttons are on the right), head on the skyline, the event
    1/5 of the frame away from the head.
  - Flash comp: put the scattered glow only where the light pass has alpha 0 (the sky). A veil over everything
    erased the witness, who should go to silhouette.
- See also (pointers, nothing new): the Sun lamp number has two scopes. TESTED here: Sun 100 against Sky Texture
  (multiple scattering) at strength 1, Sun 27 deg up, direct:diffuse ~3.5:1. STUDIED from the Blender source
  (planets-sky.md): a matching Sun lamp ~134 for the default sky with the Sun 45 deg up. Cycles units measured in
  Blender 5.3 (a Sun lamp of strength 1 lights a white diffuse plane to 1/pi): lookdev-skies 3g. Sun `energy` is
  W/m2: volumes.md. The comp-speed lesson from the same Tunguska comp (bounding boxes, map_coordinates) is in
  lookdev-skies 3j.

## 3s. Ejecta as a sunlit dust medium; a moving body over static plates (DART hybrid, 7 comp rounds, 2026-12-11)
TESTED on analytic stand-in plates (the Blender plates were still queued); the physics part is STUDIED:
- Render ~300k mass packets as a medium, not as dots: splat optical depth T and T*S per packet, then
  L = L_behind * exp(-T) + (sum T*S / sum T) * (1 - exp(-T)), with S = w * P_HG(theta) / 4 pi (w 0.3, g 0.45) and
  theta from each packet's own sun-camera geometry. Self-dimming, a bright opaque base and see-through rays come free.
- Give each packet ONE blur scale by the packet count around it (fine 1.6 px, 3x, 8x). Choosing the scale per PIXEL
  let the coarse blur spread the opaque core (T ~ 1000) over half the frame: a bright "bowl" with a dark arc.
  Measure before redesigning: a count of packets in the bowl region found none, so it was the renderer, not the
  physics. Tilting the cone to "fix" it first only turned one filament into a vertical beam.
- A packet near the camera is a cloud tens of metres across: cap its surface density as if it were >= ~260 m away,
  or it becomes a wall.
- Keep the fast fine dust faint (area per mass ~ v^0.2; v^0.55 made the cone full-size at 3 s and left the time-lapse
  nothing to grow). The growth that reads: narrow jets at 1 s, wide rays at 20 s, half the sky at 2 min.
- Fine grain only where packets are dense (the rays); everywhere else a smooth medium. Uniform per-packet blobs read
  as snow at 1080 px.
- STUDIED, crater scaling for a porous target (mu 0.4): v ~ x^(-1/mu), launch time ~ (x/R)^(1+1/mu) * T_crater,
  mass faster than v ~ v^(-3 mu). In 5e-5 m/s2 a 25 m crater grows for ~10 min, so slow ejecta keep leaving for
  minutes and the base stays bright through a time-lapse. Sample speeds log-uniform with mass weights, or the fast
  tail gets a few hundred packets out of 300k.
- A body that moves across the sky over static plates: cut it out by its mask, move it in 2D with its depth, the
  airless black sky behind it needs no fill. Do positions in the inertial frame and rotate into the ground's frame
  (from Didymos, spin 2.26 h: Dimorphos sinks 2.15 deg/min, the sky drifts 2.65 deg/min). The ground's own lighting
  stays as rendered; keep the time-lapse short enough (the Sun moved ~10 deg in our 3.5 min).
- Vacuum at a fixed exposure for sunlit rock: no stars (the brightest are ~1/300 of a rock pixel), Earth at mag -8.5
  ~2.5x a rock pixel (one honest bright point). A ~1 ms impact flash giving ~0.2 of the Sun's irradiance is a lens PSF
  (Gaussian core + power-law halo) that whites the frame out for 2-3 slow-motion frames.
- Hypervelocity needs slow motion, labelled: at 6 km/s from 1 km a spacecraft crosses the frame in ~0.03 s; x100
  gives ~3 s. A 19 m craft at 950 m is ~26 px: render it once through a narrow lens (3 deg, 512 px), lit by the
  scene's sun, and use it as a scaled sprite.
- In a 9:16 frame a cone seen side-on opens UPWARD from the impact: put the body at ~0.39 of the height with a
  wide lens (74 deg) so the fan has sky above it; at 60 deg it ran into the title block.
