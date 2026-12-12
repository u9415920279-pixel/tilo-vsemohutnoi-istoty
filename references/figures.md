# Small human and astronaut figures in landscapes

Read when: a person or astronaut appears in a shot (2D or Blender), or a scale cue is needed.
Moved verbatim from SKILL.md v0.30.0 (2026-12-12); section numbers kept, so old
cross-references like "section 3d" still point here. Sections:
- 2. Small human figures in landscapes

## 2. Small human figures in landscapes
- TESTED (2D test on a Mars frame): a 29 px figure reads only against the brightest haze band; in front of rocks
  it vanishes even at 58 px. Background beats size.
- TESTED (owner feedback "monsters"): ball head on a thin neck + stick limbs + square shoulders = alien/robot.
  Use: head ~1/7.5 of height (0.23 m of 1.75 m), neck hidden, sloped shoulders, tapered limbs, hands and feet.
- TESTED: gaps of light (arms 10-15 deg off the body, legs apart) make the silhouette read as a person.
- STUDIED: from the front a walking person looks like a standing one; the stride reads from the side.
- On airless/thin-air worlds show an astronaut (round helmet, bulkier suit, backpack): more readable and true.
- STUDIED + TESTED in 2D (6 figure-drawing lessons, 3 look-and-fix rounds; reads at 29 px and 90 px):
  - Proportions as fractions of height: head 0.13 (draw it small: a big head reads as child/alien); chin 0.87;
    shoulder joint 0.80-0.82; elbow and waist 0.63; hip 0.53; crotch ~0.48; fingertips 0.38; knee 0.285.
  - Shoulders slope 20-30 deg from the neck (0.85 h) to the shoulder point (0.79 h); arm joints sit inside/below that
    line (arm balls above it = "epaulette monster").
  - Gaps of light: wrists 0.12-0.14 h from the centre line, feet 0.13-0.18 h apart.
  - Never symmetric (contrapposto): pelvis tilts 4-8 deg up on the weight leg, shoulders 2.5-5 deg the other way,
    neck pit plumb line within a foot length of the weight ankle, free knee bent 10-20 deg.
  - Looking up is invisible from straight behind: turn 45-60 deg (lost profile), head pitch 35-45 deg (only ~25% from
    the neck), torso lean back 1-3 deg. For a pure back view add a gesture (hand shading the eyes, hands in pockets).
  - Side view reads action best (stride, lean, astronaut backpack); 3/4 is most natural in a landscape.
  - Walk contact: step 0.41 h, legs +-22 deg, front toes up 15-20 deg, back heel up 25-35 deg, arms opposite, lean 3-5 deg.
  - Astronaut (1.75 m wearer): helmet 0.30 x 0.33 m on the neck ring, no neck; backpack ~0.45 x 0.25 x 0.63 m
    (Apollo PLSS 66 x 45.7 x 25.4 cm), its corners showing beside the helmet from behind; limbs 1.22x thicker,
    knees bent 10-15 deg, arms 10-20 deg out.
  - Small size: limbs >= 1 px at final size; shrink by area averaging from >= 1600 px (Lanczos leaves halos);
    far figures slightly lighter; soft contact shadow 1.05x stance width, 0.045 h tall, blurred.
  - Perspective check: camera height = figure height x (feet_y - horizon_y) / figure_px. Figures of different sizes on
    the same feet line are not one consistent perspective.
- scripts/figure2d.py: a tiny 3D mannequin (skeleton + oval cross-sections as fractions of height), posed by joint
  maths and projected from any angle; 7 poses (look-up 3/4 back, back, shading eyes, contrapposto, walk, astronaut
  back/side); auto-moves figures off rocks; contact shadows. Usage: figure2d.py BACKGROUND.png.
- Blender route: skin modifier on a skeleton at the landmark heights with per-vertex radii from the same tables,
  Subdivision 1-2 (can generate an armature). Metaballs are fine for 20-120 px. The free CC0 "Human Base Meshes"
  bundle is better only for figures larger than ~150 px.
- Camera maths: with a 24 mm lens on a 36 mm sensor at 1920 px frame height, a 1.75 m figure 1.5% of frame
  height (29 px) stands ~77 m away.
