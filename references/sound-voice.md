# Sound, music and narration: mixing numbers, the dopamine cycle, dread music, Kokoro TTS

Read when: any sound design, score, mix/loudness, or narration with local TTS.
Moved verbatim from SKILL.md v0.30.0 (2026-12-12); section numbers kept, so old
cross-references like "section 3d" still point here. Sections:
- 3c. Sound and music
- 3c+. The dopamine cycle and dread music for Shorts (2026-12-11)
- 4. Narration with a local TTS (Kokoro-82M)

## 3c. Sound and music
STUDIED (3 leading space videos measured with ebur128 + numpy; published mixing studies):
- Master -14 LUFS integrated, true peak <= -1 dBTP; LRA 5-8 LU narrated (music-only stretches 10-12).
  TESTED (black-hole Short, 12-10): asking loudnorm for TP -1.0 landed at -0.86 dBTP after the AAC encode; ask for
  -1.5 to land under -1 (measured -1.35, still -14.3 LUFS). Always re-measure the encoded file, not the WAV.
  YouTube turns loud uploads down, never quiet ones up.
- Music 12-16 dB under the voice (target 14; both narrated leaders measure ~14); rises to body level in holds.
- Ducking 8-12 dB, attack 80-150 ms, release 0.6-1.0 s, driven by the narration envelope with gaps < 0.6 s merged.
- Under the voice cut the music 4-6 dB at 2-5 kHz, roll off above 8 kHz, keep the bass. Music-only stretches stay
  dark (pads low-passed at 1.5-3 kHz).
- True silence is rare: one 2-3 s drop-out per 6-8 min at the biggest turn; elsewhere 1-1.5 s dips of 10-20 dB.
- Arc: open ~12 dB under body level and reach it in 10-20 s; one long +10 dB crescendo over 2-3 min; drop 8-12 dB
  at ~80% for the loneliest moment; rebuild into the finale.
- Harmony: warm major/sus2 add9 for home; jump up a major third for wonder; relative minor for far, lonely places;
  dread = no third, a 36-41 Hz drone with slow beating, sparse high pings. 40-60 bpm, no drums. One instrument
  palette for the whole video; change mood by harmony and register.
- Transitions: 2-4 s crossfades on the picture dissolves with the chord change there; risers only into the 2-3 biggest
  reveals, with a 0.3-0.6 s cut to silence before the hit.
- Synth recipes: warm pad (5 saws +-8 cents, low-pass 1.8 kHz, 5 s reverb); cold drone (E1 + beating fifth, stretched,
  swept noise band, random pings, 8 s reverb); low riser (noise 200 Hz -> 4 kHz + saw up an octave, -30 -> -6 dB, cut
  before the hit); sub impact (sine 55 -> 32 Hz, 2.5 s decay, peak -6 dBFS).

## 3c+. The dopamine cycle and dread music for Shorts (2026-12-11)
STUDIED: Salimpoor et al. 2011 (Nat Neurosci 14:257). Dopamine is released twice: in the caudate during the
ANTICIPATION of a peak, and in the nucleus accumbens AT the peak (the chills). Blumstein et al. 2010 and 2012:
chaotic noise and abrupt UPWARD pitch jumps raise arousal (p < 0.0001 and 0.029 in 10-s test pieces). The effect
vanished under a calm video, so the picture must agree with the sound. Further study: Vox on Dunkirk's Shepard tone,
two composer lessons, The Conversation and Scientific American on horror scoring.
TESTED on our channel: our most viewed Short had an ordinary swipe-stay rate, but 60 % watched to the last frame and
the average view was 96 %. Its sound was an 18 Hz bed, breathing, a heartbeat and silence before the impact.
- The cycle, 2-4 times per Short, the biggest at the payoff:
  - ANTICIPATION: rotate the device so Shorts do not sound alike. Options: a heartbeat and breathing that speed up;
    a Shepard-Risset rise (octave partials gliding under a bell-shaped loudness curve, 0.12-0.17 oct/s); a distorted
    bass pulse with accelerating tempo (72 -> 150 bpm); a semitone string cluster with tremolo, an upward glissando
    and 40-70 Hz roughness (Psycho's scream quality); a clock that speeds up.
  - SILENCE: 0.3-0.6 s with EVERYTHING cut, ambience too. Put it in a voice gap; the voice must never be cut.
    A variant cuts only the music and lets the voice alone lead into the hit.
  - HIT: for dread, a braam (detuned saws on root, fifth and octave, a filter that snaps open, saturation) plus a
    stinger (a cluster that jumps up 3 semitones in 0.12 s, plus a noise burst). For awe, a soft felt thump plus a
    warm chord a major third up.
- Bed under the whole Short: a metallic drone. Use a sine plus an octave of 3 detuned voices plus a minor second
  that clashes, through a comb at ~85 % feedback cross-faded by a 0.045 Hz LFO, with a 650-1900 Hz band hard-clipped
  for grit. Never static.
- Gentle or sacred topics (a Nativity sky) get eerie wonder, not horror: glass notes, no clash, a major-third bloom.
- TESTED (our mixes, phone band 180-8000 Hz vs full):
  - A braam with a strong sub sat 9 dB lower on a phone, and its sub ate the peak headroom. Sub at 0.22 plus a
    180-1600 Hz tanh band brought the gap to 3.5 dB. The flare hit came out +4.6 dB louder on phones than the old mix.
  - Heartbeats and impacts need a 200-950 Hz 'skin' transient plus the 3rd partial, or a phone plays nothing.
  - A Shepard tone with harmonics from 55 Hz filled 70 Hz-12 kHz and sat on the voice. Start it at 2x the root,
    use 5 octaves, and keep pure sines for awe. While the voice speaks, cut the music by ~5 dB at 2-5 kHz.
- Pipeline: lay the music on the FINISHED mix (voice plus effects). Read the voice files only to find where speech
  is: duck the music 7 dB under it, keep music 8-9 dB under the voice level in the gaps, and check that no silence
  crosses a word before rendering. This retrofits every Short without rewriting its sound script.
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
- TESTED (12-10, 9 variants, same 67-word text, WER 0 for all): taking the prosody half from am_fenrir lifts the
  melody of our 3-voice blend from 13.0 to 15.6 st (pro benchmark 15.7). Prosody gain does not help: x1.4-1.8 on the
  blend kept 12.5-12.8 st, and on fenrir x1.3 -> x1.5 lowered accents 2.68 -> 2.51/s. Pinning a style row changed
  nothing (13.1-13.2 st). Range and accents trade off between voices (lewis 3.58/s at 10.3 st, fenrir 2.8/s at
  14.6 st), so no single style vector reaches both targets. Use fenrir prosody x1.3 and carry accents in the TEXT
  (break before the key word).
- Benchmark (pro long-form narrator, measured): 2.7 words/s, 2.6 pauses per 10 words, p90 pause 2.4 s,
  melody range 15.7 st, 3.5 accents/s.

- TESTED: Kokoro phoneme hints with non-ASCII IPA crash on a Windows console (cp1252) unless PYTHONIOENCODING=utf-8.
- TESTED: "moved a moon" was heard as "moved to moon" (the article reduced to a schwa); one more word ("a whole moon")
  fixed it, WER 0. A rare name with an IPA hint ([Didymos](/dˈɪdəmɑs/)) went from "to demos" to "Didamas".
