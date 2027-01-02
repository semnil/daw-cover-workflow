# Check exported sound

Read this before you write a check list, when parts are added, and when a row fails or cannot be measured. Invoke the script from the skill folder with the full path to the check list in the [chosen project folder](start.md#choose-the-project-folder). Exit codes, `--bar1` and candidates are explained in [Use the scripts](../SKILL.md#use-the-scripts).

## Scope of a check run

Use the [reuse rules](../SKILL.md#avoid-repeating-work) to plan checks before exporting.

- **Working correction.** Run the affected commands and any comparisons that depend on the result. Include shared effects, the combined output and interactions with earlier parts when affected. Run individual checks directly or give a working list its own output folder. Keep the full list and its reports intact. A partial run cannot pass the whole version.
- **Finished version.** Run the complete applicable list on the exact files being approved. Use that result for the same unchanged files at handover if the checks, coverage and purpose still match. Verify the files actually delivered. Check any conversion or new combination separately.
- **New result.** If a required check was missing, failed to measure or no longer applies to the current inputs, resolve the gap before approval. A saved finding is never a substitute for running the check. Record several reviewed findings from the same run together by separating their names with commas.

## Check every MIDI note against audio

For a full draft, cover the **whole song and every instrument**, including guides, layers and individual drums. Respect a narrower request and state its limits. A moving meter or a bar with sound can hide dropped notes. Even if every event plays, [check a mixed stem for extra notes](chords.md#check-extra-notes-in-a-mixed-stem) against the source. A note removed from both the MIDI and the output can escape this check.

1. **List expected events.** Use the current project timeline and MIDI, including repeats and edits. For each part, identify events by track, channel, position and note number. Keep simultaneous notes distinct. Record duration, velocity, intended sounding pitch or drum and destination. Distinguish deliberate mutes and control notes such as articulation switches. Account for these separately with a reason.
2. **Check actual sound.** Reuse aligned audio from the same assignment, settings and routing or [export the parts](daw.md#export-the-parts) with references muted. Confirm track identity, start offset and coverage through the last note. Use [checks 2 and 3](#what-goes-into-the-list) where supported. `check_export.py` screens whole bars. Compare individual attacks and pitches with `check_notes.py` and drum hits with `check_hits.py`. In these comparisons an extra MIDI event may be a note the instrument failed to play. Do not delete it to clear a finding.
3. **Fill gaps.** Check every event the scripts skip or cannot distinguish, including short, unique or overlapping notes and every voice of each chord. Inspect aligned audio at the expected time, allowing for the instrument's attack, sustained notes and legato. Check the pitch or drum sound, not just energy in that window. Where other sounds mask a note, isolate the voice or key on a diagnostic copy with the same patch, controller history and lead-in. Compare with the actual passage and intended combined output. If isolation changes the playing behaviour or evidence remains ambiguous, mark the event unverified.
4. **Trace each failure.** Compare a working event with a failing one. Follow the MIDI channel through the playable range, key map, velocity layers and loaded articulation. Check the effective note after region, track, project and instrument transposition against the actual pitch or pad. Check mutes, automation and routing from the instrument through the bus to the output. If the part sounds on its own, investigate downstream loss or masking before editing notes. Test one suspected cause at a time. Keep intentional pitches and drum assignments intact.
5. **Verify the fix.** Correct the source of the failure within scope, then re-export the affected parts and combined output from the corrected project. Verify the formerly missing events and unaffected neighbours against the original and stems. Check every occurrence affected by a shared setting across the song. Reuse unchanged results only within their [verified scope](#scope-of-a-check-run). Repeat after further edits that affect playback.
6. **Reconcile coverage.** Match each expected event to exactly one result for this version, keeping repeated notes and layers separate. For each instrument report the expected total and the counts verified, failed and unverified. Keep positions, causes, before and after evidence and output version for exceptions. Any remaining failure or gap makes the draft incomplete. Include unresolved locations among the [passages to revisit](../SKILL.md#identify-passages-to-revisit). A marker alone does not resolve a missing note.

## Write a check list

First identify the part, version, intended use and coverage of each check. Use one result for overlapping questions only when it answers all of them. Keep independent checks for different failure modes.

| Situation | Action |
|---|---|
| The feature is absent, such as drums in a drumless arrangement | Note why the check does not apply. Omit that command. |
| The check applies and the method fits | Run it. Record which tracks, notes and intervals were actually covered. |
| A tool, input or suitable passage is missing, or only some places were measured | Keep the gap visible. Check by another suitable method where possible and record its scope separately. An unresolved required gap blocks approval. |

Write the runnable checks one per line. They run side by side. Exit 1 flags findings and 2 means measurement failed. Never turn 2 into a pass. A clean list covers only the included checks. `--help` shows the form.

```bash
python3 scripts/run_checks.py /path/to/project/checks.txt
```

**Do not move, replace or delete a file while the checks run.** On a busy computer they take several times as long: look at `uptime` before you stop them.

Keep a list for the current version and add rows as parts are completed. Retain the old list with its version. Paths count from the folder of the list. Keep [storage planning](../SKILL.md#keep-the-work-folder-small) separate.

**Put a mark in front of the name.** `must` is for what is wrong when it is found, `hint` for what has to be looked into first. The last line counts them apart. A row without a mark counts as `must`.

| Mark | Checks |
|---|---|
| `must` | what compares with your own notes and accepted sound: missing and extra notes, pitch and place, silence, clipping, uneven level of the same note (`note_levels.py`), difference from an accepted trial; also a leak of the original, the length of single notes (`note_times.py`) |
| `hint` | what compares with the original: level, sound, width, echo; candidates from stems (`only_one_sounds.py`), length of chords (`note_ends.py`), decay of drums (`hit_decay.py`) |

Investigate every `hint`. A difference in level can reveal a missing part. For level alone see [how far to go](mix.md#how-far-to-go). Correct errors and ask the user about deliberate musical differences.

**`known`** applies only to a reviewed finding. Put the version, part or interval and reason on a `#` line immediately above the check. Run the checks once. Read the full `NAME.txt` and keep the ID printed on the `review` line of that run. Use the same list and output folder with `--accept NAME --review ID`. This records the reviewed result without running any commands. It does not approve the current files or the whole list. Only a nonempty finding (exit 1) can be stored. The script records the list name, check name, kind, note, expanded command and exact output in `checks-known/LIST.reviews/NAME.json` beside the list. `LIST` includes the file extension.

Each run retires the previous ID in its output folder. Keep `review.json` with its reports. A missing or changed record, another list or run, or a changed selected report blocks acceptance. Review a fresh result if needed. A successful recording returns 0 even if other checks remain unresolved. Keep the original check statuses and run the required checks on the final version.

A change in any of these requires review. A difference of one second and one millisecond must not share an automatic allowance. Apply any justified tolerance in the measuring tool. Older text and JSON records do not identify results saved by this procedure. Read them, verify the current findings and accept again only if still justified. A clean result needs no exception. A measurement failure always stays a failure.

- The reason says **which sound is missing or too much**, not only a number. If you cannot write that, you are not finished. Measure it, do not guess.
- On your own you may accept only small differences of level and what comes from the way of measuring. A real difference from the original in notes, length, place, pitch, sound, space or width is corrected, or left by a decision of the user. Write the date of the answer into the reason.
- The record compares reports, not file contents. Update the version in the note when the audio or relevant settings change, even if a path is reused. Recheck the reason, the affected files and their identity. Never accept an actual leak, a missing required check or a safety failure as a known difference.

## What goes into the list

1. **Is the original in it?** Give the original and every stem that was split from it. Files that begin inside the song need `--start` with the second in the song. Trace the source of every part too. A negative search alone cannot establish that the file is clean. Where the required tools are unavailable, keep the check open until there is adequate independent evidence for the whole file.

   ```bash
   python3 scripts/check_original.py backing.wav original.wav@0.05 vocals.wav@0.05 drums.wav@0.05
   ```

   Before you rely on it for a new song, mix the original into your file as loud as a forgotten track would be, and see `FOUND`. A copy moved by up to 0.1 s is found. A quiet one, or one with another pitch or speed, is not. `ok` is therefore no proof.

   When `FOUND` appears, do not use the file until you know that the original is not in it:

   - Look in the DAW for an original that is not muted and for a solo that was left.
   - Measure the parts one by one, also those that are `ok` but `only alike`. A part alone has rests and can pass, while the same part inside the song fails.
   - A part made of the same sample as the original, or calculated very close to it, gives `FOUND` without holding the original. For a sound made by a script, make it again while the original cannot be read:

     ```bash
     python3 scripts/rebuild_blind.py made --hide /path/to/project,/path/to/temporary --show /path/to/project/own-parts -- /bin/zsh make_parts.sh OUT
     ```

     If Codex reports `sandbox-exec does not work here`, the check could not run (exit 2). Use the same command in a local Mac terminal where the script can hide the original. Keep the restrictions in the script and wait for a measured result.

     `made` holds the sounds in use. `--hide` lists every place with the original, its stems or copies of them, `--show` only your own sounds that are needed; run `check_original.py` on them first. 0 means that the same files came out without the hidden sound. It says nothing about a file that is listed as `NOT MADE AGAIN`. Files are recognised by the end of their name, so sound kept as `.npy` is not hidden. For a sound made on the screen of the DAW, look instead at what the track and its instrument hold.

   When you decide to use such a part, split the check: the song without the similar parts goes to `check_original.py`, and the parts themselves are compared with the version that was examined. Before you rely on it, mix the original and available reference stems one by one into the song without these parts, as loud as a forgotten track, and see `FOUND` each time. When `same_sound.py` finds another sound later, examine that part again before you write down its new sum.

   ```text
   must original: check_original.py no-drums.wav original.wav@0.05 vocals.wav@0.05 drums.wav@0.05
   must drums-proven: same_sound.py ../parts/kick.flac=SUM ../parts/snare.flac=SUM
   ```

   `python3 scripts/same_sound.py --print FILE` prints the `SUM`.
2. **All parts together:** silent parts, sound in bars without notes, a mix that is louder than its parts, forgotten parts (only with `--mix`). Silence points to a wrong key number or a knob at its end. Extra sound points to the metronome, a solo, or a track that was not muted. Two files with swapped names are not noticed.

   ```bash
   python3 scripts/check_export.py song.mid --bpm 120 bass=bass.wav kick=kick.wav@-16 --mix mix.wav
   ```

3. **Pitch and place.** `--repeat` groups bars with the same pattern: `9-40/4` means that bars 9 to 40 repeat every four bars. Only what comes three times or more is measured. **For sound exported from the DAW that holds these notes, write `--repeat auto`**: the script finds the equal bars in the MIDI. Do not use `auto` on a stem of the original, because the draft would then count as right. Review uncovered and nonrepeating passages separately. Verify actual coverage even with `auto`.

   ```bash
   python3 scripts/check_notes.py song.mid bass.wav --tracks bass --bpm 120 --repeat auto
   python3 scripts/check_hits.py drums.mid kick.wav --bpm 120 --bar1 -16 --repeat 9-72/2 --tracks kick --only --export
   ```

   `--only` says that the file holds just that drum. A low note (below A3) that is wrong in the same way in every repeat is found only where it should be silent.
4. **Mistakes in the notes themselves.** Checks 1 to 3 compare with your notes and pass even when those are wrong. A pattern copied to the end goes on where the original has stopped. Give one stem of the original and all of your parts that are in it. Do not give two whole mixes: other instruments would hide it.

   ```bash
   python3 scripts/only_one_sounds.py original-guitar.wav@0.05 gtr-1.wav gtr-2.wav gtr-slide.wav --bpm 120 --louder 8
   ```

   - `only in mine`: a candidate to delete. **First measure the same pitch in the song before the split**: stems lose the end of a note.
   - `only in the original`: a missing note, an echo, or another instrument.
   - Anything shorter than four sixteenths, and a second pitch over a sound of yours, does not appear here. Use check 5.
   - Not for another metre than 4/4 or a changing tempo. [Search those passages in another way](#search-passages-that-do-not-repeat).
5. **What sounds although no note says so.** Run `check_notes.py` on the same stem, with the song before the split and with your whole mix.

   ```bash
   python3 scripts/check_notes.py song.mid original-guitar.wav --tracks gtr-1,gtr-2 --bpm 120 --bar1 0.05 --repeat 9-24/4 --repeat 33-40,57-64/4 --song no-voice.wav --mix mix.wav
   ```

   `NOT IN YOUR MIX, or too weak`: 6 dB louder in the song. `your mix has it`: the sound of another part that leaked into the stem. **Do not call it a leak only because something sounds there**: compare the level. Rows with `overtone?` (with `--all`) are mostly a matter of sound, but can hide a missing note: look at those with the largest difference first. Bars that do not come three times or more are not measured: [search them in another way](#search-passages-that-do-not-repeat).
6. **Settings** of all instruments and effects in use. No script reads them: compare them in their windows ([how](tone.md#keep-the-settings-of-an-accepted-sound)).
7. **Accepted trials:** `same_as_trial.py`. Drums that keep their sound and are only played in another way: `same_hits.py` ([how](tone.md#short-sounds-in-a-sampler)).
8. **Level of the whole song**, a few bars at a time in bands (`band_levels.py`). Use the [accepted mix](finish.md#use-the-accepted-sound-itself) if separate parts cannot reproduce its processing.

   ```bash
   python3 scripts/mix_parts.py bass.wav kick.wav@-16 hat.wav@-16=-5 perc.wav@-16=-6/1 --out mix.wav --replace
   ```

   - For independent parts, refresh the test sum `mix.wav` once per batch that changes its inputs. Use a disposable path only, as `--replace` writes over the old one.
   - Parts [exported as regions](daw.md#export-the-parts) can lack fader and pan. Write the dB behind `=`, using left and right changes as `=LEFT/RIGHT` when independent. Use a knob value (`=0,-32`) only for the [matching pan behavior](daw.md#set-fader-and-pan). For a drum whose values you do not know, `--like` takes an earlier mix and calculates them; this does not work for synths. Parts exported as tracks can hold both already: writing them again applies them twice.
   - **When a new sound is missing, stop. Do not use the old one silently.** A program of your own that adds the parts has to compare the names in the newest MIDI with the files, and stop on missing, old and unused ones.
   - Put "add, check, delete the sum" into one script per version, so that one command does it all. Two runs at once would delete each other's sum. Begin the script with this line:

     ```bash
     shlock -f run.lock -p $$ || { echo "another run is not finished yet"; exit 2; }; trap "rm -f run.lock" EXIT
     ```

9. **Width** at the same places (`band_levels.py` with `--side --low`), note by note (`note_sides.py`), hit by hit (`hit_width.py`). See [Level and width](mix.md).
10. **Kick and snare** (`hit_balance.py`, [how](mix.md#strength-of-one-drum-hit)), and after a change of sound also `hit_decay.py` ([how](tone.md#does-a-drum-stay-too-long)).
11. **Length of the notes.** `note_times.py` for one note at a time, `note_ends.py` for chords ([how](tone.md#match-the-length)). Lengths that differ on purpose appear too: let the user decide, and write reason and date into the list.

## Search passages that do not repeat

`only_one_sounds.py` and `check_notes.py` expect 4/4 and one tempo, and `check_notes.py` measures only what comes three times or more. `only_one_sounds.py` needs no repeats and lists what is only in yours too. In 4/4 with one tempo, run it over the whole song first. Then search the passages that do not repeat for what it cannot see: short sounds, and a second pitch over a sound of yours. In another metre or with a changing tempo, search the whole song as below. Do this before the user listens. A clean result elsewhere says nothing about these passages. No script here does this search. Write one for the song, with the time of every beat.

1. For each stem of the original, add up only your own parts that are in it, and compare these two. **Do not compare the two whole mixes.** In one trial that gave more than 100 places with a difference of 10 dB or more, and at most two of the five places where notes were really missing were among them.
2. Write down the level of every pitch in both, every half beat. Include the high pitches for which you wrote no note. Take a place as a candidate when the stem is clearly louder. In one song 7 dB was useful: set the limit with notes that you leave out on purpose. Where yours is clearly louder, a note may be too many (this direction was not tried). Measure the same pitch in the song before the split before you delete it.
3. Test each candidate. It can be an overtone of a lower note, the voice, or another instrument. Some instruments that play recorded samples give nearly the same waveform at every strike of a pitch. Others change the recording with the velocity or from strike to strike. First compare two or more certain strikes of that pitch with similar strength. When they fit each other, take one as a template and measure how well it fits at the candidate. Set the limit with notes that are certain and with pitches that are certainly silent. When they do not fit each other, or there is only one, do not drop a candidate because of a poor fit.
4. Add the notes, then run the same search again. Do not add a weak sound that you cannot decide. Write down how many are left and where. After the answer tell the user, and [ask](../SKILL.md#ask-whether-to-correct-known-differences) whether to check them in another way or to leave them out.

## When a check fails

- For silence affecting one note, one key or a whole part, [trace the signal and verify a fresh export](#check-every-midi-note-against-audio). Check the drum assignments and whether a synth's waveform or width control is at its limit.
- A sound is not always the one you chose. `check_hits.py` gives 0 when another drum plays at the right place. Compare the levels in bands with the file of the chosen sound: a hi-hat without treble points to a wrong key number.
