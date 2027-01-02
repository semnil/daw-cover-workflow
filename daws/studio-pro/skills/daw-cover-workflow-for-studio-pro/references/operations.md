# Studio Pro: operations

The headings have the names and the order of [What the DAW has to do](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md), which tells what each operation is for. The operations with instruments and effects are in [instruments.md](instruments.md). **Read [screen.md](screen.md) before you touch anything.** How the commands are written is in [Scripts](../SKILL.md#scripts).

**The English labels come from the Studio Pro 8.2 manual.** Testing used the Japanese interface of version 8.2.2 on a Mac. Neither the labels nor the steps have been verified in the English interface. Where the manual gives no name, the instructions describe the location of the control. For the names on the Japanese screen, open the [table of names](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/names-and-limits.md#names-on-the-japanese-screen). For another language, open the [manual](https://fenderstudiopromanual.fender.com/en/) and put its code, such as `ja`, in the place of `en`.

Contents: [Where things are](#where-things-are) · Begin: [Set up](#set-up-a-project) · [Shift the start](#shift-the-start) · [Split](#split-a-song) · [Turn sound into notes](#turn-sound-into-notes) · [Put notes or sound in](#put-notes-or-sound-in) · [Save and go back](#save-and-go-back) · Listen: [Copy a track](#copy-a-track) · [Group tracks](#group-tracks) · [Switch between rows](#switch-between-rows) · [Mark passages for listening](#mark-passages-for-listening) · [Loop a range](#loop-a-range) · [Hide rows](#hide-rows) · Sound out: [Bounce one track](#bounce-one-track) · [Export the parts](#export-the-parts) · [Export the whole song](#export-the-whole-song) · [Export the notes](#export-the-notes) · Level: [Fader and pan](#set-fader-and-pan) · [Fade](#fade-the-whole-song) · [Transpose](#transpose-the-notes) · Clean up: [Remove unused sound](#remove-unused-sound) · [Tidy](#tidy-the-project) · [Template](#make-a-template)

## Where things are

A project is called a Session, a region is an Event (sound) or a Part (notes), and the output of the song is the channel `Main Out`.

| Place | What is there |
|---|---|
| `File` | `New Session`, `Save New Version`, `Restore Version`, `Save to New Folder`, `Save as Template`, `Convert To` |
| `Edit` | `History` (list of undo steps), moving the selection to the playhead (command and L) |
| `Track` | `Add Tracks`, `Duplicate`, `Duplicate (Complete)`, `Pack Folder`, giving the names of the tracks to their channels |
| `Event` | `Bounce Selection`, `Bounce to New Track`, `Merge Events`, `Explode Pitches to Tracks`, cutting the start at the playhead, mute of an event |
| `Audio` | `Separate Stems`, `Extract Note`, `Extract Drum`, `Detect Chords`, `Extract to Chord Track` |
| `Session` | importing a file, `Export Mixdown`, `Export Stems`, `Session Setup`, `Remove Unused Files`, `Copy External Files` |
| `Transport` | going to a time, the loop |
| Preferences | `Locations`: where your settings and templates are. `Advanced`, then the console: behaviour of solo |
| Inspector (F4), left | `Tempo`, `Delay`, `Transpose`, `Follow Global Transpose` |
| Console (F3), below | fader, pan and effects (`Inserts`) of every channel |
| Browser (F5), right | tabs for instruments, effects, files and the `Pool` (all sounds of the session) |

- `M` below the name of a track is mute, `S` is solo. A track and its channel are two things with two names: see [Copy a track](#copy-a-track).
- A part or event has a mute of its own (shift and M), besides `M` of the track.

## Set up a project

First [check the user's chosen project folder](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-folder). Before creating a project, follow the [common sample rate decision](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate). For the source and sharing limits, see [Begin a song](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#set-up).

1. In `New Session`, [check the folder](screen.md#codex-on-a-mac) against the agreed path, including the session name. **Read every field, also those further down:** folder, tempo and others can hold the values of the last session. Set name, folder, the agreed `Sample Rate`, `Resolution` (24 bits), tempo, time signature and key signature.
2. **Switch off `Stretch Audio Files to Session Tempo`.** Otherwise an imported file that names its tempo is stretched. If the lower fields are out of sight, use an empty session at the agreed location. Check the rate, resolution and stretch switch in `Session Setup` and the tempo and time signature in the transport bar. Read the tempo again after leaving the field.
3. Verify the folder containing the saved `.song` file and the rate in `Session Setup`. If a reference is needed, [import the verified working file](#a-sound), or a separate copy of the source if conversion is still due. Stop on any unexpected conversion prompt. Set `Tempo` to `Don't Follow` in the inspector of the reference track.
4. The audio device is in the preferences, under `Audio Setup`. The inputs and outputs of the session are in `Session Setup`, `Audio I/O Setup` (stated in the manual).
5. If conversion was approved and is still needed, [use the DAW for conversion](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#use-the-daw-for-conversion). Check the file created on import first. If it already matches the target, skip a second conversion. Otherwise check whether `Convert Files` in the `Pool` can safely convert the copy to the session rate (not verified). Use it when supported.
6. Identify the file the session uses and [verify the working file](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#verify-the-working-file) before analysis or separation. How many bits the copy of a compressed file has is not verified: [import a 24-bit WAV copy](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#keep-24-bits) and measure the file in `Media`.

A session is a folder. It holds the `.song` file, `Media` (imported sound), `Samples` (sound inside samplers), `Bounces`, `Stems`, `Mixdown` and `History` (earlier versions).

### Analyse the tempo

This is the side of the DAW in [Measure the tempo in two ways](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#measure-the-tempo-in-two-ways). The steps come from the manual and are not verified. Use a separate session for it.

1. Right-click the original and choose `Detect Tempo`. Then `Extract to Tempo Track` writes the changes of tempo into the tempo track.
2. Read the result there, or export the notes as a MIDI file and read its tempo. Check the metre and the last bars yourself.

## Shift the start

- **By positioning:** locate the shared origin and the downbeat separately in `Transport`. Preserve the earliest pickup. Only for confirmed empty lead-in, select one event at a time and trim silence at the origin. With several events the trim item is grey. Set the playhead to project bar 1, select only events starting at the same origin and move them to the playhead (command and L). Preserve offsets for later events. If the origin precedes the file, place it later by the difference (not verified). Check the pickup, beat and end. Moving and trimming have separate undo steps.
- **By `Delay`:** the inspector of a track has `Delay` in milliseconds, and a negative number plays it earlier (not verified, and so is whether an export holds it).

Record the offset for each file on disk separately for `@` and `--bar1`. An event trim does not change the file.

## Split a song

Check the [agreed rate and working file](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate) before splitting.

1. Select the event for the verified working file and choose `Separate Stems`. It needs an extension that is installed separately. The available types include vocals, drums, bass, guitar, piano and other. Request only missing stems where selectable (selection combinations not verified). If the set is fixed, split once and reuse the outputs. The computing is done on this computer.
2. The stems arrive in a folder track under the original, and the event of the original is muted. Check that the resulting files cover the needed parts and time range. Their sum is not exactly the original, so keep the original. For the draft, [check the track and event mutes separately](#switch-between-rows).
3. **Do not use the items named after Moises.** They send the sound to a server. The licence agreement says so in section 9.3 ([sources](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/sources.md#s001)).
4. Single drums, in the same pass or out of the drum stem: no such function was found. So [the kit pieces of the first pass](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#split-a-song) are not available here. Use another local tool only for required detail still missing.
5. Words at the end of a line, sung softly, can be missing in the stem of the voice. [Measure the gaps](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/melody.md#measure-gaps-in-the-separated-voice) before you trust it.

For production, follow the [playable draft steps](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#from-stems-to-a-playable-draft) and continue with [Turn sound into notes](#turn-sound-into-notes) for the requested stems.

## Turn sound into notes

- **Voice and bass:** select the stem and choose `Extract Note`. A new track with a simple sound holds the notes. Check the starts apart from the pitch: a note with the right pitch can begin more than a tenth of a second late. In a voice, notes are missing and some have the wrong name; in a bass, some are an octave off. Count first ([when to use it](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#start-with-the-converter-of-the-daw)).
- **Repeated guide lines:** follow the [common comparison](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/melody.md#compare-repeated-sections-of-the-guide) before saving. Read the section starts in the arrangement and the absolute transport time of each occurrence. Include the pickup. Check the [media offset and track delay](#shift-the-start) and [transposition](#transpose-the-notes). Align the [current MIDI export](#export-the-notes), [isolated guide channel](#export-the-parts), separated voice and original to that timeline. Check a missing note against the actual guide audio and an extra start against the vocal attack. Recheck changed and unchanged phrases after edits. The full comparison is not verified on screen.
- **Drums:** select the drum stem and choose `Extract Drum`. All kit pieces are in one track, which plays a drum kit that came with Studio Pro. There are too many notes, and the low part of a snare is written as a kick. Picking by strength does not remove those: correct them with [Drums](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/drums.md). One hit can also give two notes, such as a hi-hat and a snare. `Explode Pitches to Tracks` makes one track for each pitch and keeps these extra notes: take them out first.
- **Chords:** `Detect Chords`, then `Extract to Chord Track`. It writes names, one after the other. Which notes sound has to be measured ([Chords](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/chords.md)).
- **Mixed or overlapping stems:** [Trace each chord across stems](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/chords.md#trace-a-chord-across-stems) before assigning different sounds. For a rewrite, [verify the opening and a second passage](#verify-a-chord-rewrite). If independent control is needed, [split the part and check the outputs](#split-a-mixed-part).

For the [playable draft](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#from-stems-to-a-playable-draft), check the instrument below each track name. Reuse a suitable instrument from `Extract Note` or `Extract Drum`. For an unassigned track, choose an existing instrument or [add one](instruments.md#change-an-instrument). Verify the assignment on the intended track. [Check every note in the instrument output](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/export.md#check-every-midi-note-against-audio). Correct [timing and overlaps](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#check-note-timing-and-overlaps), [set up the draft](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening) and [mark passages for listening](#mark-passages-for-listening) before you [save and verify the session](#save-and-go-back).

### Verify guide edits

Follow the [whole guide check](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/melody.md#check-the-guide-across-the-whole-song), including sections without repeats. The full procedure is not verified on screen.

1. Before replacing a guide event, [preserve the session](#save-and-go-back), cursor and current full MIDI export. Verify the target track and song origin. After [import](#a-midi-file), check the event origin, instrument, mute, record enable and monitoring. Check that the old event cannot double the new one.
2. [Export the full session as MIDI](#export-the-notes) with `Convert To` once per changed set of MIDI tracks. Use the same full MIDI export for all edits in this state. Compare all untouched tracks with the previous export, including hidden and muted tracks. Check changed notes against the intended edits and verify that other guide notes stayed in place.
3. In [`Export Stems`](#export-the-parts) include the isolated guide and other required `Channels` in the same batch. Verify every guide note in the current render, including added low notes. Check the [stereo performance](#export-the-whole-song) through `Main Out` with references muted. Use the shared [listening setup](#switch-between-rows) and [saved session check](#save-and-go-back) for this revision, then restore the cursor.

## Put notes or sound in

### A MIDI file

**As a new session:** confirm the [project sample rate](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate) first, then open the MIDI file from `File`. Decline the General MIDI instruments if you will assign your own: the tracks then have none. Count the tracks, save in the [chosen folder](#set-up-a-project) and verify the saved path. Check that the session uses the agreed rate before adding audio. Continue at step 4.

**Into an existing session:** use the browser. Dragging from it is not verified with Codex.

1. Open the tab for files in the browser and find the file.
2. Drag it to the empty space below the last track, to the line of bar 1. Let go when the small display shows `1.01.01.00`. Each track of the file becomes a track with its name.
3. Dropped on a track that is there already, the notes go into that track.
4. The new tracks have no instrument. Choose one that is in the session below the name of the track, or [add a new one](instruments.md#change-an-instrument). Immediately [map each role to its track and channel](#copy-a-track) before exporting by name. Check the reference vocal and guide have distinct names.
5. **Tracks made in this way do not follow the transposition of the song.** See [Transpose the notes](#transpose-the-notes).
6. Read the bar in which the parts begin, and the tempo of the session (whether a MIDI file changes it is not verified). After the import batch, [export the notes](#export-the-notes) once. Compare changed notes with their sources and untouched tracks with the previous export. Reuse this export for the guide, chord and mixed-part checks. `general` is the [folder of the general skill](../SKILL.md#scripts):

   ```bash
   general="FOLDER OF THE GENERAL SKILL"
   python3 "$general/scripts/same_midi.py" exported.mid mine.mid
   ```

**Do not import a MIDI file with several tracks through the menu `Session`.** Only the first track of the file arrives, on the selected track at the playhead. Check which tracks are new: the old ones can make the number look right. When the file is grey, let the file window show all documents, or enter the path of the file there.

### A sound

1. Drag the file from the browser to the empty space below the last track. It makes a new audio track. Several files at once make several tracks.
2. **It lies where you let go, not at bar 1.** Set the playhead to bar 1, select the event, and move it to the playhead (command and L).
3. **Do not import a sound through the menu while an audio track is selected.** The new event lies on top of the one that is there, and no message appears. Undo it. When the session has only tracks of notes, each file gets a new audio track at the playhead: check the starts and the names.
4. Studio Pro does not ask about the tempo of the sound. It shows a guess in red in the inspector, which changes nothing while `Tempo` of the track is `Don't Follow` (stated in the manual).
5. Is it copied? The preferences have a choice for external files under `Locations`, in the part for your own data. When it is set to copy always, saving puts the file into `Media`. Otherwise it is only linked: copy it with `Copy External Files` in the menu of the `Pool` before you delete the file outside.

## Save and go back

- Save before every larger change. The time of the `.song` file tells whether it was saved. Autosave runs every few minutes, but not while the song plays, and puts its versions into `History`. A right click on the session in the list of recent files shows them.
- `Save New Version` keeps the present state under a name, and `Restore Version` brings one back (not verified). **All versions share the same sound files:** they do not bring back a deleted sound.
- **For a full copy,** first choose `Copy External Files`: a sound that is only linked lies outside the folder. Then save, close the session and copy its folder. Open the copy once and see that no sound is missing. Whether it reads its own sound files or still those of the first folder is not verified.
- With `Save to New Folder` you go on in the copy. [Check the destination](#set-up-a-project) before saving and verify the path afterwards. It opens with its tracks and effects. Keep the original until you have checked that every sound is in the copy. Saving under another name alone does not collect the audio ([saving options](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/names-and-limits.md#ways-of-going-back)).
- `History` lists the steps since the session was opened, and closing the session clears it. Faders and mutes in the console are in it only while `Enable Undo` is on in the preferences, `Advanced`, then the console (stated in the manual). [Hiding](#hide-rows) has a list of its own.
- Closing asks whether to save changes. Quit with the item in the menu of the app, and see that it has ended: `pgrep -lf "Studio Pro 8.app/Contents/MacOS"`, or the list of running apps in [Codex](screen.md#codex-on-a-mac).

## Copy a track

- **With its notes:** `Duplicate (Complete)`. The copy has the instrument, the effects and all other settings of the track, and its name ends in a number.
- **Without notes:** `Duplicate`. **The copy of an instrument track then plays through the instrument of the first one** (stated in the manual; not verified). For another sound, make a complete copy and change the instrument there.
- **Name it:** double-click the name, type, press Return.
- **Check the name of the channel too.** An audio track passes a new name on to its channel. The channel of an instrument can keep the name of the instrument, such as `Impact St 1`. One of the two lists of [`Export Stems`](#export-the-parts) uses it. Select the track and choose the item of `Track` that gives the name to the channel. It works on the selected track only.
- **Move it:** drag the head of the track. **Delete it:** select it, read its name, then remove it with the item in `Track`.

### Verify a chord rewrite

Use the [common test for extending a rewrite](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/chords.md#test-a-rewrite-before-extending-it). The full procedure is not verified on screen.

1. [Save a backup](#save-and-go-back) and keep a verified [MIDI export of all tracks](#export-the-notes) before editing. Trace each channel to its actual instrument instance and program. Check how the instrument's release setting shapes the end of each note. Check its reverb mix and any shared returns. Only for a suspected repeat, test separate note lengths in one program against a delay from the first attack alone. Keep only one trial active at a time.
2. For each trial, export the affected [`Channels`](#export-the-parts) individually and the [`Main Out` mix](#export-the-whole-song) separately with `Adjust Loudness` off. Use a fresh prefix. Mute old versions and references and clear solos before exporting. Align every track and export to the same song origin, preserving offsets and leading rests. Verify the range, frame counts and complete tails. Re-export a cut or missing part. On comparison copies only, pad shorter complete files at the end with silence through the longest file including the reference. Apply the common criteria to the attacks and gaps in both passages before extending the edit. Preserve correct passages and keep the edit local without an independent test.
3. [Import each replacement](#a-midi-file) once at the same origin. Check for duplicate events and old parts still playing. Use the [full MIDI export](#export-the-notes) from this import batch. Compare the edited notes with the intended replacements, the opening trial passage with the checked trial and unchanged tracks and passages with the earlier export. Check the channels and mix through the end, reusing verified files for this revision and range. Test the [original solo switch](#switch-between-rows) and restore playback, record enable and monitoring. Use the shared [save and verification](#save-and-go-back) for this revision.

### Split a mixed part

For a [mixed stem](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/chords.md#check-extra-notes-in-a-mixed-stem), work on a saved copy. The full procedure is not verified on screen.

Before duplicating anything, [export the MIDI](#export-the-notes) across all related tracks or reuse a verified export. Trace each attack to the instrument, patch and actual output. Check the individual [`Channels`](#export-the-parts) and the [`Main Out` mix](#export-the-whole-song) against the original, the related stems and their sum. Include the decay of the entire chord, the repeat, the gap and the next attack. A match in level and pan can hide a timing or tone change. Compare a fresh strike on the same patch with a delay driven by the first strike. Check that the two trials cannot play together. If different note lengths alone led to different patches, test one patch first. Proceed with a split only when the source supports it.

1. Use `Duplicate (Complete)` for a suitable instrument track. Verify an independent instrument and output channel for each part before changing either sound. Check track and channel names, record enable and monitoring. Before importing replacements, clear copied events only on the new track if permitted. Otherwise start with an empty track and [assign a separate instrument](instruments.md#change-an-instrument). Keep the original version intact.
2. Put both parts at the same [song origin](#put-notes-or-sound-in). Inspect overlapping events and verify no previous event still plays underneath. Check each transferred note sounds once on its intended instrument. Check both tracks together before adjusting the sound.
3. Use the [full MIDI export](#export-the-notes) for this revision. Repeat it only for changed MIDI or track mapping. Check the track, count, pitch, start, end and velocity against the intended transfers and omissions. Use `same_midi.py` with the revised source MIDI where available. Account for muted tracks in the export and inspect edits finer than the script's tolerance separately.
4. Reuse matching channel and mix renders. For missing or changed outputs, use a fresh prefix per revision. Mute references and old versions. In [`Export Stems`](#export-the-parts), select both new `Channels` explicitly. Check the files against the intended outputs. Exclude `Main Out` from the sum of parts. With both parts in the full performance and solos cleared, [export the actual stereo mix](#export-the-whole-song) from `Main Out` separately with `Adjust Loudness` off. Use the same range including the tails.
5. [Compare the revisions](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/chords.md#compare-revisions-at-the-same-positions) using the separate channels, the pair and the actual mix. Share the final checks for this revision. Check the [listening level and switch](#switch-between-rows), remeasure at the saved settings and [verify the saved session](#save-and-go-back).

## Group tracks

For the [draft](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening), [check the guide name and its channel](#copy-a-track) against the mapping made on assignment. Keep the original full mix visible on its own track outside the folder from `Separate Stems` and any performance folder. Use `Pack Folder` for the stems if needed, leaving the routing unchanged. Check the folder and child mutes before you [hide the stems](#hide-rows) or close their folder.

- Select the tracks and choose `Pack Folder`. The folder has no output of its own at first, so the sound does not change its way. Leave it like that: only choosing a bus on the folder changes it.
- `S` and `M` of the folder act on all tracks inside.
- **There is no item that takes a folder apart.** Open it, select a track outside first and then only the one that you want, and drag its head above the folder. While the folder is selected too, the whole folder moves.
- **For the [mix](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/master.md#use-one-project-for-the-voice-and-the-backing)** the folder needs a bus: choose one on the folder, and its tracks go through it. One fader and one effect then act on all of them (not verified).
- The other way of grouping, with `Edit Groups`, ties the tracks together for editing. It is not needed here.

## Switch between rows

**For the [draft](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening) before listening:** start with no `S` active and use the original track's `M` for the track mute. Keep the generated backing and guide enabled. The full sequence is not verified on screen.

1. Stop and record the `Main Out` level, loop and export settings. If you can silence monitoring downstream, leave the fader in place and measure during the switches below. Otherwise lower the fader fully for the silent switch test only. Muting this output clears solos. Check for an event mute after [separation](#split-a-song). With the track still muted, select just the muted original event and use Shift+M only if its mute needs clearing. Verify the result. Check parent folders, hidden rows, `Dim Solo`, other solo settings and effect returns.
2. Play a passage with the performance active and monitoring silent. Click `S` on the original track only. Verify the full mix alone reaches the output. Click that same `S` again. Check that the original track mute returns, the performance resumes and the guide keeps its previous state. Avoid selecting another row during solo if `Solo Follows Selection` is enabled.
3. Follow the [switch checks](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md#switch-between-rows) for both guide states and any leakage. Click `M` on the guide track once to mute it and again to restore it. The folder's `M` affects other tracks.
4. With playback stopped, restore the output fader if lowered. For the [playback level check](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/mix.md#match-playback-loudness), use the integrated LUFS and true peak readings from each pass at normal output level. Never measure with `Main Out` pulled down for the silent test.
5. If that measurement is unavailable, use [`Export Mixdown`](#export-the-whole-song) on `Main Out` with `Between Loop` at the same locators and `Adjust Loudness` off. Keep playback stopped and check the active tracks before each local export. Verify that each file contains only the intended version at playback level.
6. If safe, adjust the [original track fader](#set-fader-and-pan) and read it back. Otherwise follow the common fallback. Leave the performance and `Main Out` unchanged. Repeat the switch checks with monitoring silent, measure the residual difference and both peaks, and verify the return. Stop, confirm all `S` buttons are off, the original's `M` is back on and the backing and guide are enabled. Restore the output fader, loop, export settings and monitoring. Give the user only the controls verified on this session.

**For later comparisons:** what becomes a row, what to check and what to write for the user is in [Prepare a listening comparison](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#prepare-a-listening-comparison).

| Action | Effect |
|---|---|
| Click `S` | adds this row to those that play. For a guide over the song, or together with the original voice |
| Option and click `S` | only this row plays. For changing between rows, also between the original voice and the guide |
| Command and click `S` | takes off all solos. In the console, the same click again brings them back |
| Up and down arrow | moves the solo to the next row, also while the song plays. Only with `Solo Follows Selection`, see below |

- **How to see it.** The row that plays has a filled `S`. While a solo is on, `M` of all other rows is red. It goes off with the solo, so do not press it.
- A muted row plays as soon as it gets `S`, and is muted again afterwards.
- `S` of a [folder](#group-tracks) plays all rows in it.
- **Test candidate rows and the guide alone** with monitoring silenced downstream as [above](#switch-between-rows). **Do not mute `Main Out`: that takes every solo off.** If necessary record and lower the fader for switching only. Stop and restore it before measuring normal output. Check the intended channels and restore monitoring and solos.
- `Dim Solo` in the options of the console only lowers the other rows. See that it is off.
- Sounds that come through an effect channel go on playing during solo (stated in the manual; not verified).

**The arrow keys** are the easiest way for the user: set `S` on the first row, start, and press up and down. The switch is in the preferences, `Advanced`, then the console: `Solo Follows Selection`. It is off at first, moves a solo only when one is on, and belongs to the program, not to the session. Ask before you change it, and offer to put it back.

**Afterwards,** clear all solos and check that `Main Out` has its level back. Mute the reference and unused rows with `M`. Restore the loop and track visibility. Check that the chosen sound plays and the other versions stay muted. Keep the unused rows until the user approves their removal under the [cleanup rules](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small).

## Mark passages for listening

Use a separate `Marker Track` for the [remaining candidates](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#identify-passages-to-revisit). [Marker controls](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/names-and-limits.md#listening-markers) are described in the manual. This procedure is not verified on screen.

1. Stop playback. Record the existing markers and their timebases, including the session Start and End positions. Note the playhead, loop state and range, and export range. Keep the review track visible outside the stem folder.
2. Select the matching review track or use `Track` → `Add Marker Track` if a new one is needed. Check the track and its timebase before adding anything. Use the musical note for bars and beats or the clock for absolute time on a new track. Leave existing timebases alone.
3. Open the Inspector with F4. Check that its list belongs to the review track. Move the cursor to each unmarked position and use the plus button in the Inspector to enter the label. If the position is occupied, the button may add nothing. Reuse a matching entry or use a separate review track for the updated list. Never shift the position to force insertion. Leave stopping at markers off for new entries.
4. [Save](#save-and-go-back) the draft with markers, visibility, switch and levels together in one presentation save. After saving, check the review list and click to the left of the name of each marker to verify the cursor position. Recheck the original markers, Start and End, loop and export settings. Restore the cursor and tell the user which track to select and where to click.

## Loop a range

- Select the parts or events of these bars. In `Transport`, set the loop to the selection and switch the loop on. A bar above the tracks shows the range. The button `Loop` in the transport bar, or the key /, switches it on and off.
- Press P to set the left and right boundaries to the selection. P does not switch the loop on: look at the button before you press /. Drawing at the upper edge of the ruler is not verified.
- **An export can take the loop as its range** ([below](#export-the-whole-song)).

## Hide rows

- Open the track list. The round button before a name hides the track. It goes from the console too while `Link visibility of Track List and Console` is on in the options of the console.
- **Hiding does not silence a track.** Mute it for playback. Even a muted track can remain in [exported MIDI](#export-the-notes).
- The button with three dots at its lower edge has `Show All Tracks`, `Show Selected Tracks`, `Show Soloed Tracks` and `Hide Empty Tracks`. These changes are not in the normal undo list but have their own: `Undo Visibility Change`.

## Bounce one track

Select the part and choose `Bounce Selection` (command and B). What is in the sound depends on what you selected:

| | Part (notes) | Event (sound) |
|---|---|---|
| Where it goes | a new track below, at 0 dB without effects. The part is muted | takes the place of the event in the same track |
| Fader and pan of the track | in it | not in it |
| Effects of the track | in it | not in it |
| Level of `Main Out` | not in it | not in it |
| Sound of a send | not verified | not verified |
| Begins | where the part begins: needs `@` when that is not bar 1 | where the event begins |
| Ends | where the part ends: **the end of an echo is cut off** | at the end of a bar |

- The file is in `Bounces` and has 32 bits (float). A bounced part has the name of the track. A bounced event has the name of the event, even when the track is called something else, and gets `(2)` when that name is there already.
- To keep the end of an echo, make the part longer before you bounce, or [export the track](#export-the-parts) with `Auto Tail`. Before the trial, check the captured effects, gain, pan, format and entire tail. For a compatible sum use verified 24-bit `Channels` exports if sufficient. If float precision or shared processing matters, retain an appropriate whole render. Keep the accepted file.
- `Bounce to New Track` puts the effects into a bounced event as well. See whether the first event is muted before you play both tracks.
- When the bounce made a new track, mute it with `M` to go back. If the original part was muted by the bounce, unmute it (shift and M). Check that only the intended part plays. Follow the [cleanup rules](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small) before removing the track or [its file](#remove-unused-sound).

## Export the parts

`Export Stems` writes one file for each ticked row. It offers two lists, with different contents. **A track of notes without an instrument gives no file, even when it is ticked:** compare the files with your list.

| | `Tracks` | `Channels` |
|---|---|---|
| Name of the file | your prefix, ` - `, and the name of the track | the same with the name of the channel |
| Fader, pan and effects | in it | in it |
| **Level of `Main Out`** | **in it** | **not in it** |
| Fade on `Main Out` | in it | not in it (inference) |

- **For the checks and the calculated sum, take `Channels`.** With no output effects, give the steady level of `Main Out` to `join_parts.py` with `--gain`. Check the [fade](#fade-the-whole-song) separately. With `Tracks`, leave out both `--gain` and `--fade`.
- Verify the [track and channel names](#copy-a-track) set at assignment before selecting rows.
- All files of one export begin at the same moment, which is bar 1 when the first event is there. Check the level against the chosen list and the [length against the range](#export-the-whole-song).
- The button for the active ones leaves out muted tracks. A track of which only the part is muted stays ticked, and gives silence.

| Field | Choose | Watch out |
|---|---|---|
| Format | Wave, 24 bits, the rate of the session | the first value can be 16 bits |
| `Export Range` | `Session Content` | see [Export the whole song](#export-the-whole-song) |
| `Auto Tail` | on | off at first: the end of an echo is cut off. With it, each file has its own length |
| Publishing | nothing | the other choices send the files away |

Use a new folder or a fresh prefix. An existing name can give the new file a `(2)` suffix, which the script will not count under the old name. Start this script in the background before pressing the export button.

```bash
general="FOLDER OF THE GENERAL SKILL"
python3 "$general/scripts/wait_exports.py" song/Stems "v01 - bass" "v01 - chord"
```

## Export the whole song

`Export Mixdown` (command and E).

| Field | Choose | Watch out |
|---|---|---|
| Format | Wave, 24 bits, the rate of the session | |
| `Export Range` | `Session Content`, or `Between Session Start/End Marker` for files of the same length | **it can still be at `Between Loop` from another session,** with a length of 0. Read the length |
| `Auto Tail` | on | only with `Session Content` |
| `Adjust Loudness` | off | |
| Publishing | nothing | |

- `Session Content` ends with the last event. With `Between Session Start/End Marker`, put the end marker a bar after the last sound has died away (not verified).
- Whether `Session Content` begins at bar 1 when the first sound comes later is not verified. [The silent event at bar 1](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md#put-notes-or-sound-in) of the tracks with notes makes it unimportant. Without it, compare the length of the file with the length that you expect.
- When a message about clipping appears, the file is damaged at its loudest places. Let it be deleted, lower the level, and export again.
- **A file can be a few frames shorter than its range,** also when the window shows the full length. Count the frames when files must line up exactly. For a fixed range without a tail, there should be the seconds times the export rate in Hz. For a WAV with `time_base` equal to 1 divided by `sample_rate`, `duration_ts` is the frame count. Write the name of your file for `mix.wav`.

  ```bash
  ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate,time_base,duration_ts -of default=noprint_wrappers=1 "mix.wav"
  ```

- Finder can come to the front afterwards.

## Export the notes

- **All:** `File` → `Convert To`, then the MIDI file. Tempo and the names of the tracks are in it, and the notes keep place, pitch and strength.
- **Some:** right-click the parts and choose `Export Selection`, then the standard MIDI file (not verified).
- **Hidden and muted tracks are in the file of `Convert To` as well.** The global transposition is not: the file keeps the written pitches. A note that you move in the piano roll is moved in the file too. Compare the file with `same_midi.py`, and check the [pitch that sounds](#transpose-the-notes) in the exported sound.

## Set fader and pan

- **Fader:** double-click the number, check for a cursor, type and press Return. Read the number again after you left the field: it can still be the old one. The top of the fader is +10 dB.
- **Pan:** press or drag on the line of the panner. It shows `<C>` in the middle, then `L` or `R` with a number up to 100. A double click on that number did not open it. A double click on the panner opens a larger one, and a number can be entered (stated in the manual).
- **A stereo channel at R56 plays the left side about 7 dB softer and the right side as before.** Nothing moves over from the other side: a sound that is only on the left is silent at the right end. `mix_parts.py` of the general skill calculates another knob, so give it both sides as `=LEFT/RIGHT` in dB. The formula is close. Measure the file when the level has to be exact.

  | Knob | Approximate change on the side turned away from |
  |---|---|
  | n of 100 | `20 × log10(1 − n ÷ 100)` dB |
  | R25 | −2.5 dB on the left |
  | R50 | −6.0 dB on the left |
  | R56 | −7.1 dB on the left |

  With the fader at −3 dB and R50, that is `=-9/-3`.
- That is `Balance`, the kind that a channel has at first. A right click on the panner offers `Dual` (not verified) and `Binaural`. The formula above applies only to `Balance`. A mono sound in the middle is about 3 dB softer on each side than in its file.
- The level of the whole is the fader of `Main Out`.

### Trace left-right movement

Follow the [movement and width checks](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/mix.md#check-left-right-movement). The full procedure is not verified on screen.

1. Compare the stereo instrument channel from [`Channels`](#export-the-parts) and the mix from [`Main Out`](#export-the-whole-song) with the original and stem at the same transport positions. Record the level on each side at reversals.
2. Check track and channel pan, automation, MIDI pan events, instrument modulation, `Inserts` and returns separately. Neither `<C>` nor the absence of MIDI pan rules out movement.
3. For each suspected cause on a copy, change one control, export the affected outputs under fresh names, restore the control and render again. Compare the direction and cycle in both outputs with the baseline. Leave the cause open if the change cannot be reproduced. Use steps 4 and 5 as this test for built-in pan.
4. For `Presence`, inspect `FX B` → `Pan` even with the channel centered and no modulation assignments. Record whether it is enabled, `Sync`, the cycle set by `Speed` and the current `Depth`. If pan is disabled, skip its adjustment and check the other causes. Leave the chorus alone. If the upper left display reads Chorus Lfo Width, reselect the depth knob in the pan section.
5. If the instrument serves other parts, [make a complete copy](#copy-a-track) in the test session, mute the original part and verify the independent instance and unchanged baseline. Select the pan depth knob once and close the instrument editor. Check the instance and pan depth parameter in the upper left display before double-clicking the value. Reduce the depth alone, confirm the percentage, read it back and export the channel and mix. Keep sync and speed unchanged. After the restoration check in step 3, reapply the reduced depth only if the trial confirms the cause and improves the movement.
6. Compensate only if the reduced depth makes the sound too narrow. Note the previous mode, pan and width on the affected stereo channel. Right-click its panner and select `Binaural` for that channel only. Leave the default for new channels alone. Double-click the pan bar, then the width value. Increase the width with the center fixed, confirm both values in the inspector and export both outputs. If the swing grows, retune depth separately and measure again.
7. For a successful trial, [save a version](#save-and-go-back) and repeat the [same comparisons](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/mix.md#check-left-right-movement) after saving. Export fresh `Channels` and `Main Out` files through the tail. Use the same windows selected before adjustment. If the change fails, restore the previous settings and verify the saved version. Restore the listening setup.

## Fade the whole song

1. Write the shape down first: the dB at the start, at the end and at three or four places between.
2. In the console, right-click the fader of `Main Out` and choose the item that edits the automation of its volume. If the menu stays open, check the highlighted command before using the arrows and Return. A row for `Main Out` appears below the tracks, with a line.
3. Click on the line to set a point. Right-click the point and type its dB.
4. Between two points the level falls in a straight line in dB. For a bend, set points between, or drag the handle in the middle of the line (stated in the manual).
5. Play the end and compare with your table.

The fade is in an export of the whole song and in `Tracks` of `Export Stems`. `Channels` does not have it (inference from the level of `Main Out`): measure the files before you add a fade by calculation, and never apply both. `--fade` of `join_parts.py` only fades to silence at the end. It cannot make a line that stops earlier, such as at −12 dB. The points stay on their bars when the tempo changes.

## Transpose the notes

For [missing notes after a key change](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/export.md#check-every-midi-note-against-audio), compare the track inspector, `Follow Global Transpose` and the transport value with the pitch actually heard. Check which keys still trigger the intended drums.

1. In the inspector of every track of notes except the drums, switch `Follow Global Transpose` on. **It is off on tracks that came from a MIDI file,** also when the file was opened as a session: nothing would move, and no message appears. If the inspector is closed, open it with F4. If the track controls are collapsed, double-click the divider to expand them. See that it is off on the drums, on the original and on its stems.
2. Set `Transpose` in the transport bar, from −12 to +12 semitones. Scroll over the number.
3. [Export the parts](#export-the-parts) and [measure](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/key.md#measure-the-change): the drums stay, everything else moves by the same amount.

For one track, there is `Transpose` in the inspector (not verified).

## Remove unused sound

A deleted track leaves its sound in the `Pool` and on the disk.

1. Decide what may go ([rule](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small)). Make a [full copy](#save-and-go-back): older versions in `History` use the same files (inference). Verify the copy and its location before removal.
2. Delete the event, then the track, and save.
3. Choose `Remove Unused Files` in `Session` or in the menu of the `Pool`. Its window lists only the files that nothing uses, with their folders, and can cut off the names at the right.
4. **The files stay on the disk unless you tick the box that deletes them for good.** It is off at first. Treat the deletion as final. Leave the box off when you cannot read every name, or when a file lies outside the folder of the session. Delete from disk only with separate explicit permission for the verified unused files. Stop if any name, path or use is uncertain.
5. Verify the intended result on disk, including all files meant to stay. Check that the session opens without missing files.

**A delete with a file selected in the browser means the file, not the notes.** A window asks whether to delete it from the disk. Answer no, press the part on the track, and try again.

## Tidy the project

When to offer it is in [What the DAW has to do](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md#tidy-the-project). The single steps were tried, but not one after the other on a whole song.

1. Save, make a [full copy](#save-and-go-back), verify the copy and its location, and take screenshots of the console with all channels that stay.
2. List the tracks to keep. Check the exact targets. Remove only the approved events and tracks once and save. Continue at step 3 of [Remove unused sound](#remove-unused-sound). Keep files on disk unless their deletion is separately approved.
3. Put the same kind of instrument together and [pack it into a folder](#group-tracks).
4. Keep the verified [track and channel names](#copy-a-track). Apply requested colours and icons. Icons have to be switched on in the options of the arrange window first (colours and icons are not verified).
5. Mute the tracks to hide, then [hide them](#hide-rows).
6. Save the arrangement, compare it with the screenshots and check routing and state. Re-export only the affected audio and compare with the accepted sound (`same_as_trial.py` of the general skill).

## Make a template

`Save as Template` keeps the session as it is at that moment. **Everything comes along:** instruments, effects, notes, sounds, levels, hidden tracks and the fade. Empty a copy first, never the song.

1. Save the song and close it. Open a [full copy](#save-and-go-back), and see its name in the title.
2. Show all tracks. Select all events and delete them, with the row of `Main Out`. Take out instruments and effects, set all faders to 0 and all pans to the middle, and take words of the old song out of the names. Choose `Remove Unused Files` **with the box for deleting off:** the copy may still read the sound files of the song. (This emptying was not tried.)
3. `Save as Template`: title and description. Both can be read by others when you share the file.
4. Try it: `New Session`, the tab with your own templates, choose it. See that there are no notes, no sound in the `Pool`, no fade, and no words of the old song. Close it without saving.
5. Delete the copy.

- **Sounds that stay in a template still point into the old session.** Saving the new session copies them only when the preferences say so ([A sound](#a-sound)).
- Begin a song with it: confirm the [project sample rate](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate) first. Choose the template, set tempo, key and folder in the same window, then [check the rate and saved location](#set-up-a-project) before import or editing. With another tempo, notes and points stay on their bars, and sounds keep their seconds.
- The files are in your user data folder under `templates` (the preferences show the folder under `Locations`): one `.songtemplate` and one `.data` for each. Delete both to remove a template.
