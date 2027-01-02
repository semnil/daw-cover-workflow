# Bass

Read this before you write bass notes. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts).

Use the single-note [converter](daw.md#turn-sound-into-notes) only for a single line. For overlapping pitches consult [chords](chords.md). Use the repeat comparison below only for matching passages. Check unique bars directly against the recording.

1. Compare the draft with the stem. The same places of the repeats are compared for extra, missing and octave errors.

   ```bash
   python3 scripts/check_notes.py bass-draft.mid bass-stem.wav --bpm 120 --bar1 0.05 --late 0.05 --repeat 9-24/4 --repeat 25-40,57-72/4 --all
   ```

   `--late` is only for a draft whose notes lie behind the bar lines ([why](drums.md)). Extra notes are mostly short pieces of a slide: `a short piece of the slide`.
2. Investigate `cannot tell` and missing notes against the original and any independent local separation. A majority of repeats is a clue. Check octave and performance differences before accepting a change.
3. Check corrections and [look for clashes](../SKILL.md#look-for-clashes-before-anybody-listens). Review uncovered notes separately even when the program returns 0.
4. Compare starts and ends. If two separations are available, first measure how closely they agree. Do not claim greater precision than the evidence allows.

   ```bash
   python3 scripts/note_times.py bass-app-a.wav@0.05 bass-app-b.wav@0.05 --midi song.mid --track bass --bpm 120
   python3 scripts/note_times.py bass-app-b.wav@0.05 trial.wav --midi song.mid --track bass --bpm 120
   ```

   How to correct it, and the row for the check list, are in [Match the length](tone.md#match-the-length).
5. Check note length from the first export. Listen in context for the difference between a held and a clipped note. A time threshold alone cannot decide the feel.
6. Make the sound with [Match the sound](tone.md). A plucked bass fades while the key is down. If the user wants that difference corrected, see [plucked notes that fade](tune.md#plucked-notes-that-fade).

Only for a requested, unresolved comparison with both instruments present, reuse or prepare rows with kick and bass only, to switch with the original ([how](../SKILL.md#prepare-a-listening-comparison)). When the kick cannot be taken out of the original alone, cut the treble of both drums in the same way, and say that the dull sound is on purpose.
