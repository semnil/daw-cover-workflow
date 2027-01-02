# Finished files

Use this page to prepare a checked version for practice, recording or later work. A finished backing to publish goes through [Mix and master](master.md) first. For comparisons use [listening comparison](../SKILL.md#prepare-a-listening-comparison). Commands start in the folder of the skill. Read [Screen](screen.md) before screen work.

## Agree on what to hand over

Use any earlier decisions about the recipient, purpose, version and format. Settle any missing details before rendering. Use only the rows needed. For a provisional copy, state which decisions are open and what could change. A singer working in the same project may need no separate delivery.

| File | For |
|---|---|
| Backing alone | recording the voice, video |
| Guide alone, one per part | singers: play it together with the backing and change only its level |
| Backing with guide, one per part | singers: one file is enough to practise |
| Stems, MIDI | mix, video, later changes |

Prepare a shared file once for recipients who need the same version and format. Reuse the [completed checks](export.md#scope-of-a-check-run) where they still apply. Confirm the destination and permission for each recipient before sending anything. Leave any lyrics to the people involved. Never distribute reference recordings, separated audio or a project containing them.

A guide alone has the same length, start and form as the backing, and the same level as inside "backing with guide".

## Use the accepted sound itself

**Keep the exact sound the user accepts.** A new render can differ even with the same notes and settings. Choose the path below before listening. Retain the settings and audio for the approved version. For a real change keep the old version, prepare a new candidate and recheck the affected decisions. Confirm the shared origin, full tail, sample rate, precision, faders, pan, effects and output processing before the trial. Reuse an existing verified capture of the same version.

- **Processing on the combined output, shared effects or moving levels that separate files cannot capture:** render the whole through that processing before approval. Have the user hear that file and deliver the approved render. Check any separately rendered guide mixes in their own right. Do not claim that adding the separate tracks reproduces the mix. This path is not verified on screen.
- **Independent parts that add up to the mix:** use the steps below. Check that the sum reflects the signal path heard at approval. If it does not, use the whole render instead. `join_parts.py` needs 16-bit or 24-bit little-endian PCM or FLAC. Check any conversion on a copy before approval and retain the source. If floating-point precision is required, keep a suitable whole render and avoid a lower-precision sum.

For both `join_parts.py` and `finish_exports.py`, use stereo files at the [agreed rate](start.md#choose-the-project-sample-rate). The examples use the default of 48 kHz. For another rate, replace `48000` in each command with the agreed rate in Hz, for example `--rate 44100`. This checks the input files without converting them.

1. Before the user hears the whole song, settle the form of the finished file: type, start (shared origin at project bar 1, including pickups), end (after the last sound has died away), [level](mix.md#level-of-the-whole). A [fade at the end](daw.md#fade-the-whole-song) is in the DAW by then.
2. Keep the verified audio the user heard. If only live playback exists, [capture it](daw.md#bounce-one-track) once at the same settings and verify the file before relying on it. A changed render needs its own comparison.
3. For the final listening candidate, add the kept sounds and lower the sum by the dB of the output. This holds for bounced tracks that hold their fader and pan and not the level of the output; [find out](daw.md#bounce-one-track) what yours hold. When they lack fader or pan, keep the sound from an [export that holds them](daw.md#export-the-parts) instead. When they passed the output, leave out `--gain` and `--fade`. It works while the output has no effect. The parts can stay FLAC. The folder `out` has to exist.

   ```bash
   python3 scripts/join_parts.py out/backing-v01.wav parts/*.flac --rate 48000 --gain -6 --length 210 --fade 201.5+3
   ```

4. Compare the calculated fade and levels with the intended result. Have the user approve the resulting whole, then keep that file for this version.
5. Use `finish_exports.py` only for aligned files and guides without effects or moving volume. Supply `--gain` only for output level missing from the guides.

   ```bash
   python3 scripts/finish_exports.py v01 --backing out/backing-v01.wav --guide GUIDE-A=a.wav --guide GUIDE-B=b.wav --alone HARMONY=h.wav --rate 48000 --gain -6 --out out
   ```

**Use the accepted backing for recording.** If the singer needs separate parts, verify alignment and compare the result with the accepted backing. A small residual from `find_gains.py` alone cannot prove sample equality. Setting up the recording project is not verified.

`mix_parts.py` is for measuring. It keeps the common rate of the parts. If rates differ, its 32-bit measurement file uses 48 kHz. Check mismatches before delivery. The script does not stop when the sum is too loud. Do not use it for finished files.

## Add one more part later

Use addition only when the new part does not change processing elsewhere. Otherwise use the [whole render](#use-the-accepted-sound-itself) path and check the affected mix.

1. For listening, put the last backing and the new part on two rows of the DAW and set solo on **both**, otherwise the backing plays twice. Tell the user to leave the solo of the backing on and to switch only that of the new part, with the [click that leaves the other solos on](daw.md#switch-between-rows). Keep the fader of the backing at 0.0 and set the level with the new part alone. Keep the isolated part and the approved trial at this level for step 4. Capture once if only live playback exists.
2. Make a version with a new number. Leave the old one as it is. Use the [agreed rate](#use-the-accepted-sound-itself) of the backing in place of `48000`.

   ```bash
   python3 scripts/join_parts.py backing-v02.wav backing-v01.wav voice.wav@-90 --rate 48000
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

Make a combined practice mix only when requested. Choose the layout with the singers. For two or more guides, give `finish_exports.py` one left/right pair of gains in dB per `--guide`, in the same order. Exclude `--alone` from the pairs. For example, `--together 2.5 -7.5 -7.5 2.5` leans two guides apart. Without `--together` there is no combined file. Check each guide on both sides, in mono and in the mix. Keep individual practice files available.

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

After changing export methods, verify the actual start and level before removing offsets or gains from the check list.

When independent tracks reproduce the backing, check their sum. Apply the output gain only if it is missing from the tracks.

```bash
python3 scripts/mix_parts.py stems/bass.wav=-6 stems/kick.wav=-6 --out sum.wav
python3 scripts/band_levels.py backing.wav sum.wav --seconds 8 --at 16,48,80,128 --limit 1
```

With `--side`, single places can differ, because synths change their width with each export.

## Export the MIDI

[Export all notes](daw.md#export-the-notes) or reuse the current verified export. Compare the track inventory, notes and pitch bends with the approved sources first. Muting alone does not tell you what was exported. Resolve duplicates, old versions, extra tracks and mismatched notes before delivery. Preserve correct tracks and add only missing guides. With `--midi` and `--notes`, give `finish_exports.py` the export and all approved guides. Omit trailing `-vNUMBER` from the requested names. It requires matching guide notes and original bend points at the export's tick resolution. It preserves added steps along a straight bend of at most 0.3 beats, within 0.02 of a full bend. The general comparison below allows small timing differences, so resolve any discrepancy before using the delivery file. Check the assembled file against all sources, including untouched parts:

```bash
python3 scripts/same_midi.py song.mid guide.mid bass.mid drums.mid chords.mid --without HARMONY
```

It lists missing and extra tracks, other notes and other pitch bends. `--without` names tracks that were left out on purpose. When a name is in two files, the later one counts: put the version in use last.

## Check before you hand over

Check every requested file against its intended use, version, start, duration and format. Use the applicable rows in the [check list](export.md#write-a-check-list). Resolve required gaps before handover. Keep a record of what each person received.

1. Is the original in any of the files? In a song with parts that are similar to the original, use the [split check](export.md#what-goes-into-the-list).
2. For a straight sum of backing and guide, check that the parts give the combined file. For panned, processed or lossy versions, check alignment and content against the intended version instead. A sum check cannot identify the approved source files.

   ```bash
   python3 scripts/adds_up.py backing-guide-a.wav backing.wav guide-a.wav
   ```

3. Did a note of the guide get lost? `lost_notes.py`.
4. MIDI: `same_midi.py`.

**Do not subtract two exports of one project from each other.** With a synth in it, much is left over although both are right. Compare note by note (`lost_notes.py`, `same_as_trial.py`) or in bands. Drums made of samples can be subtracted.

## When there is a new version after the handover

Compare the new sound with what each recipient actually received. If their audio is unchanged, no replacement is needed. Otherwise review affected deliveries as follows.

1. List what was handed over: practice files, videos, the text at the place of the files, version numbers and links in messages.
2. Describe what changed, especially pitch or timing for the singer. Ask which affected items to replace. Keep the existing delivery until the user agrees.
3. Replace what the user decided to replace. Then see that the uploaded sound, the sound inside the video, the text at the place of the files and the messages are the combination that the user chose. Sound and video may have version numbers of their own: which sound a file holds counts, not whether the numbers are equal. Use `cmp` only for an unchanged file transfer. For a converted file, verify its content and timing separately. Where a video cannot get a new sound, upload it again and correct the links. When an old video stays, write into the text at the place of the files which sound is the right one.
4. Ask whether the old files may be deleted. Do not delete them before the new link has reached the person.

## Show the steps up to publishing

Tell the user which version is ready for which use. Keep approval of notes and timing, approval for recording and permission to publish separate. Reuse each answer while it applies.

1. Summarize the current backing and any known differences. [Ask whether to correct](../SKILL.md#ask-whether-to-correct-known-differences) those that the user has not decided yet. Use the [stage 5 decision](../SKILL.md#decide-on-stage-5) from the end of stage 4. Ask only if it is missing. A skipped comparison leaves the current sound in place.
2. Follow [Before recording](../SKILL.md#before-recording). Agree who records what, the files to use, how to align and return the recording, and whether a short test is needed. Early discussions of availability or range need not wait until this point.
3. [Mix and master in the DAW](master.md), for the song with the voice and for a backing that others get without one. If somebody else does it, pass on the chosen files and any intended differences. If a part no longer fits with the voice, return to it only as agreed. Have the user judge the finished sound before deciding whether to publish. Check the intended use and rights again before publication.

Recording a voice, mixing with it and publishing have not been tried with this skill (not verified). [Finishing a backing without a recorded voice](master.md) was tried in one DAW. The [linked documents](../SKILL.md#rebuild-a-reference-song-in-a-daw) hold background on them.
