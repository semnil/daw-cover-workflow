# Bass

Read this before you write bass notes. Commands start in the folder of the skill. Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts).

A bass plays one note at a time, so the converter for voices suits it well ([Turn sound into notes](daw.md#turn-sound-into-notes)). Most notes of such a draft can stay.

1. Compare the draft with the stem. The same places of the repeats are compared for extra, missing and octave errors.

   ```bash
   python3 scripts/check_notes.py bass-draft.mid bass-stem.wav --bpm 120 --bar1 0.05 --late 0.05 --repeat 9-24/4 --repeat 25-40,57-72/4 --all
   ```

   `--late` is only for a draft whose notes lie behind the bar lines ([why](drums.md)). Extra notes are mostly short pieces of a slide: `a short piece of the slide`.
2. Set a `cannot tell` place to what most repeats play. For what stays open, and for missing notes, run the same command on the stem of another app. A note that was only lost in one separation is added. When the octave is in doubt, measure whether the lower one has sound of its own.
3. Compare again until 0 comes back. Then [look for clashes](../SKILL.md#look-for-clashes-before-anybody-listens).
4. Compare where notes begin and end. First compare two separations with each other: do not aim finer than their difference.

   ```bash
   python3 scripts/note_times.py bass-app-a.wav@0.05 bass-app-b.wav@0.05 --midi song.mid --track bass --bpm 120
   python3 scripts/note_times.py bass-app-b.wav@0.05 trial.wav --midi song.mid --track bass --bpm 120
   ```

   How to correct it, and the row for the check list, are in [Match the length](tone.md#match-the-length).
5. Whether a note is held to the next one or cut short changes the feel of the song. A tenth of a sixteenth passes. Measure this from the first export on.
6. Make the sound with [Match the sound](tone.md).

Before you hand over, make rows in the DAW with kick and bass only, to switch with the original ([how](../SKILL.md#prepare-a-listening-comparison)). When the kick cannot be taken out of the original alone, cut the treble of both drums in the same way, and say that the dull sound is on purpose.
