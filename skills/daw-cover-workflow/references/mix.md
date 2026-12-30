# Level and width

Read this when you add the parts together and compare them with the original, and when you decide which part to correct first. Use it from the end of the chords on. Commands start in the folder of the skill. Exit codes and `@BAR1` are explained in [Use the scripts](../SKILL.md#use-the-scripts). Some steps touch the screen: read [Screen](screen.md) before the first click.

**A right level does not mean a right width.** The width is the level of what differs between left and right (left minus right). If you measure only the level, a backing can be far too narrow without anybody noticing before the last step, and then many parts have to be made again.

## How far to go

**This section is about the level only.** Length, place, pitch, sound, pan and width are settled against the original before the voice is mixed in. Do not apply "roughly is enough" to them: wrong lengths spoil the rhythm.

While you make the backing, set the level roughly. A mix with the voice and a master come later and change it again.

- Correct what is clearly heard. Missing and wrong sounds are no difference of level: correct them.
- The limits of the checks are there to find missing and wrong sounds. When a value is over the limit, find out which sound it is. If only the level differs, write the reason, mark it [`known`](export.md#write-a-check-list) and go on. Do not move levels only to get inside the limit. If something else differs (sound, length, echo, space), it stays open until it is corrected.
- For a level that is heard, move the fader once and let the user listen again. Do not begin to calculate each band, or to build the sound again, because of a level.
- Write the condition like this: "No instrument clearly sticks out or disappears. A small difference of level passes."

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
5. Begin with the part that changes the song most. What the user has named, or has decided to correct, comes before that. Before you touch the DAW, [measure everything about the part](tone.md#match-the-length).
6. **Do not start on the small remaining differences one by one.** Calculate all of them, make one table (difference, place, change of the whole song, time to correct) and ask the user once which to correct. Only the length of notes and what the user has decided already are corrected without asking. **Draw no line below which nothing is corrected**: many corrections together can change the whole by less than a tenth of a dB, while a user may still prefer a new sound that is just as small.

Ask the user two things before you begin: whether this order is right, and after how many parts to hear the whole song. More hearings cost the user time, so do not decide it yourself.

**Whether something is left out is for the user to decide.** That it is small is neither a reason to drop it nor a reason not to mention it.

## Measure

1. Add the exported parts. The number of the pan knob stands behind the comma.

   ```bash
   python3 scripts/mix_parts.py chord.wav=0,-32 r-chord.wav=0,32 bass.wav kick.wav@-16 hat.wav@-16=-5 --out mix.wav --replace
   ```

   `--replace` writes over the `mix.wav` of the last trial. The script calculates a pan knob that makes only the other side softer. When that of your DAW works in another way, [give the dB of both sides](daw.md#set-fader-and-pan) instead.
2. Compare level and width at all places of the song with the original without the voice. The limit is 2 dB for the level and 5 dB for the width. Change it with `--limit`, and write the reason into the check list.

   ```bash
   python3 scripts/band_levels.py no-voice.wav mix.wav --seconds 8 --at 16,24,32,40
   python3 scripts/band_levels.py no-voice.wav mix.wav --seconds 8 --at 16,24,32,40 --side --low
   ```

   `no width`: left and right are equal. Without `--low`, everything below 120 Hz is cut off first and a narrow bass range stays hidden.
3. Put both rows into the check list and measure whenever a part is added.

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

**Averages over seconds can fit while one hit is too strong.** Measure kick and snare before the user hears drums together with other parts for the first time, and before you correct anything when the user says "too strong" or "too weak".

```bash
python3 scripts/hit_balance.py no-voice.wav mix.wav --part kick.wav@-16=-2 --midi drums.mid --track kick --bpm 120
```

`--part` is the drum alone, with the dB of its fader in `mix.wav`. The first 0.08 s after each hit are compared with the original in bands, where the drum makes up more than half of the sound. A middle value above 2.5 dB gives 1. A single place above 9 dB is a missing or another sound, which no fader corrects.

1. On 1, move the fader of this drum once by about the printed number. Do not export again: add with `mix_parts.py`, measure, and let the user listen.
2. `*` marks a band that differs by more than 3 dB. That is the sound, not the level. With `*` alone 0 comes back, which does not mean that the sound fits. Note it for the [sound](tone.md). To leave it, tell the user the band and the dB.
3. Do not go on to bring it close to 0.

A drum that passes alone can be too strong with the other parts: measure again after adding. How long it stays is measured by [`hit_decay.py`](tone.md#does-a-drum-stay-too-long). Sounds that begin softly, and sounds with fewer than eight hits, cannot be decided here.

## Level of the whole

Read the last line of `mix_parts.py` before you export the whole. The number behind `its loudest moment is` is the peak of the sum. What goes over 0 dB is cut off in an export with 16 or 24 bits and distorts.

1. Lower by: the peak + the room that you want to keep (about 6 dB when a voice is added later) + 1 dB for the difference between calculation and DAW. Set it at the output.
2. Export the whole and compare it with the calculated sum. Give the amount to `--louder`. With `--side` use `--limit 2`; when only `--side` gives 1, two-track synths have changed their width, and nothing has to be corrected if the single parts fit.

   ```bash
   python3 scripts/band_levels.py mix.wav bounce.wav --seconds 8 --at 16,24,32,40 --louder 6 --limit 1
   ```

   0 does not prove that no small part is muted. [Read solo and mute](screen.md#read-solo-and-mute-of-all-tracks) of all tracks before you export.
3. Measure the peak of the export as well. Bands do not show that a file was cut at 0 dB.

   ```bash
   python3 scripts/mix_parts.py bounce.wav --out check.wav
   ```

While you decide levels and pan, export the parts once and try the rest by calculation.
