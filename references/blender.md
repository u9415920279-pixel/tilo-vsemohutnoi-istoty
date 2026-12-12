# Blender 5.x from Python: landscape render settings and modelling

Read when: building or rendering a Blender scene from Python: Cycles settings on the weak CPU, what a render costs on this laptop, 5.x API traps (paths, compositor, Sky rotation), modelling rocks, suits, hard surface, kits.
History: moved verbatim from SKILL.md v0.30.0 on 2026-12-12; section ids were kept, so a bare "section 3d" anywhere in this skill means the section with that id (the core's index says which file holds it).
Sections:
- 3. Landscape renders (Blender 5.x Cycles, weak CPU)
- 3b. Modeling (Blender 5.x from Python)

## 3. Landscape renders (Blender 5.x Cycles, weak CPU)
STUDIED (8 tutorials), not yet A/B tested on our scenes:
- Adaptive sampling: noise threshold ~0.03, min samples 16-20, max ~256 as a ceiling (a fixed low cap makes the
  threshold do nothing). Reported ~60% faster at equal look.
- OIDN denoise with albedo + normal passes. Seed: animated for a normal animation, but ONE fixed seed for plates that
  are summed, cross-faded or keyframed (else the noise pulses). Plates that are summed, relit or scaled: both clamps 0.
  Scope of the clamps: 0 / 0 (sample_clamp_direct, sample_clamp_indirect) for every plate; "indirect ~4" in
  references/render-eng.md (Fireflies) is the STUDIED firefly setting only for a final beauty frame used as it is.
- Light paths split by type: diffuse 2, glossy 1, transmission 0 (2 for ice), volume 0, no caustics.
  Scope: diffuse 2 is the speed setting for a scene lit by a sky. On airless bright ground (ice, snow, regolith) bounce
  light is the only fill: diffuse bounces >= 3 there (STUDIED, own calc: references/water-ice.md, "Airless worlds"
  line and its exercise E4). Stacked alpha cards need one transparent bounce each (references/volumes.md, "Stacked
  alpha cards"; transparent_max_bounces default 8). volume 0 = single scattering: right for thin haze, wrong for
  clouds (references/volumes.md, volume_bounces).
- Fast GI approximation for distant terrain. Light tree ON as soon as anything emits (glowing cards, lava, a city);
  off only for sun + world (references/render-eng.md R11 = its "Light tree" bullet; R ids are explained in that
  file's header).
- Simplify + camera/distance culling for scattered rocks.
- Write a Mist pass as 32-bit EXR (not 16-bit PNG) so haze can be tuned in compositing without re-rendering.
  (How to render and read it: references/volumes.md, "Fog in comp from the Mist pass".)
- Rock shading: Pointiness -> ColorRamp for dark crevices and light ridges; Gabor texture for wind ripples.
- Shadow terminator geometry offset ~0.1 against faceting at very low sun.
- TESTED (equirect probe + a marker at +X+Y, 12-10): Sky texture sun_rotation is the angle from +Y clockwise toward
  +X (seen from above), i.e. a compass azimuth when +Y = north. With +Y = view azimuth A: sun_rotation = (az_sun - A) mod 360.
- TESTED (12-10, found 62 MB of stray EXRs in new folders at the drive root): with `blender -b --factory-startup` and no
  .blend, a RELATIVE render path ("plates/x.exr") and "//" both resolve against the drive root, not the shell's cwd,
  while Python's np.save in the same script uses cwd: outputs split across two folders and the root fills up. Always
  pass an absolute output path (Git Bash: `$(pwd -W)/plates/x.png`).
- 5.x API: scene.compositing_node_group (not scene.node_tree; itself deprecated since 5.0, removal planned for 6.0,
  still works in 5.3); Sky texture MULTIPLE_SCATTERING; Boolean FLOAT solver. 154 of 158 API claims in references/
  were run in Blender 5.3 (results listed per file).
  Read "itself deprecated" as: scene.compositing_node_group replaced scene.node_tree and is now deprecated too.
  The full 5.3 compositor rule (STUDIED + API-checked 2026-12-09, to test in our own pipeline): the compositor is an
  effects stack: `eff = scene.compositor_effects.new(name); eff.node_group = tree; eff.enable_for_render = True`.
  enable_for_render defaults to False, and then the File Output never runs at render time; the default tree is
  Group Input -> Group Output with no Render Layers node; the File Output default name is {blend_name}
  (references/volumes.md and references/parallax25d.md: rule, sceptic note and API checks).
- Lens shift unit (TESTED, see references/long-video.md 3r): cam.shift_x / shift_y are in units of the LONGER frame
  side (height for 9:16, WIDTH for 16:9), so offset_px / frame width is right only for 16:9.
- Sun lamp next to a Sky Texture (TESTED, see references/lookdev-airless.md 3x): the Sky Texture
  (multiple scattering) at strength 1 lit the ground like ~13 W/m2; a Sun lamp of 1 was invisible (flat grey, no
  shadows), Sun 100 gave direct:diffuse ~3.5:1 at 27 deg elevation. Cycles light units measured: references/
  lookdev-skies.md 3g; STUDIED from the Blender source: a matching Sun lamp ~134 for the default sky with the Sun
  45 deg up (references/planets-sky.md); physical Sun energy per planet in W/m2: references/volumes.md.

What our renders cost on this laptop (tested)
Numbers copied from the case sections, each measured on its own scene; the pointer holds the full story. Not averaged,
not a forecast for another scene.
- HD sun plate: 1080x1920 at 64 spp, a 1500x700 terrain grid + 180 rocks: ~3 min per sun plate on the Pentium (-t 3);
  the emission-only lava pass ~2x that [references/lookdev-skies.md 3j].
- Look-dev probe, airless ground: 7 probes of 25 s each at 540x960 (ground POV 1.7 m, 20 deg lens, a view-adapted
  grid ~1400 x 520) [references/lookdev-airless.md 3h].
- Look-dev 3D probe, two-shot sky Short: 6 min -> 11-40 s at 540x960 (10x faster) by dropping the near mountains: cut what
  the eye does not need before buying samples [references/lookdev-skies.md 3e].
- Probe size used for look-dev rounds: 540x960 [references/lookdev-skies.md 3e, 3g; references/lookdev-airless.md 3h].
- Modelling check: astronaut ~49k tris, built + 4 views (480x800, 24 spp) ~3 min [3b below].
- Jobs at once: at most two heavy jobs on 8 GB RAM (three filled C: through the pagefile and two renders died); check
  free RAM and disk before the second [references/camera-finish.md 3l].
- Frames on disk: finished comp frames as JPEG q97 4:4:4 are ~0.65 MB vs ~1.7 MB PNG at 1080x1920, written to .tmp
  and renamed [references/camera-finish.md 3l]. That is the encoder stage; renders and plates go into the finish as
  float (EXR / .npy) [references/camera-finish.md 3d].
- Comp speed: compute trails, glows and dust only inside a bounding box of where they can be: 4 stills dropped from
  minutes to 15 s; a seam from np.roll streaming disappears with map_coordinates zoom-streaming of one big noise
  texture [references/lookdev-skies.md 3j, the Tunguska comp-speed line].
- Comp speed, fixed camera + Sun moving along one line: corona as a lookup on a grid of offsets 8.5 s -> ~0.4 s per
  frame; local-adaptation blur at 1/4 size 3 s -> 0.2 s; check every refactor pixel-identical first
  [references/lookdev-airless.md 3i].
- Plate count for a sunrise: plates every 0.05 deg near the rim, ~7 % steps in the climb, cross-faded only between
  close neighbours [references/lookdev-airless.md 3i]; one dome plate PER SKY STATE [references/lookdev-skies.md 3g].
- Not measured on our scenes yet: the adaptive sampling and light-path settings above and the BVH / persistent-data
  settings of references/render-eng.md (STUDIED); the target
  "<= 60 s per frame" is exercise E4 of references/render-eng.md, not a result.

## 3b. Modeling (Blender 5.x from Python)
STUDIED (7 modeling tutorials, read from frames + captions; bpy untested):
- Silhouette first, at real scale: a 1.8 m reference in front and side views before any detail.
- Characters/astronauts: Skin-modifier skeleton (~20 vertices, per-vertex radii from the figure tables, branch
  smoothing 0, symmetry X) + Subdivision 2; it can generate an armature for posing.
- Rock masses: Remesh voxel ~0.15 m -> Displace 0.32 (midlevel 0.5, normal) -> apply -> sculpt -> second image
  Displace on UVs. Strata: push vertices out with a sawtooth in height on steep faces only (layer ~0.6 m, ledge
  ~0.12 m, dip ~5 deg).
  TESTED neighbour (see references/lookdev-night.md 3p, "probe v1"): a sandstone block modelled as a smooth
  superellipse column with a faint ripple read as a loaf of bread; the boxier plan and bedding layers are given there.
- Hard surface: low cage + Subdivision with creases picked by face angle; Bevel (offset ~0.016 m, 4 segments,
  30 deg limit, harden normals) + Weighted Normal (face area, weight 50, keep sharp).
- Topology: poles, triangles and n-gons only on flat areas; Shrinkwrap (vertex group) + Data Transfer of custom
  normals blends greebles into a hull.
- Railings, cages, trusses: Wireframe modifier (even thickness, replace original).
- Buildings/kits: Geometry Nodes Resample Curve -> Mesh to Points -> Instance on Points (collection, pick instance)
  -> Duplicate Elements for floors.
- Practice curriculum (in order): astronaut readable at 30-120 px; person from behind; sea stack with strata;
  topology drills; lunar lander; lighthouse; temple portico; rover; GN habitat + rock field; hero spacecraft.
  Pass checks: silhouette match >= 0.85 at 120 px vs a reference, zero non-manifold edges, triangle budget,
  render-time budget at 50% resolution.
- TESTED (exercise 1, astronaut, 2026-12-11; work/_training/astronaut/astro_build.py (project file, not bundled)): a pressurised suit from the
  CC0 Blender Studio male base mesh (assets_dl/human-base-meshes, 10.6k verts, A-pose arms ~23 deg out = fine for a
  standing astronaut): scale to 1.75 m, push every vertex out along its normal, voxel-remesh, smooth, cut the head off
  at the neck ring. Inflate 0.026 m read as a white bodysuit (calves, buttocks, pecs); 0.040 m + voxel 0.014 m +
  Smooth 0.8 x 24 reads as a pressurised suit (fingers merge into mittens, anatomy washes out); +0.022 m extra below
  z 0.2 m gives lunar overshoes. Bellows: sin^2 rings (0.032 m pitch, 0.010 m deep) at knees/elbows show only close up.
  Helmet shell + gold visor cap + neck ring + PLSS 0.46x0.25x0.64 m with OPS on top, top at the helmet centre: the
  helmet + pack silhouette alone carries the read at 30 px. ~49k tris, built + 4 views (480x800, 24 spp) ~3 min.
  A gold visor in vacuum mirrors black sky: it reads gold only where it mirrors the ground (physics, not a bug).
  Material split by face centre leaves jagged cuffs: next time use a distance band or separate cuff rings.
  Blender -b: render.filepath must be ABSOLUTE (a relative path rendered and saved nothing, no error).
