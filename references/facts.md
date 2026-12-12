# Facts: how numbers and claims are checked

Read when: writing any number, superlative or claim on screen or in a description.
History: moved verbatim from SKILL.md v0.30.0 on 2026-12-12; section ids were kept, so a bare "section 3d" anywhere in this skill means the section with that id (the core's index says which file holds it).
Sections:
- 6. Facts

## 6. Facts
- Every number on screen is computed (Python) or cited; competitor numbers are often wrong or over-precise.
  Example checks: "88 million years" for the Sun's vertical bob is too precise (use "roughly 60-90 million");
  "1 million satellites brighter than any star" fails (depends on design; winter midnight shows none).
- Label: "Simulation, not real footage" / "CGI / artist's impression"; disclose synthetic narration.
- TESTED (month prep of 30 videos, 2026-12-10): "the closest since..." / "the first..." claims fail most often against the
  RECENT past, not the distant one. "Jupiter-Saturn 2080, the closest since 1623" was false: December 2020 was 6.1 arcmin
  vs 5.9 in 2080 (astropy builtin ephemeris, minutes to check). Before any superlative, compute the last comparable event.
  Same day: "first colour photos from another planet" (Venera 13, 1982) was false (Viking on Mars, 1976) -> name the place
  exactly ("of the surface of Venus").
- TESTED (Bethlehem, 12-10): astropy's builtin ephemeris (plan94) is only specified 1000-3000 AD; for an ancient sky it
  gave 7' at dusk for the 2 BC Venus-Jupiter conjunction, the truth (DE441) was 80" at dusk and 35" at closest. Use the
  public JPL Horizons API (no install): dates as 'BC 2-Jun-17 18:00' (negative years are refused), CENTER 'coord@399'
  with SITE_COORD 'lon,lat,km', QUANTITIES '2,4,9,10,13'. Planet bodies like 599 have no ephemeris before 1600: ask for
  the system barycenter ('5'), off by < 1". It also gives the Moon: that evening was a FULL Moon rising behind the
  viewer, which changes the whole look (moonlit hills, few stars). Query everything in the sky, not only the subject.
- TESTED: popular "last words" or quotes are often paraphrases (Opportunity's "my battery is low and it's getting dark" is a
  journalist's summary of telemetry). Never voice them as quotes; if the topic is famous for it, say so in the description.
- TESTED: the same hit sequel two days running (two "Your Beach..." Shorts) breaks variety; plan fallback topics with the
  neighbouring days in view, and put franchise words in the plan header (Titan + shore = "Attack on Titan" results;
  write "Saturn's moon Titan").
- STUDIED-free check: a "real" system usually breaks the movie cliche - Kepler-16's second sun gives 1.6 % of the visible
  light (a red spark, not twin suns); Proxima b is probably locked (no sunrise at all). Compute brightness ratios before
  drawing two equal suns or a sunset on a locked planet.
- Pointer, TESTED (black hole Short; the case and its numbers are in references/camera-finish.md 3l): the crowded
  myth "your friend freezes at the horizon forever" is not what a ray tracer shows. The direct image slips inside the
  shadow edge, reddens and fades, and a second image (light round the far side) appears later: "You'll see them
  twice" is new AND correct. Trace the view before repeating a popular picture of it.
- Pointer, TESTED (references/camera-finish.md 3d): the ending and the on-screen clock are claims too. When the clock
  is on screen, every frame's brightness must fit its clock time; a "glimpse of the end" at frame 0 inherits any
  error in the ending (our first black-hole cut showed a 730-Sun flash 2 h after the tear; the physics needs ~6 h).
