# Correct known differences

Read this only after the user has said that [known differences are to be corrected](../SKILL.md#ask-whether-to-correct-known-differences). **It is no reason to begin with fine work on your own:** until then the level is set [roughly](mix.md#how-far-to-go). Correct what the user chose, and nothing else. Commands start in the folder of the skill. Exit codes and `@BAR1` are explained in [Use the scripts](../SKILL.md#use-the-scripts). Some steps touch the screen: read [Screen](screen.md) before the first click.

The order and the limits come from one song without drums. They were chosen by an assistant. The user accepted the first corrected version in one listening from beginning to end, but had accepted the version before it in the same way. Later six more differences were corrected. The user compared the whole song before and after them and chose the corrected one. Treat the numbers as a start.

Contents: [Before the first change](#before-the-first-change) · [Order](#order) · [Strength note by note](#strength-note-by-note) · [Equalizer](#equalizer) · [Calculate before you give up](#calculate-before-you-give-up) · [A tone that differs by passage](#a-tone-that-differs-by-passage) · [Plucked notes](#plucked-notes-that-fade) · [Few struck sounds](#few-struck-sounds) · [Fading at the end](#notes-that-fade-at-the-end) · [One round](#one-round) · [Places that got worse](#places-that-got-worse) · [When to stop](#when-to-stop)

## Before the first change

1. **Check the level of the file to compare with.** In bars without a voice, the [original without its voice](mix.md#make-the-original-without-its-voice) and the original itself differ by 0.0 dB, or by the amount that you lowered it on purpose. Give the seconds of bars without a voice to `--at`, and that amount to `--louder`:

   ```bash
   python3 scripts/band_levels.py song.wav@0.05 no-voice.wav@0.05 --seconds 8 --at 0,120 --louder 8
   ```

   A forgotten amount gives no error. In one song two parts were lowered by 3 dB for this reason and had to be raised again. Give each purpose its own file name.
2. Save the project, and keep the exports, the mix and the MIDI of the accepted version. Programs that write the MIDI change, so the notes of that version cannot be made again later.
3. Measure everything in [When to stop](#when-to-stop) once and write it down. Without these numbers nobody can tell afterwards whether it became better.
4. If the sound after the last bar is compared too, continue your table of beats and seconds beyond that bar.

## Order

An earlier step changes the values of a later one. In another order you do the work twice.

1. Notes: missing, too many, wrong octave, start ([check](export.md#check-every-midi-note-against-audio)).
2. [Length and decay](tone.md#match-the-length).
3. [Equalizer](#equalizer) of the track.
4. Fader and pan ([measure](mix.md#measure)).
5. [Strength note by note](#strength-note-by-note).
6. Add up all tracks and measure again. After a change of an equalizer repeat step 5.

## Strength note by note

**Compare the whole mix with the original, not the track alone.** Where two instruments play the same pitch, the original holds the sum of both too.

```bash
python3 scripts/mix_parts.py piano.wav=-3 strings.wav=0,-20 bass.wav --out mix.wav --replace
python3 scripts/note_balance.py no-voice.wav@0.05 mix.wav --part strings.wav --midi song.mid --track strings --voice guide --bpm 120
```

The script prints the difference for every pitch, then the notes to change and by how much. Its `--help` explains each column. It stops with 2 when the notes are not where the track plays them, for example with a wrong `--bpm`. For another metre or a changing tempo give it the [second MIDI file](start.md#measure-what-hides-the-voice-in-another-metre) and that `--bpm`. Its bars and beats are then those of that file: find the note by the column `second`.

1. Read the table of pitches first.

   | What the table shows | What to do |
   |---|---|
   | one pitch stands out from its neighbours | [equalizer](#equalizer) |
   | `start` fits and `later` does not | the sound fades otherwise: decay of the instrument, [length](tone.md#match-the-length) or [plucked notes](#plucked-notes-that-fade). Neither an equalizer nor the strength corrects it |
   | `over` is off at most pitches | the tone: equalizer, or [another sound](tone.md#choose-another-instrument) |
   | `over` is off in one passage only | [a track of its own](#a-tone-that-differs-by-passage) |
   | the same number everywhere | the fader |
   | nothing stands out, but `apart` is large | single notes: go on with 2 |

2. **Measure how the instrument turns strength into level.** Write a MIDI file with one pitch at eight strengths from 16 to 127, each held for 2 seconds and followed by 2 seconds of rest. Export it once and read `mean_volume` of each note:

   ```bash
   ffmpeg -hide_banner -ss 4 -t 2 -i strength.wav -af volumedetect -f null -
   ```

   Every instrument has its own curve, and a curve can jump where a louder recording takes over. Do not carry it over to another instrument. If the strength changes the level too little, [use a controller](daw.md#change-an-instrument). **Write two values of it first, export once, and see that the level changes.** Some instruments ignore a controller. Then draw the volume of the track instead.
3. Change the notes by `move` and write each change into the MIDI file. The script moves only 70 % of what is missing, at most 5.6 dB up and 4.9 dB down, because each note changes what the next one is measured against. Notes that it does not judge stay as they are: another part covers them, the voice sings them, or they are too faint in the original.
4. Export the track, add up, and run the script again.
5. **Look at the overtones last.** A note that was made stronger also becomes brighter. Some notes fit at their own pitch and had overtones 5 to 13 dB too strong. Make those softer, although the note itself is then a little too weak.

## Equalizer

1. Take the differences of each pitch from the table above. One pitch that stands out is a habit of the instrument. Take the target from the original, not from a textbook curve or another instrument.
2. **Cut narrowly at the pitches that need it, not everything below a point with a steep low cut.** A steep cut also shifts the waves above that point, while their level stays the same. The track alone looks right, and the same pitch in another track is cancelled. In one song a cut of 48 dB per octave at 130 Hz made one note at 392 Hz about 7 dB weaker in the whole mix.
3. Compare the whole length of the notes, not only their beginning. A sound that fades sooner than the original fits at the start and is too weak afterwards.
4. **Try it on the exported track first.** An equalizer can be calculated without the DAW. Compare about three settings:

   ```bash
   ffmpeg -i piano.wav -af "equalizer=f=175:t=q:w=8:g=-5" -c:a pcm_f32le piano-eq.wav
   python3 scripts/mix_parts.py piano-eq.wav=-3 strings.wav=0,-20 bass.wav --out mix-eq.wav --replace
   python3 scripts/note_balance.py no-voice.wav@0.05 mix-eq.wav --part piano-eq.wav --midi song.mid --track piano --voice guide --bpm 120
   ```

   Look at the neighbouring pitches, at the bands of single bars, and at the loudest moment that `mix_parts.py` prints.
5. Set only the chosen one in the DAW and export the track. The width (`Q`) is counted differently in each tool: the [guide of your DAW](daw.md#add-an-effect) may say how to convert it.
6. Check that the DAW did what was calculated. Give the track before the change, the new export, and the first one with the calculated equalizer. The notes must be the same in all three:

   ```bash
   python3 scripts/eq_curve.py piano.wav piano-new.wav piano-eq.wav
   ```

   It prints both curves and marks each semitone that differs by more than 1 dB. It stops when a note is missing or added in the new export. In one song a pitch next to a cut went down by 4 instead of 10 dB, because the DAW made the cut narrower.
7. Look for [places that got worse](#places-that-got-worse) in the whole mix.
8. When the bands of one equalizer are used up, add a second one.

This trial is for an equalizer on a single track. An instrument that answers to strength, a compressor or a limiter has to be tried in the DAW.

## Calculate before you give up

Do not write that a difference cannot be corrected before you have tried it on the exported files. An equalizer, a level and an added layer can all be calculated (`equalizer` and `volume` of ffmpeg, `mix_parts.py`). In one song five of six differences that had been left over were solved this way before the DAW was touched. Then [ask](../SKILL.md#ask-whether-to-correct-known-differences), with the calculated effect.

- **Stop** where the calculated effect is smaller than the difference between two exports of the same notes. Export twice without a change to learn it. It was 0.3 to 1.3 dB in the overtones of one piano.
- **Measure the bars without low notes on their own.** The average of a section hides them. An equalizer that helps the low notes can also raise the knock of the keys: in one song 80 to 160 Hz was 5 to 13 dB too strong there. Move the high notes of those bars to a track of their own and cut only the pitches of the knock.
- **A sound that fades too soon:** copy the same notes to a second track with the same instrument, raise only the missing pitch with a narrow equalizer, and bring it in slowly after the start with a controller for the level. In one song this brought a low piano note from 9 to 2 dB away from the original.
- **Before you choose a sound for a layer, export one note and measure at which pitch it sounds.** A bass sounded an octave below the written note, and the level of the band did not show it.

## A tone that differs by passage

If the original plays one passage with another tone, do not look for a strength or an equalizer that fits both. Add a track with the same instrument, move the notes of that passage to it, and set its tone there. Check afterwards that no note is in both tracks.

## Plucked notes that fade

A sound that is held has the right average level and still begins too softly and ends too loudly.

1. Measure the level of the same instrument in the original every 0.1 seconds from the start of each note. Lay the notes on top of each other and take the middle value at each point. [`sound_shape.py`](tone.md#measure-a-new-sound-first) shows the places where the difference lasts.
2. If the instrument has a control for a muted string, use it first.
3. Draw the rest with a controller for the level, in short steps, and set the strength of the start note by note.

The first quarter of a second can keep another shape. If so, tell the user after the listening.

## Few struck sounds

For a few metal or wooden hits measure each one: start, level, left against right ([tools](mix.md#strength-of-one-drum-hit)).

- **Switch off any random choice of recordings before you measure.** Otherwise the start moves with every export.
- A late start: put that note earlier.
- Pan: set, export and measure, twice if needed. Do not calculate it from the number at the knob.

## Notes that fade at the end

Measure held notes and the end of the song every half second, not as the average of the note. Compare the bands and the level of each track together: then you see whose sound is left over. It can be an overtone of a lower note in another track.

Real strings become darker while they fade, and an instrument that is played at one strength stays bright (observed in one song). Divide the note and play its second half on a [track with fewer highs](#a-tone-that-differs-by-passage).

## One round

1. Change the value or the notes.
2. **Save**, or undoing the export can bring the old values back.
3. [Export only the changed track](daw.md#bounce-one-track), take a copy, undo, and check the values.
4. Add it to the earlier exports of the other tracks and measure.

Write the values of equalizers and faders down from their open windows at the end, not from notes made on the way.

## Places that got worse

**Do not measure only what you changed.** A correction of one track can weaken a note of another. Compare the whole mix before and after with the original:

```bash
python3 scripts/got_worse.py no-voice.wav@0.05 mix-old.wav mix.wav --bpm 120 --midi song.mid --track piano,strings,bass
```

It lists what moved away from the original, the worst first: thirds of an octave in every bar, and single notes. Add up the same files for the tracks that you did not touch, because each new export differs a little. Export the mixes as long as the original: the script stops when one file ends while another goes on with sound. For another metre or a changing tempo give it the same MIDI file and `--bpm` as [`note_balance.py`](#strength-note-by-note).

- Find the reason for each place. A change that you wanted can be among them.
- After large corrections ask another agent to search the whole song for places that got worse, without saying what you changed. In one song it found the note that a low cut had cancelled, and the check of the corrected places had not.

## When to stop

Measure all tracks together, before and after, in the same way:

| What | Stop when |
|---|---|
| Level of each section ([`band_levels.py`](mix.md#measure)) | within 1 dB |
| Notes of each part (`from the original`, last lines of `note_balance.py`) | 2 dB away on average or less |
| Bars in which the [voice is hidden](mix.md#check-that-no-part-hides-the-voice) more than in the original | not more than before |
| [Places that got worse](#places-that-got-worse) (`got_worse.py`) | none without a known reason |
| Loudest moment (last line of `mix_parts.py`) | not above 0 dB |

- Measure bands in single bars too. In one song all sections were within 1 dB, and still 44 % of the bars were more than 3.5 dB off at 80 to 160 Hz. An equalizer at one pitch brought that to 30 %.
- **Measure the tracks that you did not touch again.** They are compared inside the mix, so their numbers move as well.
- **Before you say that everything is corrected, go through the table that the user saw, row by row, and measure each row in the way in which the difference was found.** A good average of the part can hide that one of them is still there.
- Sort the notes that are left by reason: already at full strength, a habit of the instrument, hidden by the voice. They go into the [table after the listening](../SKILL.md#ask-whether-to-correct-known-differences).
- Then [let the user compare](../SKILL.md#prepare-a-listening-comparison) before and after. The numbers do not tell whether it sounds better.
