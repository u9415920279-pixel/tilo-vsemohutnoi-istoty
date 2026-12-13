# Changelog
- 0.1.0 (2026-12-09): first version from one day of study (frame-0 breakdown of 10 Shorts, figure tests, landscape
  render tutorials, Kokoro prosody research, long-form packaging research, two fact-checks).
- 0.2.0 (2026-12-09): figure-drawing rules from artists (proportions, contrapposto, look-up pose, walk, astronaut sizes, small-size technique); figure2d.py is now a posable 3D mannequin with 7 poses.
- 0.3.0 (2026-12-09): modeling techniques + 10-exercise curriculum (7 tutorials read from frames); sound and music rules (3 leading videos measured, mixing studies).
- 0.3.1 (2026-12-09): tested rules from our own Shorts analytics (end retention + rewatch, worst formats).
- 0.4.0 (2026-12-09): camera realism (captured-not-rendered checklist, eye vs camera, camera rig).
- 0.5.0 (2026-12-09): cinematic shot checklist from 7 film VFX breakdowns; black-level rule checked on our own Shorts.
- 0.6.0 (2026-12-09): 13 deep notes in references/ (study + sceptic check against primary sources; 154 of 158 Blender
  API claims run in Blender 5.3); section 3d tested on our own pipeline (float finish, shake as rotation, Cox-Munk
  glitter, reflection geometry, BT.709 encode tags, frame-0 measurement); corrections: 9:16 horizon/safe box, seeds
  and clamps for summed plates, light tree, mist EXR, Test & Compare, grain/halation sizes, push != change, scale cue;
  scripts frame_critic.py and glitter_measure.py.
- 0.6.1 (2026-12-10): calibration - frame-level eye metrics vs real stay on 14 own Shorts: no predictive link; topic and
  promise decide stay; frame metrics are a defect check, not a retention forecast.
- 0.6.2 (2026-12-10): the same calibration on 28 own Shorts: confirmed; openings decide reach more than stay; a loudness
  link from the small sample was a confound.
- 0.7.0 (2026-12-10): section 3e - one shared sky world for all shots (equirect float env in comp units), twilight
  palette with close-hue stops, aerial-perspective islands, perspective cloud deck, limb darkening, seeing, lighting
  3D from a drawn sky object, wet sand, adaptation after the white-out.
- 0.7.1 (2026-12-10): true-peak headroom for the final encode (ask -1.5 dBTP to land under -1).
- 0.8.0 (2026-12-10): section 3f - architecture under the sky: camera across the beams (no balusters), check real
  dimensions before fixing proportions, check the probe encode path first, subject/sky weighted eye adaptation with
  measured totality sky colours, dark adaptation for long dark holds, sunlit sandstone colour; studied light pools.
- 0.9.0 (2026-12-10): section 3g - a giant object low over a landscape: measured Cycles sun/world units, one dome per
  sky state, the long-lens sky band, sideways camera offset for piers, clear-night extinction coefficients, wet sand
  vs water roughness and tide-relative pools, an inward-softened exposure map for bright discs (and what failed),
  half-pixel limb shading, compute-before-fixing dark slivers, glare from the foreground only, procedural Moon rules.
- 0.9.1 (2026-12-10): section 3h - airless cratered ground at a grazing Sun: GN crater recipe from a tutorial, a
  competitor's physics mistakes, checked crater transition diameters, a tested numpy crater plain (power-law sizes,
  wear, rolling plains, round fresh rims), horizon-scan shadows with physical bounce fill, shadow fraction vs Sun height.
- 0.9.2 (2026-12-10): section 3i - sunrise without air: CZL power laws and their distance scaling, Baumbach corona,
  eye glare that switches the cone off, absolute eye adaptation, the horizon as a days-long occulter on Mercury.
- 0.9.3 (2026-12-10): 3i rounds 2-4 - fixation-weighted adaptation, photopic slope, glare from the visible limb, squint-scaled veil, local exposure for the corona.
- 0.9.4 (2026-12-10): 3h tested in Blender - view-adapted grid, camera-spot search, "too rough = black", flat landing-plain recipe from an Apollo reference, boulder rules.
- 0.9.5 (2026-12-10): convex-hull rock recipe; bevel clamp_overlap fixes needle artefacts.
- 0.9.6 (2026-12-10): 3i tested in a comp - adaptation without black ground, veil levels, darken-only local adaptation, coronal rays.
- 0.9.7 (2026-12-10): Sky texture sun_rotation convention measured.
- 0.9.8 (2026-12-10): headless Blender relative output paths resolve to the drive root; pass absolute paths.
- 0.9.9 (2026-12-10): Mercury animation lessons: glare shape for an airless sky, bead glare on the ground, rising stars in multi-day timelapses, corona lookup speed-up, plate spacing, light-front wording.
- 0.10.0 (2026-12-10): Facts from a 30-video month prep: superlatives fail against the recent past (2080 vs 2020 conjunction), paraphrased "last words", sequel spacing, real systems break cliches (Kepler-16 B = 1.6 % light).
- 0.10.1 (2026-12-10): a glimpse of a stall is a still; glimpse the motion into the stop.
- 0.10.2 (2026-12-10): narration prosody tests E1-E4: fenrir prosody = 15.6 st; gain and style rows do not add accents.
- 0.10.3 (2026-12-10): ground-POV look-dev lessons (skyline vs event elevation, river visibility, sun vs sky strength, grass clumps, flash glow mask).
- 0.11.0 (2026-12-10): new section 3j from the Io look-dev: crescent vs hole in the stars, split ground/sky adaptation, the 40 m squeeze, radial boundaries, matte basalt, horizon-hidden Sun, plume top, phrase check without the API, comp bbox speed-ups.
- 0.12.0 (2026-12-10): section 3k (Saturn's rings from inside the clouds: unlit-face negative, faint rings by day, day scans, B-core star Sun, shadow edge running from behind, milky 100 km, silver lining, measured dome light, causal eye adaptation) and 3l (two-job limit, JPEG frames, the black hole's second image, clock/caption layout).
- 0.12.1 (2026-12-10): corrected 3k: the ring-edge switch takes ~65 s, not 15 s (average over the solar disc); disc averaging also cures timelapse strobing.
- 0.12.2 (2026-12-10): section 6: ancient skies come from JPL Horizons (BC dates, barycenters), not astropy's plan94; query the Moon too.
- 0.12.3 (2026-12-11): section 3g: how a moonlit landscape reads (cool grey low chroma, lifted unified shadows, not too dark, warm practicals the one accent).
- 0.13.0 (2026-12-11): section 3m from the Pluto look-dev: point Sun (splat + clamped bloom + veil + ciliary corona), monotonic disc squeeze, whole-view adaptation, rod threshold that keeps twilight blue, no fake haze layers, place the sunset first, all-night haze twilight, phrase-check each line.
- 0.14.0 (2026-12-11): section 3n from the Apophis look-dev: how a close asteroid really looks (2012 DA14), 4000 K night white balance, a lens halo before the tone map so star size follows magnitude, trail sampling, stack alignment, label collisions.
- 0.15.0 (2026-12-11): section 1b, the viewer trap (gate, promise, pace, loop) from YouTube's definitions, Galloway, Hoyos and the information-gap theory; scripts/trap_check.py; TESTED that a pixel loop alone does not lift % viewed on our Shorts.
- 0.16.0 (2026-12-11): section 3o from the nearest-star black-hole look-dev: colour the light by the source's spectrum (grey sky near a white source), a night exposure exponent for brightening nights, per-view caching of linear skies, the Lanczos-mask NaN bug, a mirrored still lake, a counter that agrees with the narration; trap_check gains payoff_end.
- 0.17.0 (2026-12-11): section 3p from the 1054 supernova look-dev: dT and topocentric Moon for medieval skies, "today" is not the same date, an eye-adapted crescent with earthshine, a dazzling point star, FOV-gated deep fields with real star counts, one refraction for all layers, a telescope zoom with per-channel sky subtraction, a procedural Crab Nebula.
- 0.18.0 (2026-12-11): section 3q from the rings New Year look-dev: compute the view first (two horns, a rim parallel to the bands), ring photometry with a backscatter phase law, Earth's shadow with refraction/ozone/clouds, our own air in front of a giant sky object, a mip-filtered ring profile, a split tone curve with ring clarity, point-source contrast in twilight, fireworks with delayed sound.
- 0.19.0 (2026-12-11): section 3r: 16:9 plates from portrait scenes (lens shift is in long-side units), a chapter driver that reuses Short comps for a long video, a failed small-debris test (angular size decides), clouds in an x20,000 time-lapse (180-deg shutter, morphing octaves, speed ramp), the colour of light under an M dwarf, a flare with an integrated eye adaptation.
- 0.19.1 (2026-12-11): section 3d: caption top belongs in the caption spec (a regenerated card list dropped it and the caption hit the info block); absolute log paths after a cd, never edit a running bash script.
- 0.19.2 (2026-12-11): section 3r corrected by our own Proxima probe: capped cloud clock (x500) instead of a shutter at x30,000; hue-keeping disc curve, point stars after the tone curve, a squinting flare glimpse on the telephoto, re-check frame 0 after any clock change.
- 0.19.3 (2026-12-11): 3o a horizon silhouette check without Blender (picket-fence range); 3p star reduction in a telescope zoom, a foreground eave for an empty daylight sky, bedded sandstone instead of a smooth column.
- 0.20.0 (2026-12-11): section 3s from the DART hybrid: ejecta as an optically thick sunlit dust medium, one blur scale per packet (a per-pixel choice smeared the core into a bowl), a near-camera cap, faint fast dust so the time-lapse can grow, crater-scaling sampling, a moving body over static plates, vacuum exposure, labelled slow motion with a sprite; section 4: UTF-8 console for IPA hints, an extra word against a reduced article.
- 0.21.0 (2026-12-11): section 3c+: the dopamine cycle (anticipation -> silence -> hit) from Salimpoor 2011 and Blumstein 2010/2012, rotating anticipation devices (Shepard-Risset rise, accelerating distorted pulse, tremolo cluster with roughness, heartbeat), braam and stinger recipes, a metallic comb drone, phone-band measurements (braam sub vs grit, the skin of a heartbeat, a Shepard tone masking the voice), music laid on the finished mix.
- 0.22.0 (2026-12-11): modeling exercise 1 (astronaut from a CC0 base mesh): tested suit inflation, remesh and smoothing values, readability at 30 px.
- 0.23.0 (2026-12-12): section 1c voiceless Shorts (eye-tracking reading share, 15 cps, re-reading, Mayer modality cost, text sets up / picture pays off at hits; scripts/caption_lint.py, tested on 3 Shorts); 1b updated for voiceless; 3l data plates resized NEAREST (Tanis halo).
- 0.24.0 (2026-12-12): 3c+ Burtt's 'a sound with everything' tested with scripts/sound_sync.py on Tanis + DART (phone-band event sounds, duck the wet score for a breath, reward on the event, ramp vs hit, slow-mo cue); 1c block captions + phrase line breaks.
- 0.24.1 (2026-12-12): 3c+ check event sounds after the music too; re-time narration-timed music cycles onto visible events, mute where silence is the content.
- 0.25.0 (2026-12-12): 3r+ the first 30 s of a long video (Intro metric, v1 open measured: first change 8.4 s, promise at 24 s; promise-first + chapter preview montage cut at assembly; per-world preview sounds; sound_sync limit for dense cuts).
- 0.25.1 (2026-12-12): 5 thumbnail making rules (clean stills without overlays, words beside the object, small-size checks, sun swap by normalised convolution, warm bloom).
- 0.26.0 (2026-12-12): 3r++ say-see: anchor picture events to the narration words (temporal contiguity), measured drift of linear stretches.
- 0.26.1 (2026-12-12): event sounds on named picture events in the long mix (measured 14-15 dB under the voice).
- 0.27.0 (2026-12-12): 1d a machine with a character in a voiceless Short (non-linguistic utterances from the shared emotion code, on the picture beat, phone-band level; scripts/nlu.py).
- 0.27.1 (2026-12-12): 5 end screen: last 20 s, 2 elements, a named next video only when it exists (elements are editable, words are not).
- 0.28.0 (2026-12-12): 3t night skies that survive YouTube compression (CAMBI after a YouTube-like encode; grain held 12 frames beats per-frame grain; lift is a grade call checked by eye; prove test variants differ).
- 0.29.0 (2026-12-12): 3u 24 fps on phone screens (judder study: Chapiro 2019 numbers, 3:2 and 90 Hz cadence simulated, 11 own Shorts measured; SOFT/HARD motion limits; scripts/motion_judder.py).
- 0.30.0 (2026-12-12): 3v still volumes that move honestly (time-rate test: stream / still / streak; flow maps with variance-preserving blend + noise phase offsets, measured; cloud decks projected from the ground; Mars twilight clouds look-dev; scripts/flowmap.py).
- 1.0.0 (2026-12-12): rebuilt for progressive disclosure. SKILL.md went from 1027 lines / 99.7 KB to a ~170-line core
  (how to use it, the learning loop, a 10-step production workflow, the top tested rules, an index and a scripts
  table); every lesson moved verbatim, with its section number, into 10 topic files (shorts, facts, figures, blender,
  camera-finish, lookdev-skies, lookdev-airless, lookdev-night, long-video, sound-voice; 3u and 3v appended to motion).
  A line-by-line check found nothing lost. New scripts/selftest.py builds synthetic inputs and checks all 9 scripts
  (18/18 pass). Description rewritten with triggers; the stale v0.6.2 header fixed.
- 1.1.0 (2026-12-12): section 3w (lookdev-skies) - Mars twilight wave clouds from NASA PIA24645 / PIA25739 and the
  sol-4426 clip: parallel ripples with sawtooth crests, CO2 veil and pastel iridescence; 3 look-dev rounds: crest
  warp must stay under ~1/4 wavelength, a second ripple set nearly parallel; look not finished.
- 1.2.0 (2026-12-12): long-video 3r++ say-see means meaning, not only timing (Enceladus spray vs E ring) + picture fixes after render (post_long.py: push anchored on the label, held grain before the push, tracked tags); camera-finish 3d: ffmpeg 9 drops -color_primaries/-color_trc after a filter chain, fix with setparams or h264_metadata.
- 1.2.1 (2026-12-12): long-video 3r++: swscale accurate_rnd+full_chroma_int on every yuv<->rgb trip (-1.27 Y levels without it, measured).
- 2.0.0 (2026-12-12): rebuilt as "Тіло всемогутньої істоти" (Body of an Almighty Being; name and folder
  `tilo-vsemohutnoi-istoty`). The core is now a body map (organ -> job -> reference files -> scripts -> companion
  skills and agents) with the workflow, corrected top rules and an honest index. Three independent audits (42
  findings) and five cold test drives (52 friction points) were applied to all 23 reference files by four patch
  agents, each checked by a second agent, under one law: nothing learned may be lost. `scripts/skill_lint.py
  --against` the 1.2.1 copy: every one of 5103 numbers is still present; labels TESTED 115 -> 194, CORRECTED 2 -> 25.
  New references: troubleshoot.md (57 symptoms, each with cause, fix and where the rule lives) and commands.md
  (tested ffmpeg, ffprobe, Blender, loudness and check commands; the order of steps of a Short and of a long
  video). New scripts: av_check.py (the encoded file: colour tags, size, loudness, true peak, banding by CAMBI
  after a YouTube-like encode), held_grain.py, saysee.py, loudnorm.py, skill_lint.py, hold_awake.ps1; trap_check.py
  got a voiceless mode; selftest.py grew from 18 to 30 checks. New assets/plan-template/ (a working beats.json,
  caps.json and music.json with every key explained). In the references: a new section 3x in lookdev-airless (the
  with-air Tunguska case moved out of the airless sunrise), the rule table R1-R22 in values-color, a table of
  eye-adaptation targets and the Io eclipse facts and story-time map in lookdev-skies, the narration recipe as run
  and the order of sound steps for a long video in sound-voice, the Modern Standby rule in camera-finish 3l.
- 2.0.1 (2026-12-13): fixes from the 5-case evaluation (old 37/43, new 39/43; blind graders preferred the new answer 5/5). Event-sound level and the as-built score level in the long-video sound order; the 0.5 s scope of the judder limit in the core; the say-see tag appears on its word; why only the matrix got tagged; the phone-music lesson of 12-11 (score within -3..+3 dB of the sound in 300-4000 Hz) as a rule and a troubleshooting row (58); a tested mux command that also writes the colour tags; loudnorm on the mix WAV; crf 15 vs 16; saysee plan keys; held_grain import and --to; the floor of the time-rate test scoped by the Mars measurement, a moving camera, the order of the motion limits; measured caption geometry and CGI labels; the as-built open and end of Long #1; a package-and-schedule step with the oEmbed check. Every script prints its docstring on --help (self-test case).
- 2.0.2 (2026-12-13): from two re-run drives. sound_sync.py reads 16-, 24- and 32-bit PCM (loudnorm writes 24-bit; it read only 16) with a self-test case; the score level of a long video marked UNRESOLVED (11 as built vs 14 studied, how it was measured, how to decide); vacuum shimmer is score, not bed; transitions as built; a stale 'not recorded' sentence corrected; the free-RAM check before a second heavy job (0.5 GB measured); LRA is printed, not judged; motion_judder's low-contrast blind spot; the flowmap Mars example vs the measured probe; 30 fps costs 25 % more frames for a moving Blender camera; ear.py and narr_stats.py command lines. A re-run of two cases on 2.0.1 (blind grader): long-video mix new 9/9 vs old 9/9, new preferred; judder new 5/8 vs old 8/8, old preferred (the missed points were in the drive's own rules list but not in its over-long answer); it showed that 'streaks' read as stars only, so motion 3v and the core now say clouds too.
- 2.0.3 (2026-12-13): long-video 3r++ MEASURED: a tag on the named star moved the first look from the foreground to it (Long #1 Betelgeuse).
- 2.1.0 (2026-12-13): a new organ, the metabolism: references/economy.md (E1 costs measured on our own transcripts: 274 k tokens a turn in a long session, helpers start at 76-110 k, batching halved a test drive, filtered inputs vs read-everything; E2-E7 how to save; E8 what never to cut; E9 tools tried), scripts/quiet.py (verdict lines + tail + exit code, whole output in a log) and scripts/agent_cost.py (per-agent turns, fixed start, peak, input, output), each with a self-test case; a body-map row, a top rule, a commands block. skill_lint now fails a plain description that contains ': ' (it broke the frontmatter today; only the official validator saw it), with a self-test case.
