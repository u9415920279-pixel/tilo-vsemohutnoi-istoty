# Blender 5.x from Python: landscape render settings and modelling

Read when: building or rendering a Blender scene (Cycles on the weak CPU, rocks, hard surface, kits).
Moved verbatim from SKILL.md v0.30.0 (2026-12-12); section numbers kept, so old
cross-references like "section 3d" still point here. Sections:
- 3. Landscape renders (Blender 5.x Cycles, weak CPU)
- 3b. Modeling (Blender 5.x from Python)

## 3. Landscape renders (Blender 5.x Cycles, weak CPU)
STUDIED (8 tutorials), not yet A/B tested on our scenes:
- Adaptive sampling: noise threshold ~0.03, min samples 16-20, max ~256 as a ceiling (a fixed low cap makes the
  threshold do nothing). Reported ~60% faster at equal look.
- OIDN denoise with albedo + normal passes. Seed: animated for a normal animation, but ONE fixed seed for plates that
  are summed, cross-faded or keyframed (else the noise pulses). Plates that are summed, relit or scaled: both clamps 0.
- Light paths split by type: diffuse 2, glossy 1, transmission 0 (2 for ice), volume 0, no caustics.
- Fast GI approximation for distant terrain. Light tree ON as soon as anything emits (glowing cards, lava, a city);
  off only for sun + world (references/render-eng.md R11).
- Simplify + camera/distance culling for scattered rocks.
- Write a Mist pass as 32-bit EXR (not 16-bit PNG) so haze can be tuned in compositing without re-rendering.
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

## 3b. Modeling (Blender 5.x from Python)
STUDIED (7 modeling tutorials, read from frames + captions; bpy untested):
- Silhouette first, at real scale: a 1.8 m reference in front and side views before any detail.
- Characters/astronauts: Skin-modifier skeleton (~20 vertices, per-vertex radii from the figure tables, branch
  smoothing 0, symmetry X) + Subdivision 2; it can generate an armature for posing.
- Rock masses: Remesh voxel ~0.15 m -> Displace 0.32 (midlevel 0.5, normal) -> apply -> sculpt -> second image
  Displace on UVs. Strata: push vertices out with a sawtooth in height on steep faces only (layer ~0.6 m, ledge
  ~0.12 m, dip ~5 deg).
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
- TESTED (exercise 1, astronaut, 2026-12-11; work/_training/astronaut/astro_build.py): a pressurised suit from the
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
