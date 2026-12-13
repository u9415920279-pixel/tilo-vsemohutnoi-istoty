# Troubleshooting: symptom -> cause -> fix -> where

Read when: something looks, sounds or behaves wrong and you do not know which rule it breaks. Find the symptom, apply the fix, then open the section named under Where for the whole case.
How it is kept: every row repeats a lesson of a topic file, with numbers copied from it (first built 2026-12-12); if a row and its topic file ever differ, the topic file wins. A new lesson that began as a symptom gets a row here as well as its rule in the topic file.
Sections:
- Story, hook and captions: the viewer leaves, reads instead of watching, or the words and the picture disagree
- Look: light, sky, colour: a frame that looks wrong although the physics was computed
- Build, render and plates: missing files, flat scenes, plates that do not add up
- Motion: stutter, strobing, smear, things that swim
- Finish and encode: what changes between the master and the uploaded file
- Sound and voice: hits that vanish on a phone, silence that is not silent, a voice that slips
- Packaging: thumbnails and what sits under the video

## Story, hook and captions

- **Frame 0 sits still for seconds (first change 4.7 s) although it shows the climax**
  Cause: The climax IS a stop, so its glimpse holds 4.3 s with nothing moving.
  Fix: Glimpse the span that runs INTO the stop; choose keys where the subject moves >= half its own size in the first 2 s; keep a ticking counter. Tool: scripts/trap_check.py on the plan.
  Where: references/shorts.md 1 (Mercury Short)

- **The open of a long video is one slow shot; the promised event arrives after 0:30**
  Cause: A chapter driver stretched a Short's window over a long narration (27 s of one shot, first change 8.4 s, the tear at ~24 s).
  Fix: Check every open with eyes before assembly: first change <= 2 s, no still stretch > 4 s in 0:00-0:30; open = the promise at frame 0 plus one preview shot per chapter, cut from the finished chapters.
  Where: references/long-video.md 3r+

- **The narrator names one thing while the picture shows another ("a hundred and fifty times" over a 10x red giant)**
  Cause: A Short's comp stretched linearly under new narration drifts off its words: measured +14.7 s, +9.7 s, +7.5 s.
  Fix: Anchor every visible event to the word that names it (time_map anchors, PCHIP); picture may lead <= 3 s, never lag > 1 s; then check the meaning too, and add a pointer tag beside the object when the words and the picture differ (the tag fades in on the word that names it). Tool: scripts/saysee.py checks the window from the narration wavs and an event list.
  Where: references/long-video.md 3r++

- **Viewers read instead of watching the hit; captions get re-read or feel rushed**
  Cause: A new caption appears on the event (3 of 3 narrated scripts turned into captions did this), or runs at 15-17 cps, or is held too long.
  Fix: No caption onset from 0.5 s before to 1.0 s after a big event; <= 15 cps, 2 lines, blocks not word-by-word, hold about the 15-cps reading time and at most ~2.6x it. Run scripts/caption_lint.py CAPS.json --beats beats.json.
  Where: references/shorts.md 1c

- **A caption runs into the clock / corner info block at frame 0**
  Cause: The default caption top of 130 px collides with a two-line info block at y 92-165 px (1080 wide); regenerating the cards from the voice silently dropped the hand-set value.
  Fix: Keep the caption top in the caption SPEC: >= 190 px under a clock at 90-140 px, 210 px under a two-line info block.
  Where: references/camera-finish.md 3d and 3l

- **The chapter list in the description does not turn into chapters under the video**
  Cause: One broken rule silently switches the whole list off.
  Fix: STUDIED (YouTube's chapter rules as carried by the yt-chapters skill; our Long #1 list was validated against them on 2026-12-12, the video is not public yet): the first entry is 0:00, there are at least 3 entries and each chapter lasts at least 10 s.
  Where: references/long-video.md 5; companion skill yt-chapters

## Look: light, sky, colour

- **Shadows are pure black on a world with air; the frame looks rendered**
  Cause: Shadows crushed to 0 (p1 = 0 on our Mars shot) although dusty air lifts and tints them.
  Fix: Darkest 1 % at 20-50/255 (lift to 20-40) with the sky's tint on every world with air (Mars shadows ~RGB 60,25,14); vacuum ~8-10; night with air 8-18; only the hottest source clips, the rest under ~200.
  Where: references/camera-finish.md 3a+

- **An airless sky and its shadows turn to grey fog as soon as the Sun is up**
  Cause: The eye-glare picture veil is too strong (0.6-2 % of Stiles-Holladay) or uses the physical theta^-2 falloff, which puts 25 cd/m2 at the frame top.
  Fix: Picture veil <= 0.05 % of Stiles-Holladay; in animation theta^-3 at 0.025 %; weight the veil on the ground to ~10 % for bead frames.
  Where: references/lookdev-airless.md 3i (Mercury comp and Mercury animation)

- **A twilight gradient goes grey, a "muddy mauve", between the orange and the blue**
  Cause: The palette jumps straight from orange to blue.
  Fix: 8-9 stops by altitude with neighbouring hues (gold -> orange -> rose -> lilac -> blue); cooler and darker away from the light, weight exp(-(daz/55 deg)^2).
  Where: references/lookdev-skies.md 3e

- **A red aurora turns salmon or pink, a bright orange Sun disc turns cream or yellow**
  Cause: Saturated lights lose colour above grey under AgX (red holds only to +2 stops; green 79 % sat at 0 stops -> 36 % at +2); the Standard view turns a 3200 K disc yellow; a dark lift also turned a deep red aurora pink.
  Fix: Keep the red aurora peak <= 0.72 linear and the green core at 0..+1 stop; put the Sun's orange in the limb, glow and haze, not the clipped core; no dark lift as a codec fix.
  Where: references/grade.md (saturated lights under AgX); references/lookdev-night.md 3t

- **A night lit by a hot blue source comes out grey, not blue, when the camera looks toward the source**
  Cause: Single scattering gives B/R only 1.1-1.35 within 45 deg of the source; the sky model alone does not carry the source's colour.
  Fix: Colour the LIGHT by the source spectrum: multiply sky, sky-on-ground and direct light by TDE_RGB 0.82/0.95/1.35 (~25,000 K); keep a night exposure expo ~ La^-0.80 so the sky rises to mid slate blue (display ~0.3), not grey day.
  Where: references/lookdev-night.md 3o

- **A warm orange star or sun renders white**
  Cause: A highlight curve applied per channel clips R, G and B to 1.
  Fix: Compress LUMINANCE and keep the hue: out = x/Y * (1 - e^-Y), spill only ~35 % of any clipped channel; draw a resolved sun with its own highlight curve.
  Where: references/long-video.md 3r (Proxima look-dev)

- **A dark ring round the edge of a bright planet or Moon disc**
  Cause: A separate exposure for the disc, or limb-darkening sampled at the rim where brightness is 0.
  Fix: One exposure MAP softened only INWARD and applied to everything in that area; shade anti-aliased edge pixels half a pixel inside the rim; first compute whether the dark sliver is real (phase 8 deg = 2 px on 410 px).
  Where: references/lookdev-skies.md 3g

- **A distant Sun reads as a flat white disc the size of a full Moon instead of a blinding star**
  Cause: An unclamped 1e7 cd/m2 pixel through an 18 px bloom.
  Fix: Whole flux in a ~1 px splat, clamp L x expo <= 40 before the bloom; glare as a veil plus thin ciliary streaks fading by ~7 deg.
  Where: references/lookdev-skies.md 3m

- **A planet or bright star vanishes in a bright twilight sky**
  Cause: Its flux was spread by a 0.7 px Gaussian (Jupiter at -2.6 came out at sky level).
  Fix: Use the eye's point-source contrast: gain ~10 and a faint 3 px glow.
  Where: references/lookdev-skies.md 3q

- **Thin rings or ringlets break into dotted or dashed lines**
  Cause: Sub-pixel ringlets alias; 4 radial sub-samples per pixel only made dashes.
  Fix: Filter the source: a mip chain of the tau profile, Gaussian sigma 0.5 x the pixel's radial footprint.
  Where: references/lookdev-skies.md 3q

- **The night sky looks dead neutral grey**
  Cause: The physical moonless sky (airglow + zodiacal light + stars) tone-maps to ~RGB 36,37,40.
  Fix: Camera white balance ~4000 K at night: multiply by (0.84, 0.97, 1.28), luminance-normalised, blended in as adaptation falls from 0.05 to 0.001 cd/m2, dusk left neutral: navy at the same brightness.
  Where: references/lookdev-night.md 3n

- **Every bright star is the same 2 px dot (Regulus looks like a mag-3 star)**
  Cause: After Y/(1+Y) every star above ~mag 4 clips to the same size.
  Fix: Add a lens halo to the point layer BEFORE the tone map: 0.05 x Gauss 2.5 px + 0.03 x Gauss 8 px at 1920 px height, so size follows magnitude (halo ~4x the sky at mag 1.3, gone by mag 4).
  Where: references/lookdev-night.md 3n

- **Point stars look faint and flat against the sky after the tone curve**
  Cause: The points were added BEFORE the global Reinhard curve: a point 4x brighter than the sky came out 0.89 vs 0.69.
  Fix: Add points AFTER the curve with their own 1 - e^-x curve: a sharp core plus a ~4 px irradiation glow.
  Where: references/long-video.md 3r (Proxima look-dev)

- **A thin crescent Moon shows as a full white disc**
  Cause: Under a global tone map or log curve the earthshine (1/2,000 of the bright limb) still clips.
  Fix: Map the Moon's own range with gamma ~0.48 to a peak ~3.2 (2,000:1 -> ~40:1), then a small glow; crescent and ashen disc both read at 15-30 px.
  Where: references/lookdev-night.md 3p

- **No sun path on the water, or the water looks like a mirror**
  Cause: Principled roughness 0.03 is a mirror (path 0.73 deg wide); or the water does not reach far enough below the horizon, so the reflection lands on the sand (1.55 m camera over water 46 m away covers only 1.9 deg).
  Fix: Roughness 0.40 for a 3 m/s sea (1.5-1.8 deg measured vs 1.72 predicted); keep atan(camera height / distance to near water edge) > source altitude + 1 deg (3 m over 26 m = 6.6 deg); measure with scripts/glitter_measure.py.
  Where: references/camera-finish.md 3d

- **Looking into a low Sun, a cratered plain is almost all black, with straight polygonal walls**
  Cause: Terrain too rough: a saturated crater map (6000 in 400 m) plus metre-scale rolling relief; the first camera spot was inside a crater.
  Fix: An old population blurred ~1 m + a few fresh craters + 0.5 m rolling + 4 cm fine relief; pick the camera spot by search (near horizon < 0.15 deg, far rim 0.3-0.8 deg).
  Where: references/lookdev-airless.md 3h

- **Impact ejecta reads as snow, or as a bright bowl with a dark arc**
  Cause: Uniform per-packet blobs; blur scale chosen per pixel spreads the opaque core over half the frame.
  Fix: One blur scale per PACKET by local packet count (1.6 px, 3x, 8x); fine grain only in dense rays; cap near packets as if >= ~260 m away.
  Where: references/lookdev-airless.md 3s

- **The small human figure cannot be seen in the landscape**
  Cause: Background beats size: a 29 px figure reads only against the brightest haze band; in front of rocks it vanishes even at 58 px.
  Fix: Place it against the bright haze band or sky, >= 2.5 % of frame height (48 px of 1920); limbs >= 1 px; shrink by area averaging from >= 1600 px; far figures slightly lighter; contact shadow 1.05x stance width.
  Where: references/figures.md section 2; references/camera-finish.md 3a+

- **The figure reads as an alien, robot or 'monster'**
  Cause: Ball head on a thin neck, stick limbs, square shoulders, symmetric pose.
  Fix: Head 0.13 of height (1/7.5), neck hidden, shoulders sloping 20-30 deg, tapered limbs with hands and feet, gaps of light (arms 10-15 deg off the body, feet 0.13-0.18 h apart), contrapposto (pelvis 4-8 deg); use scripts/figure2d.py.
  Where: references/figures.md section 2

## Build, render and plates

- **A Blender scene with a Sky Texture looks flat grey and shadowless**
  Cause: Sun lamp strength 1 is invisible against a Sky Texture (multiple scattering) at strength 1, which lights the ground like ~13 W/m2.
  Fix: Sun 100 gave direct:diffuse ~3.5:1 at 27 deg elevation; check by measuring ground pixels in the linear plate (L = albedo x E / pi).
  Where: references/lookdev-airless.md 3x

- **A relit or summed plate does not match a true re-render (highlights and bounce light too dim)**
  Cause: Clamp Indirect left at its default 10 (or set to ~4 against fireflies).
  Fix: Both clamps 0 for every plate that is summed, relit or scaled; every emitter including the world in a light group; nothing moves.
  Where: references/parallax25d.md (light groups bullet); references/blender.md 3

- **Noise pulses or breathes during a cross-fade between plates**
  Cause: Plates rendered with independent noise: the blend lowers the variance mid-fade.
  Fix: ONE fixed seed for all keyframe plates and denoise each; accept only if low-pass flicker <= 1/3 of the animated-seed run.
  Where: references/render-eng.md (sceptic notes, Seed bullet); references/blender.md 3

- **The ground is lit before the Sun shows, or half-Sun light leaks into the first-bead frames**
  Cause: Sun plates too sparse for the cross-fade, or the Sun not hidden behind the body's own horizon.
  Fix: Plates every 0.05 deg near the rim and ~7 % steps in the climb; light x clip((alt + r_sun) / 2 r_sun).
  Where: references/lookdev-airless.md 3i (Mercury animation); references/lookdev-skies.md 3j

- **Banding and clipped steps after dimming a plate for an eclipse or a night**
  Cause: Relight factors down to 0.002 applied after an 8-bit step.
  Fix: Relight in float EXR before any 8-bit step; feed float frames into the finish.
  Where: references/parallax25d.md (Relight in float EXR bullet); SKILL.md Top rules, Look

- **Thin foreground plants get a bright dotted outline and the river is speckled once an effect (flood) turns on**
  Cause: Distance / class-mask plates were resized with Lanczos or bilinear: a 3 m stem's distance blended with the 200 m bar behind it; Lanczos ringing added speckle.
  Fix: Resize data plates (distance, masks, ids) with NEAREST only; filter colour plates only; check a still of the END state at 1080 px zoomed on thin foreground objects before rendering frames.
  Where: references/camera-finish.md 3l

- **Black specks on cloud edges in the JPEG frames**
  Cause: Lanczos-resized masks ring below 0; a distance divided by a near-zero mask sum gives exp(+huge) = inf and NaN pixels (215 px in one view).
  Fix: Clip every resized mask to [0, 1] and distances to >= 0 (data plates: NEAREST, 3l); run np.isfinite on the first HD frame.
  Where: references/lookdev-night.md 3o

- **Frame corners show the plate edge during a pan made from one still**
  Cause: A 2D shift instead of the homography, and no vertical overscan (keystone +15/+41/+93 px at 2/5/10 deg).
  Fix: Warp by H = K R K^-1; overscan +137/+287 px on the leading side AND +41/+93 px top and bottom for 5/10 deg.
  Where: references/parallax25d.md (first bullet and sceptic notes)

- **Thin black needles shoot across the frame from rocks**
  Cause: Bevel on convex-hull rocks without clamp_overlap: short hull edges overshoot.
  Fix: 2 cm bevel WITH clamp_overlap=True on hulls of 20-34 jittered points, flattening >= 0.45.
  Where: references/lookdev-airless.md 3h (Blender block)

- **The compositor's File Output writes nothing in a 5.3 background render**
  Cause: scene.compositor_effects.new() returns an effect with enable_for_render False; the default tree has no Render Layers node.
  Fix: eff.node_group = tree; eff.enable_for_render = True.
  Where: references/volumes.md (compositor bullet and sceptic notes)

- **Rendered files are missing, or stray EXRs appear in new folders at the drive root**
  Cause: blender -b with --factory-startup and a relative or "//" output path resolves against the drive root, not the shell's folder.
  Fix: Always pass an absolute output path (Git Bash: $(pwd -W)/plates/x.png); render.filepath absolute too.
  Where: references/blender.md 3 and 3b (last line)

- **A render queue finishes but several shots rendered nothing; the log says only FAIL**
  Cause: Blender logs went to a relative path inside a subshell that had cd'd into the scene folder, so the redirect failed before Blender started (4 of 7 skies).
  Fix: Absolute paths for every output and log once a script cds; never edit a bash script while it runs: fix a copy and swap it in after the run.
  Where: references/camera-finish.md 3d (2026-12-11)

- **A long render stood still for hours, or one frame 'took' 37,237 s**
  Cause: The laptop idled into Modern Standby (S0): background jobs do not run there. An app-level keep-awake alone lapsed overnight (TESTED three times: 2026-12-04, 12-05, 12-07).
  Fix: Start scripts/hold_awake.ps1 -WaitPid <pid> together with every long job, every time (a per-process SetThreadExecutionState request; no power setting is changed; a closed lid still sleeps). The Windows pid of a Git Bash job is in /proc/<pid>/winpid. When timing looks absurd, look for Kernel-Power events 506 / 507 in the System log.
  Where: references/commands.md (keep the laptop awake)

## Motion

- **Stars or a pan stutter and step on a phone; a zoom into a star field shows jumping dots**
  Cause: 24 fps on a 60 Hz phone plays in an uneven 3:2 cadence (21 % of the error as a 12 Hz stutter); motion above the judder limits (SN 1054 zoom: 15-80 px/frame).
  Fix: Keep sustained motion (>= 0.5 s) under SOFT = width/(7 x fps) = 6.4 px/frame on a 1080-wide Short; above HARD = 2.5 x SOFT (16 px/frame) slow it, streak point sources (0.5 x px/frame), or make that Short at 30 fps. Run scripts/motion_judder.py on every final.
  Where: references/motion.md 3u

- **A fast time-lapse cloud deck smears into an even haze ("nothing moves") or strobes**
  Cause: The texture moves more than its own feature size per frame (7 km a frame against a 4 km cloud system at x30,000); a 180-deg shutter then averages it flat.
  Fix: A texture moves at most ~1/4 of its feature size per frame: give the clouds their own clock capped at ~x500 (tabulated integral of min(rate, cap)); the on-screen counter carries the real x30,000. Measured sky change per frame 2.1 -> 0.24 levels.
  Where: references/long-video.md 3r (CORRECTED block)

- **A time-lapse strobes (17 % brightness jumps per frame) when the Sun passes behind ring edges**
  Cause: Sunlight sampled at the Sun's centre instead of over its disc.
  Fix: Average over the 0.056 deg solar disc (true switch ~65 s) and smooth only the invented sub-150 km noise of the tau model.
  Where: references/lookdev-skies.md 3k

- **Camera shake looks like digital jitter, not a camera**
  Cause: Products of 7-13 Hz sines alias at 24 fps (49 % of the power above 6 Hz, peak 10.7 Hz).
  Fix: Shake as a rotation in degrees from band-limited noise below 3 Hz with measured gyro profiles (impact jolt peak 2.7 Hz, 7 % above 6 Hz; tripod 0.35 deg/s; handheld 88 % below 0.5 Hz); px per degree = focal/36 x long side x pi/180 (46.5 at 50 mm, 1920 px).
  Where: references/camera-finish.md 3d

- **A flow-mapped texture (drifting cloud, haze) goes soft twice per period everywhere at once**
  Cause: A plain two-phase flow blend swings contrast 29-37 %.
  Fix: Variance-preserving blend plus uniformized noise phase offsets (pulse 10-12 % contrast, 6 % motion), in scripts/flowmap.py.
  Where: references/motion.md 3v

- **The burned-in CGI label jumps or slides during a slow push; grain swims; a pointer tag steps instead of sliding**
  Cause: The push is centred elsewhere, grain is added after the push, the tag is drawn at 1x.
  Fix: Anchor the push (z 1.08-1.10, smoothstep) ON the label so it only grows; add held grain BEFORE the push; draw a tracking tag at 4x and reduce.
  Where: references/long-video.md 3r++

## Finish and encode

- **Bands or blocks in a dark night sky after upload, although the master looks clean**
  Cause: 8-bit steps in the darks (AgX gives 2.7-10 codes per stop there); the encoder chases per-frame grain, smooths it and the bands return (per-frame grain: CAMBI 0.07 in the master, 13.3 on VP9).
  Fix: Held grain: rms 2.5 levels, 1.5 px gaussian clumps, weight max(4L(1-L), 0.35), a new pattern every 12 frames, TPDF dither, round not truncate; judge with CAMBI (~5 = visible) after a test encode at H.264 3 Mbit/s and VP9 2 Mbit/s; it cut 5.5 -> 1.4 and kept 83-90 % of the stars. Locked camera only. Tools: scripts/held_grain.py applies the recipe; scripts/av_check.py --cambi measures after a test encode.
  Where: references/lookdev-night.md 3t (background numbers: grade.md, 8-bit AgX darks)

- **Greens and blues shift after the encode while greys stay right**
  Cause: RGB->YUV through PyAV/swscale used the BT.601 matrix and left the stream untagged; players decode untagged HD as BT.709.
  Fix: Convert with dst_colorspace ITU709 and write colorprim/transfer/colormatrix = bt709; old masters: scale=in_color_matrix=bt601:out_color_matrix=bt709 plus the three tags; ffprobe must show bt709 three times (orange 255,140,0: Y/Cb/Cr 152/49/188 before, 149/55/184 after). Tool: scripts/av_check.py reads the tags of the encoded file.
  Where: references/camera-finish.md 3d

- **ffprobe shows bt709,unknown,unknown on chunks although the colour flags were given**
  Cause: After a -vf/-filter_complex chain the CLI -color_primaries/-color_trc are overridden by the frames' unset properties (ffmpeg 9.1). The scale filter (out_color_matrix=bt709) sets only the matrix on the frames, which is why only color_space came out bt709 (yuv420p,tv,bt709,unknown,unknown).
  Fix: Inside the chain: format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv; on an existing file: -c copy -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1; never stream-copy-concat chunks whose tags differ. ffprobe prints the fields in the stream's own order (pix_fmt, color_range, color_space, color_transfer, color_primaries), so the two 'unknown' are transfer and primaries. Tool: scripts/av_check.py.
  Where: references/camera-finish.md 3d (TESTED 2026-12-12)

- **The Sun, white sand and a cloud edge all bloom the same; highlights look flat**
  Cause: PIL opened the 16-bit PNG as 8-bit (241 levels measured), so everything above white is equal.
  Fix: Hand the compositor's float frame (values above 1.0 kept) to the finish in memory, or read with PyAV rgb48le / OpenImageIO; then a 1 / 10 / 100x light blooms 43 / 102 / 134 px.
  Where: references/camera-finish.md 3d; references/grade.md (Pillow line)

- **A visible brightness step in a dark scene where a re-done chunk meets an old one; the picture gets darker after each re-encode**
  Cause: Each yuv->rgb->yuv trip without accurate scaling flags darkens Y by 1.27 levels.
  Fix: Decode AND encode with scale flags=accurate_rnd+full_chroma_int: round trip measured PSNR Y 51.2 dB and a 0.02-level shift.
  Where: references/long-video.md 3r++ (post_long.py bullet)

## Sound and voice

- **A hit, braam, quake or heartbeat feels weak or is simply absent on a phone**
  Cause: Its energy is sub-bass; phones play ~300-4000 Hz (a 25-45 Hz rumble left the phone-band level unchanged at -25.5 dB), or the score sits 6-20 dB above the event sound.
  Fix: Give every visible event its own sound in the phone band: sub at 0.22 plus a 180-1600 Hz tanh band (gap 9 -> 3.5 dB), a 200-950 Hz 'skin' transient plus the 3rd partial, rustle and rattle at 300-3000 Hz; duck the score 6-8 dB above ~250 Hz for 1.5 s on the event. Check with scripts/sound_sync.py.
  Where: references/sound-voice.md 3c+

- **The silence before a hit is not silent; the build runs straight into the hit**
  Cause: Only the dry tone was cut (0.35 s early) and a 2.6 s reverb tail filled the gap.
  Fix: Cut on the REVERBERATED mix, 0.3-0.6 s with everything out, ambience too: measured -27 -> -42 -> -29 dB reads as build -> silence -> hit. Put it in a voice gap; never cut the voice.
  Where: references/sound-voice.md 3c+

- **The reward sound feels late or lands on the wrong picture (a hit on a cut, or on a glow captioned "in total silence")**
  Cause: Music cycles were timed to the narration, not to what the viewer sees; a ping 0.2-0.45 s after the event.
  Fix: Re-time the cycles onto the visible events after the music is laid: the reward within ~36 ms of the event (+14 dB), a ramp gets a sound ramp, a jolt gets a hit, one big hit per Short on the payoff.
  Where: references/sound-voice.md 3c+

- **True peak is over -1 dBTP on the uploaded file although the WAV was fine**
  Cause: The AAC encode raises peaks: asking loudnorm for TP -1.0 landed at -0.86 dBTP.
  Fix: Ask loudnorm for TP -1.5 (measured -1.35 dBTP at -14.3 LUFS) and always re-measure the encoded file, not the WAV. Tools: scripts/loudnorm.py (two passes, TP -1.5 by default); scripts/av_check.py re-measures the encoded file.
  Where: references/sound-voice.md 3c

- **The narrator swallows or changes a word ("moved a moon" heard as "moved to moon"), or mangles a rare name**
  Cause: Kokoro reduces a short article to a schwa; a rare name has no good default phonemes.
  Fix: Add one word ("a whole moon") and re-check with a speech recogniser until WER 0; give a rare name an IPA hint ([Didymos](/.../)); set PYTHONIOENCODING=utf-8 or non-ASCII IPA crashes on a Windows console.
  Where: references/sound-voice.md 4

- **The narration sounds flat and monotone**
  Cause: Blending voices averages the prosody (3-voice blend 13.0 st); a chunk per sentence narrows the melody 13 -> 11 st; telegraphic lines.
  Fix: Take the prosody half from am_fenrir (15.6 st, pro benchmark 15.7), do not split every sentence into its own chunk, write flowing 9-13-word sentences with a short break BEFORE the key word ("!" does nothing).
  Where: references/sound-voice.md 4

- **In a long video the sound of an event lands seconds away from the word that names it**
  Cause: The event sound was placed on the chapter's own clock (a ping at 29.5 s of the chapter) while the say-see anchors had moved the picture to the word (35.2 s).
  Fix: TO TEST (patched 2026-12-12, the mix has not been re-run yet): give every event sound its time on the ANCHORED chapter timeline, the same time the picture event has, and re-check after every re-timing.
  Where: references/long-video.md 3r++ (say-see); references/sound-voice.md 3c+; references/sound-voice.md 3c (order of sound steps)
- **The score is in the mix, but on a phone there is no music, only the hits**
  Cause: The score lived in the bass: ~82 % of its energy below 300 Hz, and in the phone band (300-4000 Hz) it sat 8-12 dB under the sound between the hits.
  Fix: Add a phone layer (a dark music-box ostinato around 290-700 Hz plus a pad, faster through each build, cut in the silences, a bell chord on each hit) and keep the music within about -3..+3 dB of the sound in 300-4000 Hz between the hits (measured after the fix: -1..+3 dB). Listen to a small copy on a phone before re-uploading many videos.
  Where: references/sound-voice.md 3c+

## Packaging

- **Thumbnail words are unreadable in the sidebar, or the still shows boxes and a too-bright label next to the Sun**
  Cause: Words under ~13 % of the height at 168x94; the still was taken with the burned-in label/clock and painted out.
  Fix: Render the still from the comp WITHOUT the overlay; two lines in the left third beside (never on) the sky object, lower-right corner free; check at 246x138 and 168x94: words >= ~20 % of the height.
  Where: references/long-video.md 5
