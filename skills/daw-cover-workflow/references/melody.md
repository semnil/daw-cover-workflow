# Melody

Read this before you use a separated voice as a draft, and before you call the melody finished. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts).

## Measure gaps in the separated voice

A separated voice has places where the voice is gone completely. If you do not notice, the same words get notes in one line and none in another. Measure **before** you make notes.

1. Choose bars that repeat the same words, and bars in which the same recording comes twice. Where the recording is the same, a difference is an error of the separation.

   ```bash
   python3 scripts/compare_stems.py --bpm 120 --bar1 0.05 --at 20,24,28 --repeat 33-48=81 appA=voice-a.wav appB=voice-b.wav
   ```

   `dropped out` names the places where the voice is gone, `best` the better file. What is quiet in both separations counts as a rest. One separation alone cannot tell a rest from a gap.

2. Measure the same bars in the separation of another app on this computer and use the better one. Do this as soon as the first gap appears, before you correct notes by hand.
3. Before you use a new separation function, find out whether it works on this computer only. Do not trust the description alone: compare the traffic before and after with `nettop -P -L 1 -x -J bytes_in,bytes_out -p PID`.
4. Where the voice is gone, measure the other stems of that separation too. When `other` rises where the voice falls, the voice is in there. Accompaniment is in there as well, so also see whether the pitch fits a place with the same words.

Tell the user which one you use, with numbers, for example how many sixteenths differ by more than 6 dB between two places of the same recording.

## Compare with the number of sounds in the lyrics

The number of sounds in the lyrics comes from another source than the recording. Compared line by line, it shows missing and extra notes without listening.

1. Take **only the number per line** from a page with the lyrics. Do not copy the text, not even into a file. If you let another agent do it, ask for numbers only.
2. Decide first how to count, and write it into the notes of the project. In Japanese count one kana as one sound, a pair such as *kya* as one, and leave out the small *tsu* and long vowels. For another language choose the unit yourself, for example the syllable (not verified). Without the rule you cannot tell a gap from another way of counting.
3. Write a table `bar,bars,sounds` (first bar, number of bars, number of sounds) and compare.

   ```bash
   python3 scripts/count_notes.py guide.mid lines.csv --tracks GUIDE-A,GUIDE-B
   ```

4. Put lines with the same melody side by side, **also those whose number is right**: an extra note can hide a missing one.

   ```bash
   python3 scripts/count_notes.py guide.mid lines.csv --tracks GUIDE-A,GUIDE-B --same 33,45,65,77
   ```

   Suspect a short note marked `same pitch as the note before` first: one held note was cut in two. Other words can bring other notes, so not every row is a mistake. Measure whether the voice starts anew there before you delete.
5. Go through every line that differs until you can explain it. One sound sung on two pitches gives one note more, and that is right.

**Do not say "notes are missing" as soon as a number differs.** Tell the user the lines that you cannot explain, next to a line with the same melody.

Right numbers do not prove right pitch and place. The next section and the ear of the user do that.

## Decide quiet places by chord and repeat

Where the voice fades out, or slides up from below, the measured pitch turned into notes jumps up and down. In quiet places these three count more than the measured pitch:

1. **Rhythm.** Put the start of each new sound on the grid of sixteenths. Where only the pitch changes inside one sound, see [below](#a-sound-that-moves-to-another-pitch).
2. **Chord.** Take a pitch that fits the chord and the key. Decide about one that does not fit after comparing the repeats. When you are done, [look for clashes](../SKILL.md#look-for-clashes-before-anybody-listens).
3. **Repeat.** Put places with the same words or the same recording side by side and fill a gap from the other. Examine every note that only one of them has.

Do not use the share of notes that agree with the measured pitch as a goal. It can fall when you correct well, because slides and fading ends are not written as notes. Tell the user the time of every note that you concluded instead of measured.

### A sound that moves to another pitch

When one sound is held, moves to another pitch and stays there, write two notes. The second note is not a new sound of the lyrics, so it does not have to lie on a sixteenth. Put on the grid, it can seem late although its pitch is right.

1. Candidates are lines with one note more than sounds, and the same place in lines with the same melody.
2. Measure a sound whose place you know first: a guide exported from the DAW. The `middle` at the end is the delay of the measurement. Give it to `--ruler` when you measure the original, with every repeat of the words in `--at`.

   ```bash
   python3 scripts/glide_end.py guide.wav --bpm 120 --from B3 --to A3 --at 20:3-4.5,36:3-4.5,68:3-4.5
   python3 scripts/glide_end.py voice.wav --bpm 120 --bar1 0.05 --from B3 --to A3 --at 20:3-4.5,36:3-4.5,68:3-4.5 --ruler 25
   ```

3. When 0 comes back, put the second note on the thirty-second named in `nearest`, and end the first note there. 1 means that the places disagree or that there is only one: add repeats, or measure another separation.
4. Tell the user the times, and ask whether the second note seems early, late or right.
