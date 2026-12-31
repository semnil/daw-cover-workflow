# Finished files

Read this when backing, guides, stems and MIDI are made for other people. No file is made for hearing the whole song: the user hears it in the DAW ([listening comparison](../SKILL.md#prepare-a-listening-comparison)), and this page begins after it has passed. Commands start in the folder of the skill. Some steps touch the screen: read [Screen](screen.md) before the first click.

## Agree on what to hand over

Begin with who uses it and for what. Show the list before you export.

| File | For |
|---|---|
| Backing alone | recording the voice, video |
| Guide alone, one per part | singers: play it together with the backing and change only its level |
| Backing with guide, one per part | singers: one file is enough to practise |
| Stems, MIDI | mix, video, later changes |

Ask the user about the file type and the place for the singer. AAC is small; at 128 kbit/s a song takes a few megabytes.

A guide alone has the same length, start and form as the backing, and the same level as inside "backing with guide".

## Use the accepted sound itself

**Do not export from the DAW again after the song has passed.** A synth begins its waves at another point every time. The level of each note stays, but the width of a synth on two tracks changes by several dB. You would hand over a sound that nobody has checked.

1. Before the user hears the whole song, settle the form of the finished file: type, start (bar 1), end (after the last sound has died away), [level](mix.md#level-of-the-whole). A [fade at the end](daw.md#fade-the-whole-song) is in the DAW by then.
2. When a part passes in the DAW, [bounce it](daw.md#bounce-one-track) once and keep it. The checks run on this sound.
3. When the song passes, add the kept sounds and lower the sum by the dB of the output. This holds for bounced tracks that hold their fader and pan and not the level of the output; [find out](daw.md#bounce-one-track) what yours hold. When they lack fader or pan, keep the sound from an [export that holds them](daw.md#export-the-parts) instead. When they passed the output, leave out `--gain` and `--fade`. It works while the output has no effect. The parts can stay FLAC. The folder `out` has to exist.

   ```bash
   python3 scripts/join_parts.py out/backing-v01.wav parts/*.flac --gain -6 --length 210 --fade 201.5+3
   ```

4. Measure whether what was calculated (the fade) has the shape that the user heard in the DAW. Do not ask the user to listen to the file for this.
5. Calculate the guide files as well. `--gain` is the dB of the output when the bounced guides do not hold it. This works while the guide tracks have no effect and no moving volume.

   ```bash
   python3 scripts/finish_exports.py v01 --backing out/backing-v01.wav --guide GUIDE-A=a.wav --guide GUIDE-B=b.wav --alone HARMONY=h.wav --gain -6 --out out
   ```

**Mix the voice with the same files.** In a new project, line up the parts and the voice at bar 1. Export once with the voice muted, and compare with the accepted backing: `left over` of `find_gains.py` measures the residual after fitting the levels. A small residual alone cannot prove sample equality. One trial measured about −110 dB for the same parts, and about −30 dB when one soft hi-hat too many played. How to line them up in the DAW is not verified.

`mix_parts.py` is for measuring. It writes 32-bit files and does not stop when the sum is too loud: do not use it for finished files.

## Add one more part later

Lay the part over the last version by calculation. Everything outside it stays the accepted sound.

1. For listening, put the last backing and the new part on two rows of the DAW and set solo on **both**, otherwise the backing plays twice. Tell the user to leave the solo of the backing on and to switch only that of the new part, with the [click that leaves the other solos on](daw.md#switch-between-rows). Keep the fader of the backing at 0.0 and set the level with the new part alone. When it passes, make one trial with this level for step 4, and keep the new part alone.
2. Make a version with a new number. Leave the old one as it is.

   ```bash
   python3 scripts/join_parts.py backing-v02.wav backing-v01.wav voice.wav@-90
   ```

3. Add the same part to the stems. When the output lowers the whole, stems are louder than the backing by that amount: raise the part by the same dB.
4. Measure that only this place changed.

   ```bash
   python3 scripts/only_there.py backing-v01.wav backing-v02.wav --from 90 --to 115 --trial trial.wav
   ```

   With `--trial`, exit code 0 confirms that decoded samples outside the interval match the previous version exactly. Inside, each sample matches the approved trial to within two 24-bit steps. **For this addition, you can skip another full listen.** This exception does not cover changes to existing sounds.
5. Make the guide files from the new version, and [check before you hand over](#check-before-you-hand-over).
6. Remove the temporary backing track used for comparison in step 1. Keep the added part on its own track. For audio, replace its clip with the adjusted audio from step 3 and set its fader to 0.0 dB. For MIDI, keep the notes and raise the track fader by the amount from step 3. If the [fader](daw.md#set-fader-and-pan) cannot supply the full gain, apply the remainder at the instrument or an effect (not verified).

## Two guides at once

Where two guides sing the same pitch, their waves can cancel each other. With both in the middle, the note is weak on both sides. Move one to the left and one to the right, so that each ear hears one of them louder. Let the user listen before you decide it. `finish_exports.py` does this for the file with exactly two guides.

```bash
python3 scripts/lost_notes.py backing-guides.wav guide-a.wav --midi song.mid --track GUIDE-A --bpm 120
```

`missing`: gone on both sides. `thin`: the pitch itself is gone, overtones are left. `one side`: weak on one side only; this is counted, not failed. **Do not call a note missing before you have seen both sides.** A lost note is not found when the backing plays the same pitch, and notes shorter than 0.12 s are not measured.

## Export the stems

Two kinds of export are common. [Find out](daw.md#export-the-parts) what yours hold.

| | Regions | Tracks |
|---|---|---|
| Begins | where the region begins: needs `@` with a negative value | where you set the start: choose bar 1 for all |
| Fader and pan | often not in it: can be tried by calculation | in it, if the export is set so |
| Good for | while levels are being settled | when they are settled, before the user hears the whole song |

When you change from regions to tracks, take `@` and the dB behind `=` out of the check list.

The sum of the tracks, lowered by the output if they do not hold its level, has the level of the backing:

```bash
python3 scripts/mix_parts.py stems/bass.wav=-6 stems/kick.wav=-6 --out sum.wav
python3 scripts/band_levels.py backing.wav sum.wav --seconds 8 --at 16,48,80,128 --limit 1
```

With `--side`, single places can differ, because synths change their width with each export.

## Export the MIDI

[Export all notes](daw.md#export-the-notes). A DAW can leave muted tracks out without a word: add the guides afterwards when they were muted. Compare with the files that went into the DAW:

```bash
python3 scripts/same_midi.py song.mid guide.mid bass.mid drums.mid chords.mid --without HARMONY
```

It lists missing and extra tracks, other notes and other pitch bends. `--without` names tracks that were left out on purpose. When a name is in two files, the later one counts: put the version in use last.

## Check before you hand over

Put these into the [check list](export.md#write-a-check-list).

1. Is the original in any of the files? In a song with parts that are similar to the original, use the [split check](export.md#what-goes-into-the-list).
2. Do backing and guide, played together, give "backing with guide"? Length and form are compared too. A file with two guides moved to the sides gives 1, and that is right.

   ```bash
   python3 scripts/adds_up.py backing-guide-a.wav backing.wav guide-a.wav
   ```

3. Did a note of the guide get lost? `lost_notes.py`.
4. MIDI: `same_midi.py`.

**Do not subtract two exports of one project from each other.** With a synth in it, much is left over although both are right. Compare note by note (`lost_notes.py`, `same_as_trial.py`) or in bands. Drums made of samples can be subtracted.

## When there is a new version after the handover

Even when only a sound of the backing changed, look at everything that was handed over. One old file is enough to leave people unsure which one is right.

1. List what was handed over: practice files, videos, the text at the place of the files, version numbers and links in messages.
2. Write what changed and whether pitch or timing of the singing changes. Ask once whether to replace the whole list. Somebody may already practise with the old version, so do not replace anything unasked.
3. Replace what the user decided to replace. Then see that the uploaded sound, the sound inside the video, the text at the place of the files and the messages are the combination that the user chose. Sound and video may have version numbers of their own: which sound a file holds counts, not whether the numbers are equal. Compare the uploaded sound with yours (`cmp`). Where a video cannot get a new sound, upload it again and correct the links. When an old video stays, write into the text at the place of the files which sound is the right one.
4. Ask whether the old files may be deleted. Do not delete them before the new link has reached the person.

## Show the steps up to publishing

When the backing has passed, show the remaining steps before the user asks. **Ask three things at three times:** "do notes and timing fit?", "may a voice be recorded over this sound?", "may it be published?". Asked too early, the last one fails for differences that mixing and mastering would remove.

1. State how the sound is made now: instrument and effects of each part, level against the original, `crest` (`band_levels.py` without `--at`). Say that the original went through a mix and a master.
2. Ask whether a voice may be recorded over it. When the user names parts to improve, [decide on stage 5](../SKILL.md#decide-on-stage-5). If it is done now, begin with 3.1. If it waits for the key, do 3.1 when the key is settled, before 3.2. If it is skipped, keep the differences in the notes of the project and go to 3.2. If yes, name the known differences, ask whether to correct them, and go to 3.2.
3. Give for each step what is done, who does it, and what has to be heard to pass.
   1. Only if it was decided: choose other sounds for the named parts ([instruments](tone.md#choose-another-instrument)). Rhythm, melody, length and pan are settled by now; correct what is left. This comes before the mix, because a new sound needs new levels. At the end the user hears the whole song.
   2. Record the voice. When the song is a cover and the singer has the original, no scratch vocal is needed. Ask whether an instrument is to be recorded.
   3. Mix: level and space. Pan is only fine-tuned.
   4. Master. At the end the user hears the song with the voice and says whether it may be published.

Steps from the recording on have not been tried with this skill (not verified). The [linked documents](../SKILL.md#rebuild-a-reference-song-in-a-daw) hold background on them.
