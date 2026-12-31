# Chords

Read this before you write notes of chords. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts).

Use this page for overlapping notes. A chord name alone cannot identify the notes actually sounding. Check them against the original and any usable stem. Steps using repeats need comparable bars on the stated grid. Without them, review each change in context and record which notes remain uncertain.

1. Let the DAW analyse the original and read the names bar by bar ([how](daw.md#turn-sound-into-notes)). In sections where the harmony changes its pattern, some names can be wrong. A DAW without this function is no obstacle: go on with 2.
2. Lay the repeating bars on top of each other and list the pitches that begin at each sixteenth. This shows a chord more clearly than one bar. Another section in `--against` shows what sounds in one of them only.

   ```bash
   python3 scripts/pitch_table.py other.wav --bpm 120 --bar1 0.05 --repeat 17-32,49-64/4 --against 33-48/4
   ```

   `over` can be an overtone of a lower note. `L` and `R` tell the side. The table lists candidates and does not judge.
3. Verify `only in` candidates in their own section. Use a separate track when independent control is needed.
4. A distance in the row `echo` points to an echo: give it a track or an effect of its own. This table measures both sides together, so it does not tell the side. `none found` does not prove that there is none. Settle side and number with [Measure echoes left and right](effects.md#measure-echoes-left-and-right).
5. Before you put the notes into the DAW, compare them with the sound in both directions.

   ```bash
   python3 scripts/check_notes.py chords.mid other.wav --bpm 120 --bar1 0.05 --repeat 9-24/4 --repeat 25-40,57-72/4
   ```

   A stem that holds several instruments gives many candidates, even for right notes. Check candidates against the unsplit sound. Fewer findings can also mean missing material. Look at rows with `always` first, then at places that come up in every repeat. Some missing notes stay hidden, so an empty list is no proof. Then [look for clashes](../SKILL.md#look-for-clashes-before-anybody-listens).
6. Match the length with [Match the length](tone.md#match-the-length). Chords overlap, so use `note_ends.py`.
7. Make the sound with [Match the sound](tone.md). Check how it sits with any deliberate level changes in the backing.
8. After you copied a pattern to the end of the song, export and run `only_one_sounds.py`: the original may stop earlier, or play something more ([list](export.md#what-goes-into-the-list), 4 and 5).
9. Measure the width now, not at the end. Later it means making the chords and everything above them again ([Level and width](mix.md)).
