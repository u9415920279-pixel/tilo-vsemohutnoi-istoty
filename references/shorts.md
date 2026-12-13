# Shorts craft: frame 0 and the first 3 seconds, the viewer trap, voiceless Shorts, a machine as a character

Read when: planning, cutting or checking any Short (hook, captions, pacing, loop, no-voice sound story).
History: moved verbatim from SKILL.md v0.30.0 on 2026-12-12; section ids were kept, so a bare "section 3d" anywhere in this skill means the section with that id (the core's index says which file holds it).
Sections:
- 1. Frame 0 and the first 3 seconds (Shorts)
- 1b. The viewer trap (gate -> promise -> pace -> loop)
- 1c. Voiceless Shorts: captions carry the facts, sound carries the feeling (2026-12-12)
- 1d. A machine with a character in a voiceless Short (Philae, 2026-12-12)

## 1. Frame 0 and the first 3 seconds (Shorts)
Source: 10 breakout space Shorts (Nov-Dec 2026) taken apart frame by frame; our own analytics.
- STUDIED: something moves at frame 0 (no fade, logo or still) - 9 of 10 breakouts.
- STUDIED: frame-0 text = the surprise itself (a claim or "what if"), <= 10 words, top third, 2 lines. A date/place line
  goes second, never alone. (TESTED once on our own re-cut: the payoff + text at frame 0 got ~6x the views, see
  the TESTED line below.)
- STUDIED: sound at full level within 0.3 s; a visible change (cut, zoom, number swap) at ~2 s.
- STUDIED: an on-screen counter makes a slow event move within 3 s.
- STUDIED: something familiar (Earth, a person, the Sun) sets the scale; a dark opener needs ONE big glowing subject.
- TESTED (own analytics): ground-POV spectacle ("what you'd see standing there") holds 45-48% of viewers;
  concept/sound/"nothing happens" openers 17-29%. Caveat: since 2025-03-31 Shorts views count every replay (and TV
  co-view estimates since Nov 2026), so engaged/views runs low on loop-heavy Shorts; compare like with like, or read
  Studio's own "stayed to watch" (references/algo.md).
- TESTED: a re-cut with the payoff + text at frame 0 got ~6x the views of the first cut.
- TESTED (our 28 Shorts, retention curves): the 80k hit was not the best in swipe-stay rate (37.5% vs a 35-48%
  normal) but 60% watched to the last frame and many rewatched (average view 96%). Judge a Short by end retention and
  rewatches, not only by the swipe rate. Loop-friendly endings (last image leads back into frame 0) get 115-155%.
  (CORRECTED by 1b, 14 own Shorts, 2026-12-11: the 115-155 % stands, but a pixel match between the last and the
  first frame did not go with % viewed (rho +0.19, p 0.52), and the 155 % Short had a question loop, no pixel loop.
  Read "loop-friendly" as a story or question loop; the image match alone is not the cause.)
- TESTED (Mercury Short, eyes on the final 2026-12-10): a frame-0 "glimpse of the climax" fails when the climax IS a
  stop. The glimpse of the Sun stalled at its peak held 4.3 s with nothing moving (first change 4.7 s). Fix without new
  plates: glimpse the span that runs INTO the stop (bead breaks the horizon -> disc swells for 1.8 s -> eases to the
  stall over 2.8 s). Motion from frame 0, the counter ticks, and the frame still says "it stops". For any slow or
  stalling event, choose glimpse keys where the subject moves >= half its own size in the first 2 s.
- TESTED: the three worst formats: a lab experiment (6.6% stayed), a sound concept with nothing to see (18%), an
  event where nothing visibly happens for most of the Short (28.5%, steady slide after ~5 s). Show a visible change
  every 3-5 s.
- STUDIED (values study): captions are often the brightest thing in the frame; set them at ~200-230 px from the top
  of a 1920 frame with fill ~230, not 255, so the subject owns the brightest pixels.
  The ~200-230 px is the studied starting value (the frame is 1080x1920, px counted from the top). TESTED numbers
  refine it: caption top >= 190 px under a one-line clock, >= 210 px under a two-line info block (see 1c "Layout";
  canonical in references/camera-finish.md 3d and 3l).

## 1b. The viewer trap (gate -> promise -> pace -> loop)
Sources: YouTube Help 12220281 (definitions), Galloway/Gileta 2023 (5,400 Shorts, 3.3 B views), Jenny Hoyos (Creator
Science 167), vidIQ loop case, Loewenstein's information-gap theory. Creator numbers, not YouTube's: YouTube publishes
no thresholds.
Check the plan with `scripts/trap_check.py SHORT_DIR` before the final render. It reads beats.json and the caption list and has a voiceless mode (a sound event by 0.3 s, a caption on screen at frame 0, a picture event at least every 5 s, a tail of at most 1.5 s). Filled plan files with every key explained: `assets/plan-template/`.
(A narrated Short keeps its frame-0 text in caps_spec.json; the script reads it from there.)
- Facts: a view = every start incl. replays; an engaged view = stayed past the first seconds, no loops; "stayed to
  watch" (Studio only) is the real gate number. Our engaged/views proxy (30-48 %) is diluted by replays.
- STUDIED: viewed-vs-swiped < 60 % rarely spreads, 70-90 % is where breakouts sit; first second "like a thumbnail".
- STUDIED, 1 GATE (0-1.5 s): frame 0 = the payoff's most striking moment, moving; 3-10-word text = the surprise; first
  spoken word <= 0.5 s (a silent opening under the text wastes the gate); words a 10-year-old reads. Voiceless Shorts
  (owner, 2026-12-12): the first SOUND event <= 0.3 s and the frame-0 caption carries the surprise instead.
  Labels inside this bullet: the payoff + text at frame 0 is TESTED (section 1: the re-cut got ~6x the views, one
  pair); the first spoken word <= 0.5 s stays STUDIED. One voice-start number for a narrated Short: aim at
  0.1-0.3 s (references/story-doc.md), <= 0.5 s is the limit trap_check passes (it fails above 1.5 s).
- STUDIED, 2 PROMISE (by 3 s): curiosity needs a SPECIFIC open question - tell the viewer what to wait for and put a
  counter on screen that runs toward it (clock, distance to closest approach, day count, separation closing).
- STUDIED, 3 PACE: a turn every 3-5 s ("but / then / so"); no silent hold > 0.8 s unless the picture changes hard in
  it; payoff at 75-90 % of the length. (Total length: no tested number in this skill. The narrated word budget in
  references/story-doc.md assumed 25-33 s; 1d counts utterances "in 30 s".)
- STUDIED, 4 LOOP: end <= 1-1.5 s after the payoff (Hoyos: one second cut from the end lifted retention 83 -> 88 %);
  the last line (read aloud, or the last caption in a voiceless Short) must run into the first; the last picture leads
  into frame 0.
- TESTED (14 own Shorts, 2026-12-11): a pixel match between the last and first frame did NOT go with average % viewed
  (rho +0.19, p 0.52): the best pixel loop got 84 %, the best viewing (155 %) had no pixel loop but a question loop
  (viewers rewatch to count "five images"). Build the loop in the story, not only in the pixels.
- TESTED (trap_check on 4 Shorts in production, 2026-12-11): every one ran 1.9-4.0 s past the last word, and the
  Apophis cut opened with 2.3 s of no voice. These are now fixed before render, not after.

## 1c. Voiceless Shorts: captions carry the facts, sound carries the feeling (2026-12-12)
Sources: Szarkowska & Gerber-Moron 2018 (PLoS ONE, eye tracking at 12/16/20 cps); Mayer's modality principle (17/17
tests, median d 1.02; failed to replicate on a lightning animation, Erasmus); silent-film intertitle practice.
Run `scripts/caption_lint.py CAPS.json --beats beats.json` before film_finish (exit 1 on FAIL).
film_finish is the project's finish tool, the one that draws the captions (project file, not bundled); the finish
rules are in references/camera-finish.md 3d.
- Layout (frame 1080x1920, px from the top; canonical in references/camera-finish.md: 3a+ for the subject
  zone, 3d and 3l for clock and captions): subject and figures inside y 0.15-0.65 of the height (the safe box,
  0.15 x 1920 = 288 px to 0.65 x 1920 = 1248 px; this is the 9:16 correction in 3a+, and the TESTED black-hole
  Short in 3l kept its subject at 0.2-0.65, inside it). TESTED (3l, 3d): a one-line clock sits at 90-140 px; a
  two-line info block reaches 165 px (y 92-165 px in 3d). Captions start at >= 190 px under a one-line clock
  (3l) and >= 210 px under a two-line block (3d). Keep the value
  in the caption list ("top" of each caption), not in a hand edit: regenerated cards dropped a hand-set top once
  (camera-finish 3d). Fill ~230, not 255 (section 1).
- MEASURED (the project's finisher, read 2026-12-13): captions in Segoe UI Semibold 56 px at 1080 wide, centred,
  line spacing 0.22 x size. Ink height: one line 56 px (cap height 39 px), two lines 129 px, three 202 px; with
  top 210 px two lines occupy y 229-358. A line wider than 1000 px (about 36 characters) is shrunk until it
  fits, down to 30 px. The CGI label of a voiceless Short (DART): 'CGI · reconstruction' in light grey with a
  soft shadow, ink 19 px tall at x 65-273, y 176-195 (top left). The long video's label is one centred line,
  'CGI · simulation · timelapse', above the clock.
- STUDIED: with a caption on screen viewers spend ~40-60 % of its time READING it, not watching. Comprehension was
  equal at 12, 16 and 20 cps, but slow captions get re-read (2 of 3 vs 1 in 5). Read once, then leave: hold about
  the 15-cps reading time, at most ~2.6x it.
- STUDIED: animation + voice is understood better than animation + text, most of all when the content is fast and
  dense (both text and picture use the eyes). Voiceless costs comprehension; shrink the cost, don't ignore it.
- STUDIED: <= 15 cps for an international feed (same-language norm ~15; fluent readers 17-20; ~28 breaks
  comprehension). 2 lines (3 at most), one idea per caption, change it on a cut or beat.
- STUDIED: "text sets up, picture pays off" - a NEW caption appearing pulls the eye, so no caption onset from 0.5 s
  before a big event to 1.0 s after it. Put the line before the event ("6 minutes later, the ground shakes" lands
  0.75 s before the shake), or after its first second. caption_lint.py checks exactly this window (its constants:
  HIT_LEAD 0.5 s, HIT_FREE 1.0 s).
- STUDIED: block captions, not word-by-word: scrolling word-for-word text drew ~2x the fixations (Martinez & Linder
  2010). Break lines at phrase boundaries, never after "the / of / in / over" (equal comprehension, higher load).
- TESTED (lint on 3 Shorts in production): narrated scripts turned 1:1 into captions ran at 15-17 cps, and 3 of 3
  had a caption appearing on a hit. Rewritten to 10-15 cps with >= 1 s of no new text at every hit (0 FAIL, 0 WARN).
  What is TESTED here is the lint run; the caption numbers above stay STUDIED and their effect on viewers is the
  TO TEST below.
- TO TEST: voiceless vs voiced on this channel (15 scheduled Shorts keep their voice, the new ones have none):
  compare stayed-to-watch, average % viewed and end retention by topic type from 12-28.

## 1d. A machine with a character in a voiceless Short (Philae, 2026-12-12)
Sources: Juslin & Laukka 2003 (Psychol Bull, 104 vocal + 41 music studies: one shared emotion code); Read & Belpaeme
2014 (HRI: robot non-linguistic utterances are read through the situation; aligned sound + action amplifies) and
2015/16 (heard as prototypical categories); Scholl & Tremoulet 2000 + Heider & Simmel 1944 (self-propelled change
reads as alive). `scripts/nlu.py demo OUT.wav` makes 5 utterances and measures them against the intent.
- STUDIED: the feeling comes from the shared code: joy = fast, high, wide, bright, rising end; sadness/tired = slow,
  low, narrow, dull, falling, soft; alarm = fast, high, irregular; a rising end = a question.
- STUDIED: the picture decides how a machine's sound is read. One short utterance per story beat (<= ~5 in 30 s), ON
  the frame it belongs to, its feeling agreeing with what we see; replace a generic ping there, don't stack on it.
- STUDIED: show self-propelled change where the facts allow it (Philae's real spin-up after touchdown, flywheel off,
  ~13 s per turn) - it reads as alive without any sound.
- MEASURED (nlu.py): a small glassy radio tone (partials 1-3, 7 Hz vibrato, a consonant tick per syllable, log
  glides) met all 5 cue checks: alarm 2182 Hz / 12.8 syl/s, tired 676 Hz / 2.0 syl/s / centroid 1026 Hz, joy and
  question end +21 / +36 st/s, uh-oh and tired -18 / -6.7 st/s.
- MEASURED (Philae mix, phone band 300-4000 Hz): the first gains sat 1-10 dB UNDER the bed (breathing, heart, drone)
  = gone on a phone; +3.4 to +4.7 dB over it shows each utterance as its own contour. Silences and peak unchanged.
- Own timbre, never a film robot's voice; the description says the machine's voice is sound design.
- TO TEST: the owner's ear; after 01-05, retention around the beats vs the voiceless Tanis/DART (n = 1, a hint).
