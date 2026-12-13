# Long videos: built from Short comps, the first 30 seconds, say-see, packaging

Read when: planning, assembling or packaging a long (16:9, narrated) video.
History: moved verbatim from SKILL.md v0.30.0 on 2026-12-12; section ids were kept, so a bare "section 3d" anywhere in this skill means the section with that id (the core's index says which file holds it).
Sections:
- 3r. One long video from Short comps; small debris; clouds at x20,000; light under an M dwarf (2026-12-11)
- 3r+. The first 30 seconds of a long video (2026-12-12, Long #1 open rebuilt)
- 3r++. Words and pictures in a narrated long video (say-see)
- 5. Long video packaging (first long video of a Shorts channel)

## 3r. One long video from Short comps; small debris; clouds at x20,000; light under an M dwarf (2026-12-11)
- TESTED (code): Blender's lens shift is in units of the LONGER frame side (height for 9:16, WIDTH for 16:9). A comp
  that projects with shift * sensor_h is right for portrait only. Keep SHIFT in frame heights in the scene, set
  cam.shift_y = SHIFT * 9/16 for 16:9, write the height-unit value and the focal into the plate json, and let the comp
  read its lens from the json. With a horizontal sensor fit, px per radian = focal / 36 x the LONG side.
- TESTED: a chapter driver that imports each Short's comp and plays a window [t0, t1] of its timeline, stretched over
  the narration (skip the frame-0 glimpse and the end card), reuses old comps without rewriting them. Encode straight
  into 5-s H.264 chunks (crf 15, BT.709 tags): thousands of PNG frames fill a small drive.
  (The tags: set them inside the filter chain, references/camera-finish.md 3d, TESTED 2026-12-12; as CLI options
  after a filter chain they were lost and every Long #1 chunk came out tv,bt709,unknown,unknown.)
- TESTED (failed look): numpy debris (7,500 grains, leaves, clods) pulled by a 1/r^2 hole, seen from 24 m: the gravel
  is sub-pixel and sprite dust merges into a flat brown wall. Angular size decides, not particle count: small-scale
  destruction needs volumetric dust and a telephoto from >= 100 m.
- STUDIED (time-lapse practice; the x20,000 advice in this bullet is superseded by the CORRECTED test below: at such
  rates the 180-deg shutter smeared the deck to haze, so cap the cloud clock at ~x500):
  real cloud time-lapses use 0.5-3 s intervals (x12-x72 at 24 fps) and a shutter of
  about half the interval (180 deg); sharp frames of fast clouds look choppy. At x20,000 (an Earth day in ~5 s) a cloud
  moves km per frame: use a 180-deg shutter (sub-samples over half the interval), octaves drifting slightly differently
  so the deck morphs, and ramp the speed up from a legible x600.
  CORRECTED (TESTED, Proxima probe clip 12-11): at x30,000 a 6 m/s deck moved 7 km a frame, more than a 4 km cloud
  system: with the shutter it smeared into an even haze ("nothing moves"), without it, it strobes. Rule: a texture may
  move at most ~1/4 of its feature size per frame. Give the clouds their own clock capped at ~x500 (tabulated integral of
  min(rate, cap), so any frame renders alone); the on-screen counter carries the real x30,000. Measured: sky change per
  frame median 2.1 -> 0.24 levels, and the deck now visibly races across the frame.
  (The general time-rate test for anything that moves is in references/motion.md 3v.)
- STUDIED (computed): under a ~3,000 K star the sky looking INTO the star is mostly aerosol forward scatter in the
  star's own colour; with 60 % chromatic adaptation it reads brown, not pale grey-blue (0.6 -> 0.8 moved blue by
  7 levels). Brown is dark orange: lift the exposure so it reads cream; judge adaptation on the real plate.
- TESTED (synthetic): a stellar flare = a hot blackbody added to the quiet star, plus an eye adaptation state
  integrated over the whole video (fast up, slow down, reset at a flash-forward cut), gives the flash and the slow
  recovery with no fake effect. Draw a resolved sun with its own highlight curve, or its glare flattens it to a blob.
- TESTED (Proxima look-dev 12-11, before/after stills): (1) a highlight curve applied per channel clips R, G and B to 1
  and a 3,000 K disc goes white while the narration says "warm orange": compress LUMINANCE and keep the hue
  (out = x/Y * (1 - e^-Y)), spill only ~35 % of any clipped channel. (2) Point stars added BEFORE the global Reinhard
  curve lose their contrast: a point 4x brighter than the sky came out 0.89 vs 0.69; add points AFTER the curve with
  their own 1 - e^-x curve, a sharp core + a ~4 px irradiation glow (Venus-bright points look bigger than they are).
  (3) A flare glimpse at frame 0 at full exposure washed the whole frame to cream and the eye landed on the horizon;
  on the telephoto with a squinting eye (exposure x0.2, starting partly adapted) the sky reads blue-white, the white-hot
  patch erupts on the giant disc and the disc is the first fixation. (4) Changing any clock (here the cloud clock)
  moves every derived frame, frame 0 included: re-check the approved glimpse after it (a cloud band slid over the star).

## 3r+. The first 30 seconds of a long video (2026-12-12, Long #1 open rebuilt)
- STUDIED (YouTube Help + vendor data): Studio's "Intro" = share still watching at 0:30; a high value means the open
  matched the title/thumbnail promise. Early drop grows with length (Wistia via Async: -4.9 % in the first 2 % of 1-2 min
  videos, -17.3 % for 5-10 min). Benchmarks (60-70 % at 0:30) are vendor numbers: compare with our own longs.
- TESTED (eyes on our v1 open): a chapter driver that stretches a Short's window over a long narration can leave the
  open as ONE slow shot: 27 s of a round Sun, first visible change 8.4 s, the promised tear only at ~24 s (after the
  Intro window). Check every open with eyes before assembly: first change <= 2 s, no still stretch > 4 s in 0:00-0:30.
- TO TEST (working number): after 0:30 treat a stretch with no visible change longer than about 10 s as a defect; 26 s of dark static picture under narration failed on the Long #1 Mars dusk, and 4 s is the tested limit only for the first 30 s.
  (Where the numbers come from: the 26 s is in learning/2026-12-12-flowmaps.md (project file, not bundled), which
  lists "26 s of near-black Mars dusk" as a dead stretch of Long #1; the ~10 s is a working number set with this
  rule on 2026-12-12, not a measurement.)
  (The same Mars dusk chapter also drifted +7.5 s off its words, see 3r++. What counts as a change is defined for
  Shorts in references/camera-finish.md 3a+: an event, a cut or a counter; a slow push is texture. Whether that
  holds unchanged in a long video is part of this test. The fix after the render is in 3r++: same frame count,
  only the touched 5-s chunks.)
- STUDIED (applied, untested on analytics): open = the promise at frame 0 (the torn Sun), then a preview with ONE
  shot per coming chapter, cut on the words that name it ("your own backyard" -> Geminids). Cut it from the finished
  chapters at assembly (build_open.py + open_montage.json (project files, not bundled)): no extra render,
  frame-exact trims.
- MEASURED (as built for Long #1, 2026-12-12; not published yet, so its effect is TO TEST): the open is its own
  27.3 s chapter. The promise runs 0-11.4 s in three shots (4.45 + 3.99 + 2.92 s: tele, wide, tele); then seven
  preview shots of 1.0-1.4 s (the last 2.8 s) cut on the narration's words, 11.4-21.0 s; then the beach under the
  spine question, with the title card at ~21.8-25.7 s (3.9 s: longer than the STUDIED <= 2 s in section 5).
  Chapters join with 1.5 s dissolves. The end is a 19.8 s chapter from 386.6 s: the last line ends at 400.4 s,
  then 6 s of calm picture under the end screen to 406.4 s.
- TESTED (sound_sync on the no-voice bed): give each previewed world its own air and its note in the phone band (Mars'
  thin-air bed is below 300 Hz: use a wind band; vacuum gets a shimmer, not air): +3..+12 dB at each onset. A tele <->
  wide cut inside one scene keeps the scene's sound (a new angle is not a new event). sound_sync under-rates events
  < ~2 s apart (it compares with the +-2 s median): use per-cut phone levels for montages.
  (sound_sync = `scripts/sound_sync.py`.)

## 3r++. Words and pictures in a narrated long video (say-see)
STUDIED (Mayer temporal contiguity: 8/8 tests, median d = 1.31; Mital et al. 2011: gaze clusters on motion) +
TESTED on Long #1 (learning/2026-12-12-say-see.md (project file, not bundled)):
- A Short's comp stretched linearly under new narration drifts off its words: measured +14.7 s (red giant showed 10x
  while the voice said "a hundred and fifty times"), +9.7 s (Geminid stack), +7.5 s (Mars dusk).
- Anchor every visible event to the word that names it (long_comp time_map anchors, PCHIP); check with saysee.py.
  Picture may lead its word by up to 3 s, never lag it by more than 1 s (our window; the source says simultaneous).
  `scripts/saysee.py PLAN.json` checks this window from the narration wavs and an event list (word onsets are estimated to about 0.3 s, so check a borderline case by ear).
  long_comp and its time_map are project code (project file, not bundled); the rule works without them: move each
  event's picture time until it sits inside the window of its word.
- Events nobody names go in pauses, not under a sentence about something else.
- Re-check every shot reused by time (montage, thumbnails) after a time map changes.
- Give each named event a small sound through the same time map (ping / glass fifth / swell peaking ON the event);
  under narration the ducking keeps them 14-15 dB below the mix (measured), inside the 12-16 dB rule.
- TESTED 12-12: timing is not meaning. "Saturn slides in front of the Sun... and the spray lights up" was on time,
  but the picture showed the jets going DARK (Enceladus in Saturn's shadow); what lit up was the E ring (made of that
  spray) in forward scatter, and nothing told the viewer so. Check that the words describe what the eye sees at that
  moment, not only that an event lands near its word. A small pointer tag on the word ("the spray / Saturn's E ring,
  lit from behind") fixes it without re-voicing. Tags sit beside the sky object, never on it.
  MEASURED 2026-12-13 (eyes saliency on Long #1 Betelgeuse stills): in a still 12-s setup under "Betelgeuse, the red
  star in Orion's shoulder" the first look went to a rock spire in all three frames, never to the 2-px star; with a
  30-px cream tag beside the star (leader line, in on the word, out before the next line) the first look went to
  the tag. Time the word from the line's own pauses (its start in the timeline + the pause before the name).
- TESTED 12-12, fixes after the chapters are rendered (post_long.py (project file, not bundled)): chapter lengths
  are fixed by the narration, so a dead stretch under words cannot be shortened; fix the picture at the same frame
  count, redoing only the touched 5-s chunks.
- Re-encoding a chunk (brightness step in the dark), TESTED 12-12 in the same fix pack:
  Decode AND encode with scale flags=accurate_rnd+full_chroma_int: without them each yuv->rgb->yuv trip
  darkened Y by 1.27 levels (a visible step where a fixed chunk meets an old one in the dark); with them the round
  trip measured PSNR Y 51.2 dB and a 0.02-level shift.
  (Search words: re-encode darker, brightness step between chunks, patch a chunk. `scripts/held_grain.py` makes its
  file round trip with these flags. The colour tags of the same encode: references/camera-finish.md 3d.)
- Filling a dead stretch, TESTED 12-12 in the same fix pack: A slow push (z 1.08-1.10, smoothstep) anchored
  ON the burned-in CGI label keeps the label still (it only grows); add held grain BEFORE the push so it moves with
  the picture; a pointer tag that tracks a moving point is drawn at 4x and reduced, so it slides smoothly.
  (Scope of the push size: z 1.08-1.10 = 8-10 % is this post push on a 16:9 long-video chunk under narration. The
  "slow push <= 3-5 %" in references/camera-finish.md 3a+ is the STUDIED limit for a camera move a crew could make
  in a shot. Held grain: references/lookdev-night.md 3t and `scripts/held_grain.py`; it is for a locked camera,
  which is why it goes in before the push.)
- Black-level targets for a dark chunk are in references/camera-finish.md 3a+ (darkest 1 %: with air 20-50/255,
  dusty Mars air 20-40, night with air 8-18, vacuum ~8-10). This skill has no tested recipe for lifting a too-dark rendered chunk in post.

## 5. Long video packaging (first long video of a Shorts channel)
STUDIED (YouTube Help / Creator Insider / third-party data, 2025-2026):
- Shorts viewers are NOT pushed to long videos automatically: build the bridge yourself (Related video on the best
  Shorts, pinned comment, community post). Related video, pinned comments, chapters, Test & Compare and clickable
  description links can require advanced features (ID or video verification).
- STUDIED (YouTube's chapter rules as carried by the yt-chapters skill; our Long #1 list was validated against them on 2026-12-12, the video is not public yet): chapters appear only if the first one is 0:00, there are at least 3, and each lasts at least 10 s; one broken rule silently turns the whole list off. Companion skill: yt-chapters.
- Pay off the click within 5-10 s; title card <= 2 s; no logo intro; re-hook mid-video; outro < 25 s.
- STUDIED (YouTube Help + vendor advice, 12-12): end screen = last 5-20 s, 2 elements (one video + subscribe) over a
  calm picture; name ONE specific next video, but say it out loud only if it is already out - an element can be
  swapped after publishing, a spoken line cannot. Read end-screen click rate WITH the retention at the outro.
  Scope of the numbers: YouTube allows an end screen in the last 5-20 s of a video that is >= 25 s long, with up to
  4 elements at 16:9 [YT Help 6388789, references/algo.md]; 2 elements (one video + subscribe) is what we use.
  The "outro < 25 s" above is a separate STUDIED number about the outro's length, not an end-screen limit.
- Test & Compare: up to 3 titles and/or thumbnails, judged by watch-time share; up to 2 weeks; Premieres qualify
  after they end; editing during the test stops it; with no clear winner the first uploaded version stays
  (references/thumb.md, references/algo.md).
- Order a multi-segment video by rising stakes; never open with the weakest picture right after a big promise.
- TESTED (making the Long #1 thumbnails, 5 rounds with eyes, learning/2026-12-12-thumbnail-make.md (project file,
  not bundled)):
  - Render thumbnail stills from the comp WITHOUT the burned-in label/clock (switch the overlay off): the label is the
    brightest thing on a still, it fools subject detection, and painting it out next to a glowing Sun leaves boxes.
  - The words never cover the sky object: two lines in the left third beside it, split labels at the horizon's height;
    the lower-right corner stays free (duration badge).
  - Check at 246x138 and 168x94: words at >= ~20 % of the height read at 168 px, 13 % is borderline; a person at ~19 %
    of the height still reads as a person at 246 px.
    In px on the 1280x720 design grid: 0.20 x 720 = 144 px, 0.13 x 720 = 94 px. This TESTED working size wins over
    the 58 px in references/thumb.md, which is the STUDIED legibility floor (58 / 720 = 8 % of the height).
    UNRESOLVED: cap height vs line block. The record does not say whether the ~20 % is the cap height or the height
    of the line block (for comparison, the Impact cap in references/thumb.md is 146-150 px). Measure it on the next
    thumbnail.
  - Moving a sun between two frames: mask it, rebuild the sky by normalised convolution, add the other sun's excess
    over ITS local sky (row medians leave stripes). Tint any bloom warm, or an orange sun turns neon yellow-green.
