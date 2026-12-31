# Chords

Read this before you write notes of chords. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts).

Use this page for overlapping notes. A chord name alone cannot identify the notes actually sounding. Check them against the original and any usable stem. Steps using repeats need comparable bars on the stated grid. Without them, review each change in context and record which notes remain uncertain. For a stem with several instruments, also [check for extra notes](#check-extra-notes-in-a-mixed-stem), even in passages without chords.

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

## Check extra notes in a mixed stem

When a stem contains several instruments and one sustained sound plays their notes, check what the performance adds or obscures. Cover every affected passage, including transitions. Preserve the current version and reuse its verified renders. Keep monitoring silent during draft checks. Leave listening decisions until the user resumes.

1. **Establish what must stay.** Align the full original, separated stem, assigned instrument alone and whole performance at the same project time. [Match playback loudness](mix.md#match-playback-loudness) over the same passage on local comparison copies. Compare the two full mixes and the two isolated outputs. If other instruments share the stem, also compare their combined parts with it. Verify apparent gaps against the full original. Keep the actual mix balance intact. Keep each comparison gain steady through the passage, including rests. Record required notes, distinct attacks, sustained lines and intended gaps from the original before editing. Keep doubtful events separate. Before the first trial, [fix the comparison positions and settings](#compare-revisions-at-the-same-positions).
2. **Explain each difference.** Give the project time, instrument, what the original does, what the performance does instead, the evidence, suspected cause and proposed action. Give the timing or level difference where measurable. Keep observations separate from guesses. A large difference alone never justifies deleting a note.
   - **Repeated key:** Does a new MIDI start have an independent attack in the original? Check for a held note, a slide or an echo before treating it as a new strike.
   - **Overtone:** Does an upper pitch follow the lower note's attack and fade? Check for independent movement or a distinct start. A harmonic relationship alone cannot rule out a played note.
   - **Doubling:** Is another part already playing that line? Isolate each part and compare them together with the original. Preserve intentional layers and distinguish leakage from a second player.
   - **Tail:** Compare the key release, the audible end and the next attack with the gap in the original. Check the pedal and the [instrument release and effects](tone.md#match-the-length) before changing note lengths. A tail can fill a rest without another attack.
3. **Test two changes independently.** Start both trials from the same unchanged version. Use the same passage, lead-in, guide state and processing. Change only the factor under test.
   - **Thinning:** Where a separate attack is weak in the original, check whether another part already carries the sound. Temporarily mute only the suspect event on a copy. Muting an entire part cannot isolate one note. Keep the sound and remaining notes unchanged. Check whether false attacks disappear and whether a needed voice drops out.
   - **Separate tracks:** Divide short and sustained parts by their behaviour in the original. Use [independent instruments](daw.md#copy-a-track) so each has its own release. Start with the same sound and keep every note exactly once. Preserve controllers and routing. Check that the split itself preserves playback before attributing a change to the sound. Then adjust the short part's articulation or release alone and verify that gaps return while held notes continue.
4. **Recheck against the source.** For each trial, render the changed parts and their combined result. [Compare each revision](#compare-revisions-at-the-same-positions) with the unchanged version. Trace the required notes from step 1 to the output, including neighbouring attacks, quiet lines, chord voices and tails. Trace added attacks back to the original. [Verify each MIDI event](export.md#check-every-midi-note-against-audio) as well. Record what improved, what was lost and which action you took at each time. If a needed sound disappears, restore it and retest. Keep only verified corrections, recheck any combined edit and [mark unresolved passages](../SKILL.md#identify-passages-to-revisit) for listening. A missing required check leaves the draft incomplete.

### Compare revisions at the same positions

1. **Fix the comparison before editing.** Map each original MIDI event to its destination or omission and reason. Keep the original positions in the comparison even when a note moves. Include omitted positions, neighbouring notes and unchanged passages in every run. Use the same aligned source, reference gain, pitch bands, time windows, guide state and decision rules. If a setting changes, measure both versions again. Keep missing measurements visible.
2. **Separate the results.** For each position compare the attack (time and strength), held level and decay after release against the source. Record signed differences and absolute errors with units for each measure, individual regressions and group medians. At an omitted position, check for a new attack, a previous tail or another instrument. Keep missing attacks separate from measured level errors. An improvement in level cannot clear a worse tail, even if fewer notes stand out.
3. **Check what happens in the mix.** Compare each instrument alone, the two together and the actual full output. If a clear attack weakens in the mix, inspect both channels separately and the sum with overlapping parts at their actual gains. Isolate the overlap on a copy and check for cancellation, masking and shared processing. Test local changes to strength, length or onset one at a time. Keep a timing change only if the original supports it and a fresh mix confirms the improvement without losing required sound.
4. **Repeat at the saved listening level.** After [matching loudness](mix.md#match-playback-loudness), apply the same saved reference setting to both versions and remeasure the fixed positions. Reuse identical measurements. When the gain changes, reuse renders only if the gain is applied after all processing. Otherwise render again. Check peaks and restore the playback state. Report counts and totals for each gain separately, including borderline cases that change classification. Keep remaining regressions open for listening.
