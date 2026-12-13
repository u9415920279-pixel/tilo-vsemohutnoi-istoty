# Sound, music and narration: mixing numbers, the dopamine cycle, dread music, Kokoro TTS

Read when: any sound design, score or mix: loudness and true peak, music level and ducking (long video vs Short), the phone band, silence before a hit, event sounds of a voiceless Short, narration with local TTS (Kokoro).
History: moved verbatim from SKILL.md v0.30.0 on 2026-12-12; section ids were kept, so a bare "section 3d" anywhere in this skill means the section with that id (the core's index says which file holds it).
Sections:
- 3c. Sound and music
- 3c+. The dopamine cycle and dread music for Shorts (2026-12-11)
- 4. Narration with a local TTS (Kokoro-82M)

## 3c. Sound and music
Scope of 3c: a narrated LONG video, the music mixed under the narration (music 12-16 dB under the voice, ducking
8-12 dB, silences counted per 6-8 min). The loudness target (first bullet) holds for every upload, Shorts too. The
Shorts numbers (music laid on a finished mix: duck 7 dB, 8-9 dB under the voice in the gaps; the build-silence-hit
cycle) are in 3c+.
STUDIED (3 leading space videos measured with ebur128 + numpy; published mixing studies):
- Master -14 LUFS integrated, true peak <= -1 dBTP; LRA 5-8 LU narrated (music-only stretches 10-12).
  TESTED (black-hole Short, 12-10): asking loudnorm for TP -1.0 landed at -0.86 dBTP after the AAC encode; ask for
  -1.5 to land under -1 (measured -1.35, still -14.3 LUFS). Always re-measure the encoded file, not the WAV.
  YouTube turns loud uploads down, never quiet ones up.
  `scripts/loudnorm.py IN OUT` does the two passes (default -14 LUFS, TP -1.5); `scripts/av_check.py` re-measures the encoded file.
  (Per the docstring of loudnorm.py: an MP4 output gets AAC 256 kbit/s at 48 kHz, a video stream is copied
  untouched, a WAV output stays PCM.)
- Music 12-16 dB under the voice (target 14; both narrated leaders measure ~14); rises to body level in holds.
- Ducking 8-12 dB, attack 80-150 ms, release 0.6-1.0 s, driven by the narration envelope with gaps < 0.6 s merged.
- Under the voice cut the music 4-6 dB at 2-5 kHz, roll off above 8 kHz, keep the bass. Music-only stretches stay
  dark (pads low-passed at 1.5-3 kHz).
- True silence is rare: one 2-3 s drop-out per 6-8 min at the biggest turn; elsewhere 1-1.5 s dips of 10-20 dB.
  THREE SILENCE DEVICES, not one rule:
  (a) the cut before a hit: 0.3-0.6 s with everything cut, right before the hit. Long video: only into the 2-3
      biggest reveals, after a riser ("Transitions" below). Shorts: the SILENCE step of every build-silence-hit
      cycle, 2-4 per Short (3c+).
  (b) the drop-out: 2-3 s of true silence, once per 6-8 min of a long video, at the biggest turn (this bullet).
  (c) the dip: 1-1.5 s with the level 10-20 dB down, NOT silence, everywhere else in a long video (this bullet).
  The text does not say whether (a) counts against the "rare" of (b): the counts above are each device's own.
- Arc: open ~12 dB under body level and reach it in 10-20 s; one long +10 dB crescendo over 2-3 min; drop 8-12 dB
  at ~80% for the loneliest moment; rebuild into the finale.
- Harmony: warm major/sus2 add9 for home; jump up a major third for wonder; relative minor for far, lonely places;
  dread = no third, a 36-41 Hz drone with slow beating, sparse high pings. 40-60 bpm, no drums. One instrument
  palette for the whole video; change mood by harmony and register.
- Transitions: 2-4 s crossfades on the picture dissolves with the chord change there (as built in our first long
  video the dissolves are 1.5 s and the chord changes inside them: the sound follows the picture's dissolve); risers only into the 2-3 biggest
  reveals, with a 0.3-0.6 s cut to silence before the hit (silence device (a) of the list above).
- Synth recipes: warm pad (5 saws +-8 cents, low-pass 1.8 kHz, 5 s reverb); cold drone (E1 + beating fifth, stretched,
  swept noise band, random pings, 8 s reverb); low riser (noise 200 Hz -> 4 kHz + saw up an octave, -30 -> -6 dB, cut
  before the hit); sub impact (sine 55 -> 32 Hz, 2.5 s decay, peak -6 dBFS).

Order of sound steps for a narrated long video (the build of our first long video; its master is not finished, so
the order as a whole is TO TEST; the numbers of each step are the ones in this section):
1. Narration first, one wav per line. The line lengths and the holds between them ARE the timeline (section 4;
   references/long-video.md 3r).
2. Beds per chapter (air, wind, the room of the place). No air, no bed: there the score carries the scene (the
   'shimmer' a vacuum world gets in 3r+ is a voice of the score, not a bed; as built, Enceladus has no bed).
3. Event sounds at the picture events, on the same ANCHORED timeline as the picture. TO TEST (patched 2026-12-12,
   the mix not re-run yet): a ping left on the chapter's own clock sat at 29.5 s while its word and picture had
   moved to 35.2 s. Each event sound needs energy in the phone band (3c+). Level: under
   narration they sit 14-15 dB below the mix (MEASURED in our build, inside the 12-16 dB rule; references/long-video.md 3r++).
4. Music 12-16 dB under the voice, ducked 8-12 dB by the narration envelope; then the silence devices (a)-(c).
   As built in our first long video (12-12; TO TEST on a phone): the score sits 11 dB under the voice, not 14,
   because 14 dB under was judged inaudible on a phone speaker (the phone lesson in 3c+); ducking 10 dB.
   How it was measured there (MEASURED from the mixer's code): RMS of the score against RMS of the narration over
   the samples where the narration envelope is above 0.9, full band. UNRESOLVED: 11 (as built) or 14 (STUDIED);
   decide by an A/B of two small copies on a phone, and start at 11-12 until then. How the 14-15 dB of the event
   sounds (step 3) was measured is not recorded, and whether they must beat the SCORE (not only the bed) is open:
   the test that decides is `scripts/sound_sync.py` (each event needs its own onset and a phone-band jump).
5. One mix; `scripts/loudnorm.py MIX.wav MIX_14.wav`; mux with the picture (the tested command is in references/commands.md,
   'Mux a long video'); `scripts/av_check.py FINAL.mp4 --long`
   re-measures the encoded file.
6. The speech recogniser on the final narration, and `scripts/saysee.py` for the say-see window.

## 3c+. The dopamine cycle and dread music for Shorts (2026-12-11)
STUDIED: Salimpoor et al. 2011 (Nat Neurosci 14:257). Dopamine is released twice: in the caudate during the
ANTICIPATION of a peak, and in the nucleus accumbens AT the peak (the chills). Blumstein et al. 2010 and 2012:
chaotic noise and abrupt UPWARD pitch jumps raise arousal (p < 0.0001 and 0.029 in 10-s test pieces). The effect
vanished under a calm video, so the picture must agree with the sound. Further study: Vox on Dunkirk's Shepard tone,
two composer lessons, The Conversation and Scientific American on horror scoring.
TESTED on our channel: our most viewed Short had an ordinary swipe-stay rate, but 60 % watched to the last frame and
the average view was 96 %. Its sound was an 18 Hz bed, breathing, a heartbeat and silence before the impact.
THE PHONE BAND, one definition: 300-4000 Hz. That is what scripts/sound_sync.py measures (it zeroes everything
below 300 Hz and above 4000 Hz) and what a mix must pass. One TESTED block below used a wider 180-8000 Hz band;
its numbers stay as measured and are marked there.
- The cycle, 2-4 times per Short, the biggest at the payoff:
  - ANTICIPATION: rotate the device so Shorts do not sound alike. Options: a heartbeat and breathing that speed up;
    a Shepard-Risset rise (octave partials gliding under a bell-shaped loudness curve, 0.12-0.17 oct/s); a distorted
    bass pulse with accelerating tempo (72 -> 150 bpm); a semitone string cluster with tremolo, an upward glissando
    and 40-70 Hz roughness (Psycho's scream quality); a clock that speeds up.
  - SILENCE: 0.3-0.6 s with EVERYTHING cut, ambience too. Put it in a voice gap; the voice must never be cut.
    A variant cuts only the music and lets the voice alone lead into the hit.
    (This is silence device (a) of 3c. The 2-3 s drop-out and the 1-1.5 s dips of 3c are long-video devices. Cut
    it on the reverberated mix, see the TESTED "breath before a hit" line below.)
  - HIT: for dread, a braam (detuned saws on root, fifth and octave, a filter that snaps open, saturation) plus a
    stinger (a cluster that jumps up 3 semitones in 0.12 s, plus a noise burst). For awe, a soft felt thump plus a
    warm chord a major third up.
- Bed under the whole Short: a metallic drone. Use a sine plus an octave of 3 detuned voices plus a minor second
  that clashes, through a comb at ~85 % feedback cross-faded by a 0.045 Hz LFO, with a 650-1900 Hz band hard-clipped
  for grit. Never static.
- Gentle or sacred topics (a Nativity sky) get eerie wonder, not horror: glass notes, no clash, a major-third bloom.
- TESTED (our mixes, phone band 180-8000 Hz vs full):
  (Scope: the 9 dB, 3.5 dB and +4.6 dB below were measured in this wider 180-8000 Hz band; no re-measure in
  300-4000 Hz is recorded. The band a mix must pass is 300-4000 Hz, see the top of 3c+. A sound that lives at
  180-300 Hz passes the wide band and fails the real one.)
  - A braam with a strong sub sat 9 dB lower on a phone, and its sub ate the peak headroom. Sub at 0.22 plus a
    180-1600 Hz tanh band brought the gap to 3.5 dB. The flare hit came out +4.6 dB louder on phones than the old mix.
  - Heartbeats and impacts need a 200-950 Hz 'skin' transient plus the 3rd partial, or a phone plays nothing.
  - A Shepard tone with harmonics from 55 Hz filled 70 Hz-12 kHz and sat on the voice. Start it at 2x the root,
    use 5 octaves, and keep pure sines for awe. While the voice speaks, cut the music by ~5 dB at 2-5 kHz.
- Pipeline: lay the music on the FINISHED mix (voice plus effects). Read the voice files only to find where speech
  is: duck the music 7 dB under it, keep music 8-9 dB under the voice level in the gaps, and check that no silence
  crosses a word before rendering. This retrofits every Short without rewriting its sound script.
  (Scope: Shorts with a voice track, music added on top of a finished mix: duck 7 dB, music 8-9 dB under the voice
  in the gaps. A narrated long video uses the 3c numbers: music 12-16 dB under the voice, ducking 8-12 dB.)
- TESTED (12-11, a scheduled Short re-measured): a score that lives in the bass is no music on a phone. The drone,
  infra, braam and shepard score had ~82 % of its energy below 300 Hz and sat 8-12 dB under the sound in the phone
  band between the hits: on a phone speaker only the hits were left. Fix: a phone layer - a dark music-box ostinato
  (i-VI-iv-V at 4x the root, ~290-700 Hz) plus a pad, faster through each build, cut in the silences, a high bell
  chord on each hit; music vs sound in 300-4000 Hz went from -8..-12 dB to about -1..+3 dB. Rule: between the hits
  keep the music within about -3..+3 dB of the sound in the phone band, and listen to a small copy on a phone
  before re-uploading many videos.
- STUDIED (Ben Burtt, WALL-E): put a sound with everything that moves; build sound and picture together; let a sound
  change with the state of what makes it; the best sound is the one nobody notices was designed.
- TESTED (voiceless Tanis + DART, `scripts/sound_sync.py SOUND.wav beats.json`, phone band 300-4000 Hz):
  - Every visible event needs a sound a PHONE can play: a 25-45 Hz quake rumble left the phone-band level unchanged
    at the shake (-25.5 dB before and after). Fixed with a rustle + pebble rattle (300-3000 Hz) and a 150-600 Hz blow.
  - The event's sound must beat the bed in the phone band: the score sat 6-20 dB above every place sound and buried
    the seiche. Duck the score above ~250 Hz for 1.5 s (6-8 dB) on the event and keep the sub rolling.
  - A breath before a hit is cut on the REVERBERATED mix: cutting the dry tone 0.35 s early left a 2.6 s reverb tail
    in the gap. Ducking the wet score gave -27 -> -42 -> -29 dB, which reads as build -> silence -> hit.
  - The reward lands ON the event: a 4-ping glass chord within 36 ms (+14 dB), not a quiet ping 0.2-0.45 s late.
  - A visual ramp gets a sound ramp; a visual jolt gets a hit. Read the comp before scoring an event (a hit on the
    surface waves would have been unmotivated: the shake ramps over 0.7 s there).
  - A slow-motion entry needs its own cue (a tone falling 220 -> 70 Hz plus a swoosh: onset 6.5x at 1 ms lag); a
    held breath alone is too quiet.
  - Check AFTER the music too: music cycles timed to a narration put a hit on a glow captioned "in total silence"
    and the BIG hit on a cut instead of the payoff. Re-time the build -> silence -> hit cycles onto what the viewer
    SEES, mute the music where silence is the content, one big hit per Short on the payoff (Tanis shake 8.9x on
    time, 1054 nebula +1.5 -> +13.8 dB).

## 4. Narration with a local TTS (Kokoro-82M)
- TESTED: flowing 9-13-word sentences sound better and are heard better than telegraphic lines.
- TESTED: emphasis = a short break BEFORE the key word; "!" does nothing.
- TESTED: splitting every sentence into its own chunk narrows the melody (13 -> 11 semitones).
- STUDIED (model code + measured style vectors): style dims 0-127 = timbre, 128-255 = prosody predictor.
  Blending voices averages the prosody flat (our 3-voice blend was flatter than each voice alone).
  Experiments: keep the blend's timbre but take the prosody half from one voice; push the prosody half away from the
  mean voice (gain 1.2-2.0); pin one style row so short chunks keep the long-line melody.
  Accept only if melody range >= 14.5 st, accents >= 3/s and a speech recogniser still hears every word.
  (CORRECTED by the TESTED block of 12-10 just below, which closed all three experiments: the prosody half from
  one voice works; gain does not help; pinning a row changed nothing. This gate stays as history: no single style
  vector reached both the 14.5 st and the 3/s target, and the adopted setting measured 2.68 accents/s, under 3/s.
  What the test supports: melody range >= 14.5 st, every word still heard (WER 0), and the accents carried by the
  TEXT, a break before the key word.)
- TESTED (12-10, 9 variants, same 67-word text, WER 0 for all): taking the prosody half from am_fenrir lifts the
  melody of our 3-voice blend from 13.0 to 15.6 st (pro benchmark 15.7). Prosody gain does not help: x1.4-1.8 on the
  blend kept 12.5-12.8 st, and on fenrir x1.3 -> x1.5 lowered accents 2.68 -> 2.51/s. Pinning a style row changed
  nothing (13.1-13.2 st). Range and accents trade off between voices (lewis 3.58/s at 10.3 st, fenrir 2.8/s at
  14.6 st), so no single style vector reaches both targets. Use fenrir prosody x1.3 and carry accents in the TEXT
  (break before the key word).
  THE ADOPTED, TESTED SETTING is this last sentence, "fenrir prosody x1.3"; read with the first sentence of this
  bullet it is the blend's timbre with the prosody half from am_fenrir (our reading; the blend's voices, weights
  and speed were not recorded here when this was written; they are now, in the recipe bullet of this section,
  added 2026-12-12).
  "x1.3" is the prosody gain of the STUDIED block above: the factor that pushes the prosody half of the style
  vector (dims 128-255) away from the mean voice. "Prosody gain does not help" means that RAISING it did not help
  (x1.4-1.8 on the blend, x1.3 -> x1.5 on fenrir); x1.3 is the lowest gain the test lists for fenrir, and this file
  does not record fenrir at x1.0. Measured for it: 2.68 accents/s, WER 0; the 15.6 st is given for "the prosody
  half from am_fenrir" without a gain named.
  The recipe as run for the long video of 2026-12 (project tool kokoro_tts.py, not bundled): voices am_fenrir 0.4 +
  bm_fable 0.3 + bm_lewis 0.3 (style vectors mixed linearly), speed 0.92, sentence pause 0.5 s, clause pause 0.3 s,
  beat 0.8 s, one pass per line, the prosody half from am_fenrir with gain 1.3. In the script "|" is a dramatic
  beat, "{0.88}" slows a chunk and [word](respelling) fixes a homograph. Measured for this blend before the prosody
  swap: 2.7-2.9 accents/s (Shorts narrators 2.9-4.1; the earlier blend fenrir 0.6 / fable 0.2 / onyx 0.2: 2.25).
  The checks named in this section are project tools, not bundled: a local speech recogniser run on every line
  (WER against the script; any Whisper does it) and a narration meter (words per second, pauses per 10 words,
  melody range in semitones, accents per second). TO TEST as a rule: run the recogniser on the FINAL mix too,
  because music under the voice can hide a word that was clear in the dry line.
- Benchmark (pro long-form narrator, measured): 2.7 words/s, 2.6 pauses per 10 words, p90 pause 2.4 s,
  melody range 15.7 st, 3.5 accents/s.

- TESTED: Kokoro phoneme hints with non-ASCII IPA crash on a Windows console (cp1252) unless PYTHONIOENCODING=utf-8.
- TESTED: "moved a moon" was heard as "moved to moon" (the article reduced to a schwa); one more word ("a whole moon")
  fixed it, WER 0. A rare name with an IPA hint ([Didymos](/dˈɪdəmɑs/)) went from "to demos" to "Didamas".
