# Level and width

Read this when you add the parts together and compare them with the original, and when you decide which part to correct first. Use it from the end of the chords on. Commands start in the folder of the skill. Exit codes and `@BAR1` are explained in [Use the scripts](../SKILL.md#use-the-scripts). Some steps touch the screen: read [Screen](screen.md) before the first click.

Check level and stereo width separately. Here width means the level of the difference between left and right. Use the width checks for stereo material where width matters. When the intended output is mono, evaluate the mono result directly.

## How far to go

**This section is about the level only.** Length, place, pitch, sound, pan and width are settled against the original before the voice is mixed in. Do not apply "roughly is enough" to them: wrong lengths spoil the rhythm.

While you make the backing, set the level roughly. A mix with the voice and a master come later and change it again.

- Correct what is clearly heard. Missing and wrong sounds are no difference of level: correct them.
- Investigate the sound behind each warning. Do not move levels just to pass. Only use [known](export.md#write-a-check-list) within the limits of that rule. Missing material or an unexplained difference remains open.
- For a level that is heard, move the fader once and let the user listen again. Do not begin to calculate each band, or to build the sound again, because of a level.
- Agree on an audible goal, for example that no part unintentionally sticks out or disappears.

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

   Ignore the exit code. `mix.wav` comes from `mix_parts.py`; a finished backing is lowered as a whole and does not fit here.
2. The column `all` is the level of the part in the song. **Add both tracks of a part that is split into left and right first.** One of them alone looks several dB smaller.
3. Look at the bands too. A hi-hat is small in the whole and large at the top.
4. For an echo or reverb that you would add, add its distance to the level of the source.
5. Begin with the part that changes the song most. What the user has named, or has decided to correct, comes before that. Before you touch the DAW, [check the relevant differences](tone.md#match-the-length).
6. Group small remaining differences for one decision. Include location, effect on the whole and effort where known. Do not reopen agreed work. A small measured difference alone is no reason to omit a sound.

Use the agreed priorities and listening interval. If either is unclear, propose an order and ask how often to review the whole song before beginning.

**Whether something is left out is for the user to decide.** That it is small is neither a reason to drop it nor a reason not to mention it.

## Measure

1. Combine the exports for measurement only if the result can represent the actual mix. Check [how the pan works](daw.md#set-fader-and-pan) before using a knob number like the example below.

   ```bash
   python3 scripts/mix_parts.py chord.wav=0,-32 r-chord.wav=0,32 bass.wav kick.wav@-16 hat.wav@-16=-5 --out mix.wav --replace
   ```

   `--replace` writes over the `mix.wav` of the last trial. The script calculates a pan knob that makes only the other side softer. When that of your DAW works in another way, [give the dB of both sides](daw.md#set-fader-and-pan) instead.
2. Compare representative intervals across the whole song with a suitable reference. The usual starting limits are 2 dB for level and 5 dB for width. Check them against comparable accepted material. Use `--limit` when justified and record why. A vocal or other part present on only one side of the comparison limits what you can conclude.

   ```bash
   python3 scripts/band_levels.py no-voice.wav mix.wav --seconds 8 --at 16,24,32,40
   python3 scripts/band_levels.py no-voice.wav mix.wav --seconds 8 --at 16,24,32,40 --side --low
   ```

   `no width`: left and right are equal. Without `--low`, everything below 120 Hz is cut off first and a narrow bass range stays hidden.
3. Put both rows into the check list and measure whenever a part is added.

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
2. For chords and ornaments of a synth, put the same notes on two tracks and pan them left and right. This sounds wide when the waves of the two begin at different points. **When both begin together, the sound stays in the middle.** Add them, measure with `--side`, and if it is still narrow, tune the instrument of one 5 cents down and that of the other 5 cents up. Find the pan by calculation: add the two exported tracks with other numbers. The width of two such tracks moves by several dB with each export, so do not search for a value that only just passes.
3. When it is still narrow below 500 Hz with full pan, detune one side a little (a few hundredths of a semitone).
4. Do not double drums. Spread only the band that lacks width, with an [effect that widens a band](daw.md#add-an-effect). Afterwards measure hit by hit with `hit_width.py`: an average can be right while each hit is too wide.

Too much width can sound as if only one ear hears it. Let the user listen with headphones too.

**When it is narrow below 120 Hz, find out first which part is meant.** Do not blame kick and bass, which are often in the middle in the original too. Compare each stem (bass, drums, other) with the sum of your parts in it, with `--side --low`. In the stem with the largest difference, compare the pitches that are wide with your notes. Then look at these in turn:

1. **Is your lowest note an octave too high?** Compare the low pitches of the stem with your notes. Look at the low level without `--side` too.
2. **Does the original move single notes to one side?** The average can fit while each note is elsewhere, for example low chords that change sides with every hit. Put notes that lean the same way on a track of their own.

   ```bash
   python3 scripts/note_sides.py song.mid original-other.wav@0.05 mine-other.wav --track chord-low,r-chord-low --with chord,pad,lead --bpm 120 --cycle 8
   ```

   `mine-other.wav` is the sum of your parts that are in this stem. `--cycle` is the number of bars after which the pattern of sides repeats (4 if you leave it out). Too short a cycle mixes left and right and gives `middle` or `not judged`. Double it, and compare `rows judged`, not the number of `not judged`. Reasons for `not judged`: fewer than three notes at that place, sides that change (use `--bars`), low overtones covered by other sounds, or a sound whose low overtones are very weak. The output does not say which. For tracks with pitch bend add `--bend` with the semitones of a full bend.

   A row in which the original is `middle` or within 5 dB, marked `both` or `alone`, has no clear side. Compare other places with the same pitch before you move anything.
3. **Is the quiet side of the original an inverted wave?** The same script prints `turned` (inverted), `alike`, `both` (changes) or `alone` (one side only) for both sounds. `shared with` means that another track plays the same pitch at that time: look at it too. When the original is `turned` and yours is `alike`, invert one side with an [effect](daw.md#add-an-effect), for the right channel only.
4. **In a place with drums alone: is there a low drum on one side?**

What is left after that can come from a treatment of the whole original. Do not fill it by widening one part. Tell the user how much is left.

**Do not assume that a sound on one side always has an inverted wave on the other.** Measure each part and each group of bars; it can change inside one track. Then split the notes over two tracks and invert only one. Before you do it in the DAW, invert the right side of the exported file by calculation, add everything, and see whether the difference shrinks. Measure the low level again afterwards.

## Strength of one drum hit

First [restore missing notes and verify the new output](export.md#check-every-midi-note-against-audio). A note may stand out because the sounds around it are absent. Compare level and tone again in the restored passage before changing either.

For [one note or hit that stands out](../SKILL.md#identify-passages-to-revisit), compare the attack and body separately with similar events. Measure the peak and average power over matching windows in each aligned sound. Keep the level differences relative to neighbouring events. Do not normalize each event or turn down the whole track to fix one note.

For an isolated part in 4/4 at a steady tempo, `note_levels.py` can flag level changes among at least five comparable repetitions with matching pitch, length and velocity. It groups simultaneous notes and skips some overlaps. Locate the actual event within the reported bar before marking it. Check unique or skipped events directly in the audio.

For the overall balance of kick or snare, use the following check.

```bash
python3 scripts/hit_balance.py no-voice.wav mix.wav --part kick.wav@-16=-2 --midi drums.mid --track kick --bpm 120
```

`--part` is the drum alone, with the dB of its fader in `mix.wav`. The script compares the first 0.08 s in bands and reports the median across hits for each band and time window. **A pass can miss one loud hit.** It counts cells where the drum contributes about half the power or more. An absolute difference above 9 dB in a counted cell or above 2.5 dB in the median of counted cells gives 1. Check the instrument and missing hits before adjusting the level.

1. If the level alone is wrong across hits, try the suggested adjustment. Use `mix_parts.py` when simple addition fits, otherwise check the actual mix. Measure now and leave listening for the user's comparison.
2. `*` marks a band that differs by more than 3 dB. That is the sound, not the level. With `*` alone 0 comes back, which does not mean that the sound fits. Note it for the [sound](tone.md). To leave it, tell the user the band and the dB.
3. Do not go on to bring it close to 0.

A drum that passes alone can be too strong with the other parts: measure again after adding. How long it stays is measured by [`hit_decay.py`](tone.md#does-a-drum-stay-too-long). Sounds that begin softly, and sounds with fewer than eight hits, cannot be decided here.

## Level of the whole

Read the last line of `mix_parts.py` before you export the whole. The number behind `its loudest moment is` is the peak of the sum. What goes over 0 dB is cut off in an export with 16 or 24 bits and distorts.

1. Leave room for the planned additions. One estimate for a voice to be added later is the peak plus 6 dB of room and 1 dB for differences between calculation and export. Choose the margin for this use and check the actual output.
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
