# Melody

Read this before you use a separated voice as a draft, and before you call the melody finished. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts).

## Measure gaps in the separated voice

Check coverage before trusting a separated voice. A gap may be a rest or a separation error. Without a voice stem, compare the guide against the unsplit recording and identify any lines you cannot judge.

1. Where comparable passages exist, distinguish the same recording from another performance of the same words. Only the former should match exactly after alignment. Without repeats, check each line individually.

   ```bash
   python3 scripts/compare_stems.py --bpm 120 --bar1 0.05 --at 20,24,28 --repeat 33-48=81 appA=voice-a.wav appB=voice-b.wav
   ```

   The script calls places quiet in both separations rests. Verify this against the unsplit recording. Both can miss the same sound.

2. At a suspected gap, check the same place before separation and, if available, in another verified local separation. If evidence conflicts, leave the gap open.
3. Check local operation before any use. Confirm that the feature works offline with permitted test material. Network activity alone cannot establish what was sent.
4. Inspect other available stems for the missing voice. A rise in another part is a clue. Check it against the original in context.

Tell the user which one you use, with numbers, for example how many sixteenths differ by more than 6 dB between two places of the same recording.

## Compare with the number of sounds in the lyrics

Check every line for timing, length, pitch and omissions. Use independent counts only for sung lines where a counting rule and counts are available. Mark wordless passages as outside this check. For missing data, say where counts were unavailable and how the line was checked instead. Resolve unexplained gaps before accepting the guide.

1. Obtain only the number per line. Do not copy or store the words.
2. Record the unit before counting. For example, one Japanese convention counts a kana pair such as *kya* as one and omits the small *tsu* and long vowels. Choose a rule that fits the language and delivery. Do not assume one note per unit.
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

A difference is a question, not proof of a missing note. Show unexplained lines by location, alongside a comparable line if there is one.

Right numbers do not prove right pitch and place. The next section and the ear of the user do that.

## Decide quiet places by chord and repeat

Where the voice fades out, or slides up from below, the measured pitch turned into notes jumps up and down. In quiet places these three count more than the measured pitch:

1. **Rhythm.** Check the actual onset. Use sixteenths only where the performance fits that grid. Preserve timing elsewhere. For pitch changes within a sound see [below](#a-sound-that-moves-to-another-pitch).
2. **Chord.** Compare against the local harmony and [look for clashes](../SKILL.md#look-for-clashes-before-anybody-listens). An unusual note can be intentional.
3. **Repeat.** Use a matching performance to investigate a gap. Check one-off differences individually before changing anything.

Do not use the share of notes that agree with the measured pitch as a goal. It can fall when you correct well, because slides and fading ends are not written as notes. Tell the user the time of every note that you concluded instead of measured.

### A sound that moves to another pitch

When one sound is held, moves to another pitch and stays there, write two notes. The second note is not a new sound of the lyrics, so it does not have to lie on a sixteenth. Put on the grid, it can seem late although its pitch is right.

1. Candidates are lines with one note more than sounds, and the same place in lines with the same melody.
2. Measure a sound whose place you know first: a guide exported from the DAW. The `middle` at the end is the delay of the measurement. Give it to `--ruler` when you measure the original, with every repeat of the words in `--at`.

   ```bash
   python3 scripts/glide_end.py guide.wav --bpm 120 --from B3 --to A3 --at 20:3-4.5,36:3-4.5,68:3-4.5
   python3 scripts/glide_end.py voice.wav --bpm 120 --bar1 0.05 --from B3 --to A3 --at 20:3-4.5,36:3-4.5,68:3-4.5 --ruler 25
   ```

3. Treat `nearest` as an estimate when the measurements agree. If they disagree or only one is available, check by ear and report the uncertainty. Do not force a change onto the suggested grid.
4. Tell the user the times, and ask whether the second note seems early, late or right.
