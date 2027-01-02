# Effects and guitar

Read this before you make the effects at the beginning of a song, short beeps, guitar or echoes. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts). Some steps touch the screen: read [Screen](screen.md) before the first click.

Use only the sections for sounds present. A recurring pitched pattern can use [chord checks](chords.md). Check isolated events in context. An echo measurement needs a distinguishable source and repeat.

**The user decides which sounds are left out.** Show a list of what you will make and of the small sounds that you would drop, each with a reason, before you begin.

## Match the level of short sounds

At its loudest moment a short sound can seem right and still be too loud over its whole length.

1. Compare **the song before the split** with your whole mix, in the same band and over the same length. `--louder` takes what was made softer on purpose.

   ```bash
   python3 scripts/short_sounds.py original.wav@0.05 mix.wav --midi effects.mid --track fx-beep --bpm 120 --louder 8
   ```

2. Do not take a stem as the model: short sounds lose a lot of level in a separation.
3. Give the whole mix, not the part alone. The song holds other instruments in the same band too.
4. Correct with velocity what is clearly heard. For what is just over the limit see [how far to go](mix.md#how-far-to-go). [Try the amount by calculation](../SKILL.md#try-a-correction-before-you-export) first. The single grains of a fast sound are treated the same way.
5. Where a voice sings at the same time, this difference is not reliable. Compare noise without a pitch with `band_levels.py`.

## Measure echoes left and right

An echo can answer on the left at one time and on the right at the next. Measured together, four answers in turns look like two in the middle. [Compare a fresh strike and a delayed copy](chords.md#trace-a-chord-across-stems) before assigning a separate part.

1. Write only the notes of the source first, and give that track. The script measures left and right at every sixteenth, at pitches where nothing else plays.

   ```bash
   python3 scripts/echo_sides.py song.mid stem.wav@0.05 --track chord --with chord-low,seq,pad --bpm 120
   ```

   `--with` names every part that sounds in `stem.wav` (`none` if there is no other). A part that is not in the file takes away places to measure. A part that you forget can look like an echo. `*` marks an echo candidate. After the source repeats nothing can be measured, and answers more than 26 dB below the source do not appear. One of two separations can lack the echo: measure both.

   **Overlapping chords cannot always be measured.** 2 means that no distance could be, `not measured` lists single ones. Neither says that there is no echo. Then compare the level at each sixteenth with your own sound, left and right apart, without using notes:

   ```bash
   python3 scripts/step_levels.py stem.wav@0.05 chord.wav chord-low.wav seq.wav --bpm 120 --bars 9-16 --louder 8
   ```

   A `weaker` result can reflect a missing echo, a different release or another player. Check both channels against the original. Matching pitches alone cannot distinguish an echo from a new strike.

   **Do not carry the shape of one echo to another part, or to another section of the same part.** Measure each.
2. Before you make it, [calculate how loud it is in the whole song](mix.md#how-much-does-it-change-the-song): level of the source plus the distance of the echo. When it is very small and other things are open, do those first. Leaving it out is for the user to decide.
3. For a confirmed echo, match the measured delays and levels. Use a delay effect for regular repeats, including [one that crosses the sides](daw.md#delay-left-and-right) for alternating replies. For irregular replies, try separate taps or automate a return fed by the source. Keep the original attack audible exactly once. Check the final tail and the gap before the next attack.
4. After export, give the same parts of your trial too. A result of 0 means the reference candidates match on the same sides and levels agree within the limit (default 4 dB). A sound can fall outside the search range or be too loud to qualify. Check the actual attack before interpreting a missing candidate.

   ```bash
   python3 scripts/echo_sides.py song.mid stem.wav@0.05 mix.wav --track chord --with chord-low,seq,pad --bpm 120
   ```

5. Let the user compare with and without ([what to say](../SKILL.md#the-request-and-the-answer)). Plan the [capture](finish.md#use-the-accepted-sound-itself) before the trial and keep the accepted file. Capture once if only live playback exists. An echo that you calculated outside the DAW is kept alone as a trial, and compared with `same_as_trial.py` after you rebuilt it ([how](../SKILL.md#the-request-and-the-answer)).

- A knob that mixes source and echo makes the source softer: at m percent by `20 × log10(1 − m ÷ 100)` dB (−3.7 dB at 35), if it lowers the one as it raises the other. Calculate it beforehand and give it back behind the delay, which saves one bounce.
- If the sound already spans two tracks, check their combined return against the original. Avoid doubling a shared delay.
- `check_notes.py` reports notes covered by an echo as having no start. Run it on the sound without the echo, or see that the accepted trial gives the same rows.

## Make a guitar

For guitar, check whether it will be played or made with software. For software use the [same instrument choices](tone.md#choose-another-instrument) as for other parts in stages 4 and 5.

After you wrote the notes, compare them with the guitar stem in both directions, as in [Chords](chords.md), item 5. A guitar that skips this keeps its gaps up to the finished backing.

1. Separate playing styles or stereo positions when they need independent control. Check the result before adding more tracks.
2. Do not take the pitches on the way up of a slide for notes ([quiet places](melody.md#decide-quiet-places-by-chord-and-repeat)).
3. Measure overtones and bands from the first export on. When only the low overtones fit, the sound is too dull ([sound](tone.md)).
