# Level and width

Read this when you add the parts together and compare them with the original, and when you decide which part to correct first. Use it from the end of the chords on. Commands start in the folder of the skill. Exit codes and `@BAR1` are explained in [Use the scripts](../SKILL.md#use-the-scripts). Some steps touch the screen: read [Screen](screen.md) before the first click.

Check level and stereo width separately. Here width means the level of the difference between left and right. Use the width checks for stereo material where width matters. When the intended output is mono, evaluate the mono result directly.

## How far to go

**This section is about the level only.** Length, place, pitch, sound, pan and width are settled against the original before the voice is mixed in. Do not apply "roughly is enough" to them: wrong lengths spoil the rhythm.

While you make the backing, set the level roughly. A mix with the voice and a master come later and change it again.

- Correct what is clearly heard. Missing and wrong sounds are no difference of level: correct them.
- Investigate the sound behind each warning. Do not move levels just to pass. Only use [known](export.md#write-a-check-list) within the limits of that rule. Missing material or an unexplained difference remains open.
- For a level that is heard, move the fader once and let the user listen again. Do not begin to calculate each band, or to build the sound again, because of a level.
- **Fine work begins only after the user has said that a known difference is to be corrected.** Then follow [Correct known differences](tune.md).
- Agree on an audible goal, for example that no part unintentionally sticks out or disappears.
- One correction by pitch is an exception: a part that [hides the voice more than in the original](#check-that-no-part-hides-the-voice).

## Match playback loudness

Before comparing the original full mix with the performance, use the [draft switch](daw.md#switch-between-rows). Keep monitoring silent throughout setup. This check is for playback only.

1. **Measure each side alone.** Pick a representative passage with sound on both sides. Use the same start and end, lead-in, channels and output path. Keep the guide as it will play in the saved draft. Measure the final signal after processing and output gain, before silencing the monitors. Reset the meter for each pass. Record integrated loudness (LUFS over the passage) and true peak (dBTP, including peaks between samples). Check for clipping throughout the range the user can play.
2. **Match the two readings.** For the original track, the gain change in dB is `performance LUFS − original LUFS`. Record the current gain and adjust it once for comparison only. Preserve any existing automation. Keep the source file, performance balance, guide level and master settings intact. Check peak headroom before raising anything. If a boost is unsafe or the track gain changes the processing, lower the louder side with an independent comparison gain after processing. If neither is safe, leave levels intact and report the match as incomplete. Keep comparison gains out of production exports.
3. **Verify after switching.** Measure the same passage again on the adjusted side and on return. Reuse unchanged readings from the switch test. Record the residual difference in LU and both true peaks. Recheck peak headroom over the full playback range after a gain change. Check the transitions for jumps, clipping and leakage. Aim for equal readings within the meter's resolution or the user's tolerance. Investigate a remaining gap or overload before listening. Check the switch with the guide muted too. If comparing in that state, match it separately, then restore the saved guide state and its match.
4. **Restore and report.** Stop and check solos, track mutes, the guide and the output level. Leave the original track muted with its verified comparison setting. Keep the range, readings and settings with the draft. Silence, an unreliable measurement, an unresolved mismatch or clipping leaves the check incomplete. Do not use peaks or band averages as a loudness match. For a revised mixed stem, [recheck both versions at the saved level](chords.md#compare-revisions-at-the-same-positions).

If direct metering is unavailable, use separate local [output renders](daw.md#export-the-whole-song) that reproduce those playback states. Verify the range, frame counts and processing. Disable normalization. Run this once per file, replacing `comparison.wav` with its path.

```bash
ffmpeg -hide_banner -nostats -i comparison.wav -af ebur128=peak=true:framelog=verbose -f null -
```

Read `I` and `True peak` in the final summary. A silent file can produce a finite loudness reading and a peak of `-inf`. Reject it even if the command succeeds. Separate renders cannot verify the live transition.

## How much does it change the song?

Do this before you begin to correct parts, and before you add an echo or reverb. A part that is small in the whole changes little when you hear the song (an expectation; not verified by ear). It takes seconds and gives an order before you build trials.

1. Compare the part alone with all parts together, at the places where it plays. **Send a part that was exported without fader and pan through `mix_parts.py` first**, with the same `@`, fader and pan as in `mix.wav`; otherwise level and place are wrong.

   ```bash
   python3 scripts/band_levels.py mix.wav part.wav --seconds 8 --at 48,80,112
   ```

   For this comparison a difference is expected. Use measured levels on exit 0 or 1 for ranking, retaining the finding on 1. On exit 2 do not rank the incomplete set. Fix the input or interval and remeasure the affected rows on matching windows. Use `mix.wav` from `mix_parts.py` before any final gain change.
2. The column `all` is the level of the part in the song. **Add both tracks of a part that is split into left and right first.** One of them alone looks several dB smaller.
3. Look at the bands too. A hi-hat is small in the whole and large at the top.
4. For an echo or reverb that you would add, add its distance to the level of the source.
5. Begin with the part that changes the song most. What the user has named, or has decided to correct, comes before that. Before you touch the DAW, [check the relevant differences](tone.md#match-the-length).
6. Group small remaining differences for [one decision of the user](../SKILL.md#ask-whether-to-correct-known-differences). Include location, effect on the whole and effort where known. Do not reopen agreed work. A small measured difference alone is no reason to omit a sound.

Use the agreed priorities and listening interval. If either is unclear, propose an order and ask how often to review the whole song before beginning.

**Whether something is left out is for the user to decide.** That it is small is neither a reason to drop it nor a reason not to mention it.

## Make the original without its voice

An original with a voice and a backing without one cannot be compared as they are. Take the separated voice away from the original. Do not use the sum of the separated instruments for measuring: what the separation lost is missing in it, so parts that fit look wrong. Use the result only to measure and to compare on this computer. It never goes into a finished file.

```bash
python3 scripts/find_bar1.py song.wav@0.05 voice-a.wav voice-b.wav
ffmpeg -i song.wav -i voice-a.wav -filter_complex "[1:a]volume=-1:precision=double[v];[0:a][v]amix=inputs=2:normalize=0:duration=shortest" -c:a pcm_f32le no-voice-a.wav
ffmpeg -i song.wav -i voice-b.wav -filter_complex "[1:a]volume=-1:precision=double[v];[0:a][v]amix=inputs=2:normalize=0:duration=shortest" -c:a pcm_f32le no-voice-b.wav
ffmpeg -i no-voice-a.wav -af volume=-8dB -c:a pcm_s24le no-voice.wav
```

- `song.wav` is the original before any split. `voice-a.wav` and `voice-b.wav` are its voice from two different [local separations](start.md#split-a-song). With one only, leave out the lines with `-b`.
- **Look at the first line before you subtract.** Both voices have to begin at the same second as `song.wav`. If one does not, align it first. Do not change its level. A shift of 0.001 s already leaves the voice in, and no error appears.
- **Give every file made from the original the same `@` seconds as `song.wav`,** in every command. Only a file that was cut at bar 1 gets none. A forgotten value hardly changes `band_levels.py` and makes `hit_balance.py` report differences that are not there.
- `no-voice-a.wav` and `no-voice-b.wav` are for the [voice check](#check-that-no-part-hides-the-voice). Everything else uses `no-voice.wav`, which is 8 dB softer: the difference can rise above 0 dB, and `band_levels.py` measures after cutting that off. Give the constant difference to your own sound to `--louder`.
- For a song that nobody sings, make none of them. Write `song.wav` wherever a page says `no-voice.wav`.

## Measure

1. Combine the exports for measurement only if the result can represent the actual mix. Check [how the pan works](daw.md#set-fader-and-pan) before using a knob number like the example below.

   ```bash
   python3 scripts/mix_parts.py chord.wav=0,-32 r-chord.wav=0,32 bass.wav kick.wav@-16 hat.wav@-16=-5 --out mix.wav --replace
   ```

   `--replace` writes over the `mix.wav` of the last trial. The script calculates a pan knob that makes only the other side softer. When that of your DAW works in another way, [give the dB of both sides](daw.md#set-fader-and-pan) instead.
2. Compare representative intervals across the whole song with a suitable reference. The usual starting limits are 2 dB for level and 5 dB for width. Check them against comparable accepted material. Use `--limit` when justified and record why. A vocal or other part present on only one side of the comparison limits what you can conclude.

   ```bash
   python3 scripts/band_levels.py no-voice.wav@0.05 mix.wav --seconds 8 --at 16,24,32,40
   python3 scripts/band_levels.py no-voice.wav@0.05 mix.wav --seconds 8 --at 16,24,32,40 --side --low
   ```

   `no width`: left and right are equal. Without `--low`, everything below 120 Hz is cut off first and a narrow bass range stays hidden.
3. Group applicable rows in the check list. After a batch of edits, reuse current renders and rerun only affected level or width checks, including changed sums and the mix.

## Check left-right movement

1. **Align the evidence.** Compare the full original, separated stem, isolated instrument and main output at the same positions. Reuse aligned stereo renders with the current processing. Select short windows where the part is audible in the first isolated render, from the start through the final tail. Keep the same windows for every version, even if a note disappears. Report dropouts, masking, bleed and unmeasurable windows separately. For numerical comparisons use the common measurable windows and give their count against the original selection. Check for new sounds outside the selection too.
2. **Measure movement.** In short windows measure the root mean square level on each side in dB. Calculate **right minus left**. Positive means louder on the right. Flag a silent side instead of taking the logarithm of zero. Keep the signed values and summarize the absolute differences. At clear reversals record the time, direction and levels in all four sources. Measure a full cycle between crossings in the same direction, in seconds and beats. Check several cycles, a second window length and another passage where available before calling it periodic.
3. **Check a suspected beat cycle.** Use the actual beat positions of the windows, including gaps and tempo changes. Fit a sine and cosine at that period plus a constant offset to the signed differences. Square the sine and cosine coefficients, add them and take the square root to get the swing in dB. Require enough distinct phases to fit all three terms. Compare the swing and the median absolute error of the signed differences against the reference at matching times. Check reversals in early and late passages. A similar swing can run in the opposite direction.
4. **Measure width separately.** Compare the [side level](#measure) and, where the sum is measurable, the ratio of the energies of the difference and sum of the two channels. A similar average width or a centered [pan control](daw.md#set-fader-and-pan) can hide strong movement. Check the sound itself for modulation.
5. **Test the cause.** On a copy, change one control at a time, render the same passage, restore the setting and render again. Confirm a cause only if the movement follows that control beyond normal variation between renders. Otherwise report a candidate.
6. **If auto-pan is responsible,** reduce the depth alone first. Leave the cycle unchanged. Reuse the depth trial from the cause check if it covers the same range. If the sound becomes too narrow, test width only on that channel with the center fixed. Compare each change separately with the baseline and reference, then retune the depth if widening also increased movement. Keep settings specific to the project.
7. **Repeat the comparison after saving.** Check the isolated instrument and main output against the stem and full original respectively, both before and after saving. Reuse the last render of the chosen settings for the first check. Render both again after saving over the same range. Repeat the movement and width measurements, check mono playback and mono level, [verify every note](export.md#check-every-midi-note-against-audio) and measure [loudness and true peak](#match-playback-loudness) over the whole range. Record variation between passes. Restore the previous settings if the improvement does not hold.

## Add missing width

1. Decide which part to widen: compare stem and part, once without and once with `--side`. Widen a part whose level fits and whose width is missing.
2. Compare width, time-varying balance and relative phase with the original and stems. Check the existing routing, effects and sound first. When a wider layer is justified, test a reversible copy with one change at a time. A second layer does not imply a separate performer.
3. Compare the level-matched sum with the reference in stereo and mono, including tuning, bass and cancellation. Reject a wider trial that damages the part. Verify unstable results across renders.
4. For drums, try an [effect on the affected band](daw.md#add-an-effect) only when supported by the reference. Use `hit_width.py` to check individual hits as well as the average.

Too much width can sound as if only one ear hears it. Let the user listen with headphones too.

**When it is narrow below 120 Hz, find out first which part is meant.** Do not blame kick and bass, which are often in the middle in the original too. Compare each stem (bass, drums, other) with the sum of your parts in it, with `--side --low`. In the stem with the largest difference, compare the pitches that are wide with your notes. Then look at these in turn:

1. **Is your lowest note an octave too high?** Compare the low pitches of the stem with your notes. Look at the low level without `--side` too.
2. **Does the original move single notes to one side?** The average can fit while each note is elsewhere, for example low chords that change sides with every hit. Check whether movement belongs to the source before testing automation or a separate layer on a copy.

   ```bash
   python3 scripts/note_sides.py song.mid original-other.wav@0.05 mine-other.wav --track chord-low,r-chord-low --with chord,pad,lead --bpm 120 --cycle 8
   ```

   `mine-other.wav` is the sum of your parts that are in this stem. `--cycle` is the number of bars after which the pattern of sides repeats (4 if you leave it out). Too short a cycle mixes left and right and gives `middle` or `not judged`. Double it, and compare `rows judged`, not the number of `not judged`. Reasons for `not judged`: fewer than three notes at that place, sides that change (use `--bars`), low overtones covered by other sounds, or a sound whose low overtones are very weak. The output does not say which. For tracks with pitch bend add `--bend` with the semitones of a full bend.

   A row in which the original is `middle` or within 5 dB, marked `both` or `alone`, has no clear side. Compare other places with the same pitch before you move anything.

   When you calculate the width of a note with vibrato yourself, take in the whole range of its pitch, or a part of the note counts as noise. Before you trust the result, add a sound of known width to the original and see that it comes out.
3. **Is the quiet side of the original an inverted wave?** The same script prints `turned` (inverted), `alike`, `both` (changes) or `alone` (one side only) for both sounds. `shared with` means that another track plays the same pitch at that time: look at it too. Confirm inversion in the isolated waveforms as well as the mix before trying a change on a copy.
4. **In a place with drums alone: is there a low drum on one side?**

What is left after that can come from a treatment of the whole original. Do not fill it by widening one part. Tell the user how much is left.

**Check each part and passage before changing polarity.** Test only the affected side and range on a copy. Check the sum, mono playback, low end and neighboring notes. Keep the existing track structure unless there is evidence for a split.

## Strength of one drum hit

First [restore missing notes and verify the new output](export.md#check-every-midi-note-against-audio). A note may stand out because the sounds around it are absent. Compare level and tone again in the restored passage before changing either.

For [one note or hit that stands out](../SKILL.md#identify-passages-to-revisit), compare the attack and body separately with similar events. Measure the peak and average power over matching windows in each aligned sound. Keep the level differences relative to neighbouring events. Do not normalize each event or turn down the whole track to fix one note.

For an isolated part in 4/4 at a steady tempo, `note_levels.py` can flag level changes among at least five comparable repetitions with matching pitch, length and velocity. It groups simultaneous notes and skips some overlaps. Locate the actual event within the reported bar before marking it. Check unique or skipped events directly in the audio.

For the overall balance of kick or snare, use the following check.

```bash
python3 scripts/hit_balance.py no-voice.wav@0.05 mix.wav --part kick.wav@-16=-2 --midi drums.mid --track kick --bpm 120
```

`--part` is the drum alone, with the dB of its fader in `mix.wav`. The script compares the first 0.08 s in bands and reports the median across hits for each band and time window. **A pass can miss one loud hit.** It counts cells where the drum contributes about half the power or more. An absolute difference above 9 dB in a counted cell or above 2.5 dB in the median of counted cells gives 1. Check the instrument and missing hits before adjusting the level.

1. If the level alone is wrong across hits, try the suggested adjustment. Use `mix_parts.py` when simple addition fits, otherwise check the actual mix. Measure now and leave listening for the user's comparison.
2. `*` marks a band that differs by more than 3 dB. That is the sound, not the level. With `*` alone 0 comes back, which does not mean that the sound fits. Note it for the [sound](tone.md). To leave it, tell the user the band and the dB.
3. Do not go on to bring it close to 0.

A drum that passes alone can be too strong with the other parts: measure again after adding. How long it stays is measured by [`hit_decay.py`](tone.md#does-a-drum-stay-too-long). Sounds that begin softly, and sounds with fewer than eight hits, cannot be decided here.

### Compare the very start of a hit

`hit_balance.py` takes the first moment of a hit as one value, and a peak of one or two milliseconds is lost in it. Measure that moment alone before the whole song is heard, even if `hit_balance.py` passes.

```bash
python3 scripts/hit_start.py no-voice.wav@0.05 mix.wav --midi song.mid --track kick --bpm 120 --others 'snare,hat' --bars 9-40 --bars 41-72
```

1. Give one `--bars` for each section whose drum may sound different, and the other drums to `--others`.
2. Exit code 1 means that the drum begins sharper than in the original. Find the band that stands out in the table and lower only that band, narrowly, with an [equalizer](daw.md#add-an-effect) on that track. Leave the fader: the level of the whole hit fits.
3. Export and measure again. Look at `all` besides `highest`. A wide cut can bring the highest point to the original and take away upper bands that already fitted. When the two disagree, let the user compare.
4. Stop when it passes. Do not tune toward 0. Less than in the original is no finding here, so [listen](../SKILL.md#prepare-a-listening-comparison) in the song for a hit that became too weak.

It cannot judge a snare made of new noise at every hit, a hi-hat or a track with several pitches. With fewer than 12 hits, a value near the limit tells nothing.

## Check that no part hides the voice

Do this at the end of stage 4, before the user hears the whole song, and again after sounds were replaced. Do it for a backing that nobody here will sing to as well, because others may. **Correct only what differs from the original.** An equalizer that makes room for a voice waits until [a real voice was recorded](master.md#make-room-for-a-recorded-voice): its pitch and tone are not known before.

First [make the original without its voice](#make-the-original-without-its-voice). For a song that nobody sings, give `song.wav` twice in step 1, leave out `--voice`, and skip step 2.

1. **Measure every part by itself,** at the pitches of its own notes. `band_levels.py` adds up all that sounds in a wide band, so one thin, high part that is far too loud does not have to show there.

   ```bash
   python3 scripts/part_levels.py song.wav@0.05 no-voice-a.wav@0.05 mix.wav --midi song.mid --parts stems --bpm 120 --voice guide,harmony
   ```

   `stems` holds the parts that `mix.wav` was made of, named like the tracks in the MIDI file and all beginning at bar 1. `--voice` names the tracks of the sung melody and its harmony. `LOUDER` is above the limit against the original with its voice and without it. Parts marked `no voice only`, `few` or `no pitch` are not decided here. Compare drums and noise with `hit_balance.py` and `short_sounds.py`.
2. **Measure how much the whole hides the voice,** bar by bar, with the voice of the original over its own backing and over yours.

   ```bash
   python3 scripts/voice_overlap.py mix.wav --pair voice-a.wav@0.05,no-voice-a.wav@0.05 --pair voice-b.wav@0.05,no-voice-b.wav@0.05 --bpm 120 --bars 9-24 --bars 25-40
   ```

   Give one `--bars` for each section with a voice, all in one run ([why](start.md#measure-what-hides-the-voice-in-another-metre)). Only bars that both pairs show are listed. With one pair, take a listed bar as a place to listen to, not as a fault. This script does not notice a wrong `--bpm`. Step 1 does, so run it first. A pass here does not replace step 1. Exit code 2 with `not judged` names a section in which the voice sounds too briefly to measure: listen to it.
   **A song without drums can be measured too.** Before they measure, steps 1 and 2 see from where sounds begin whether your mix and the original run together. Without drums the two are alike by little, but at the right place by far more than at any other.

   - When it ends with `have no rhythm in common`, look whether the mix holds sounds with a clear beginning, such as a piano. In one song a mix of held sounds alone stopped here, and could not be measured.
   - **Do not lower the numbers in `equal_loud.py` to get past it.** In one trial a copy with a lower limit and a shorter search took a mix that was one bar late for right.
   - Outside 4/4 or with a changing tempo, [give the bars in another way](start.md#measure-what-hides-the-voice-in-another-metre).
3. **Decide which part gives way:** the one marked `LOUDER`. When two parts cover each other, it is the one that differs from the original. A bar that only step 2 lists is not corrected now. Write its number and what covers the voice there into the project notes, and after the whole song was heard tell the user and [ask whether to correct it](../SKILL.md#ask-whether-to-correct-known-differences).
4. **Correct a `LOUDER` part once.** See where it is loud, compared with the original with its voice. Give `--louder` the dB that step 1 prints after `our mix by` in its first line. Without it the answer can be the opposite.

   ```bash
   python3 scripts/tone_compare.py song.wav@0.05 mix.wav --midi song.mid --track bell --bpm 120 --louder 7
   ```

   Read the rows, not the exit code. `h1` is the level at the written pitch, `h2` and `h3` are the overtones relative to it.
   - `h2` and `h3` near 0: the whole part is loud. Lower its fader. Do the same when you cannot tell.
   - `h1` high and `h3` low by about the same: only the written pitch is loud. Lower that range in the sound or with a narrow equalizer on the track.
   - The amount lies between the two numbers that step 1 prints for the part. Leave the notes alone. Parts listed together as `A + B` get the same change.
5. Export, and repeat steps 1 and 2. Then stop, even if something is still listed: add it to the list for the user.

**The user decides by ear whether the corrected form is used.** Keep the form from before. The limits come from one song, and the mix of it that was accepted by ear still had listed places. For a part that already passed, ask before you change it. Measure in the key of the original: in another key the pitches do not match.

## Level of the whole

Read the last line of `mix_parts.py` before you export the whole. The number behind `its loudest moment is` is the peak of the sum. What goes over 0 dB is cut off in an export with 16 or 24 bits and distorts.

1. Leave room for the planned additions. For a finished backing that others sing to, [measure that room](master.md#leave-room-in-a-backing-that-others-sing-to). One estimate for a voice to be added later is the peak plus 6 dB of room and 1 dB for differences between calculation and export. Choose the margin for this use and check the actual output.
2. Where the summed parts represent the backing, compare the whole export with the calculated sum. Give the reduction to `--louder`. A width difference alone can come from changing synth waveforms. Verify the cause before accepting it.

   ```bash
   python3 scripts/band_levels.py mix.wav bounce.wav --seconds 8 --at 16,24,32,40 --louder 6 --limit 1
   ```

   0 does not prove that no small part is muted. [Read solo and mute](screen.md#read-solo-and-mute-of-all-tracks) of all tracks before you export.
3. Measure the peak of the export as well. Bands do not show that a file was cut at 0 dB.

   ```bash
   python3 scripts/mix_parts.py bounce.wav --out check.wav
   ```

Try levels and pan by calculation when the [export and output conditions](finish.md#use-the-accepted-sound-itself) allow. Otherwise measure a test render through the actual processing.
