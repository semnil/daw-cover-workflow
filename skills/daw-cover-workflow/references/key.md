# Change the key

A singer may need another key. When everything except the drums is MIDI notes, the key can be changed without making the sounds again. Some steps touch the screen: read [Screen](screen.md) before the first click. Commands start in the folder of the skill.

Distinguish a test from a decision. If a change is likely and would affect the backing, test the uncertain parts on a copy first. Use an existing trial if the material, key and settings still match. Label that trial separately and keep the accepted version unchanged.

Once the key is settled, make a new version only if it actually differs. In either case follow [the steps before recording](../SKILL.md#before-recording), including any comparisons waiting for this decision.

## Try it on a copy

1. Save, [copy the project](daw.md#save-and-go-back), and open the copy.
2. When the DAW asks whether to open an auto-saved version, read the two times. Take your own save when it is newer.
3. Select all regions **except the drums** and [transpose](daw.md#transpose-the-notes) them by the number of semitones. Drum notes choose the drum by their pitch, so they must not move. Noises whose pitch is used for something else, such as the place between left and right, stay too.
4. Read the number of selected regions. When the screen shows the change afterwards, do not stop there: measure.
5. Export a sample of each kind present, including parts that must stay put. Use a separate trial folder and distinct names.
6. Preserve the trial and its results in the [chosen folder](start.md#choose-the-project-folder). Return to the accepted version while the decision is open.

## Measure the change

```bash
python3 scripts/check_key.py bass.wav bass-keytest.wav --midi song.mid --track bass --bpm 120 --shift -2
python3 scripts/check_key.py kick.wav@-16 kick-keytest.wav@-16 --midi drums.mid --track kick --bpm 120 --shift 0
```

- `--shift` is the number of semitones it should have moved: 0 for drums.
- `--midi` takes the notes before the change. Only their times are used.
- An export that begins later needs `@` with a negative value. It can differ before and after.

1 lists bars that did not move, notes that are gone, and other sounds: look for a region that was not selected. `cannot be told` is the number of notes that were not recognised; they do not count as passed.

It does not tell:

- noise without a pitch: 2 comes back
- how the sound changed. An effect that does not follow the pitch makes it different. Let the user hear it once.

Check the playable range and [verify every event in the exported material](export.md#check-every-midi-note-against-audio) using the effective pitches and unchanged drum map. A trial covers only its sample. For a full key change cover the whole song.

## When the key really changes

Keep the old version and its check list. If the saved trial matches the chosen key and current material, continue from that copy. Check what was already shifted before applying any change. For the new version export a complete set and run `check_key.py` on each. The check list compares with the old MIDI, so `check_notes.py` would fail: export the MIDI after the change and use it in the list. See first whether the exported MIDI [holds the transposition](daw.md#export-the-notes). If not, change the numbers of the notes in the file. Let the user hear the chosen sounds in the new key.
