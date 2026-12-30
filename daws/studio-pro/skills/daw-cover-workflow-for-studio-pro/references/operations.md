# Studio Pro: operations

The headings have the names and the order of [What the DAW has to do](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md), which tells what each operation is for. The operations with instruments and effects are in [instruments.md](instruments.md). **Read [screen.md](screen.md) before you touch anything.** How the commands are written is in [Scripts](../SKILL.md#scripts).

**The names are those of the English manual of version 8.2.** The steps were tried in 8.2.2 on a Mac with a Japanese screen, so pressing these names on an English screen is not verified. An item without a name in this type face is one that the manual does not name: it is described by its place. For the names on the Japanese screen, open the [table of names](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/names-and-limits.md#names-on-the-japanese-screen). For another language, open the [manual](https://fenderstudiopromanual.fender.com/en/) and put its code, such as `ja`, in the place of `en`.

Contents: [Where things are](#where-things-are) · Begin: [Set up](#set-up-a-project) · [Shift the start](#shift-the-start) · [Split](#split-a-song) · [Turn sound into notes](#turn-sound-into-notes) · [Put notes or sound in](#put-notes-or-sound-in) · [Save and go back](#save-and-go-back) · Listen: [Copy a track](#copy-a-track) · [Group tracks](#group-tracks) · [Switch between rows](#switch-between-rows) · [Loop a range](#loop-a-range) · [Hide rows](#hide-rows) · Sound out: [Bounce one track](#bounce-one-track) · [Export the parts](#export-the-parts) · [Export the whole song](#export-the-whole-song) · [Export the notes](#export-the-notes) · Level: [Fader and pan](#set-fader-and-pan) · [Fade](#fade-the-whole-song) · [Transpose](#transpose-the-notes) · Clean up: [Remove unused sound](#remove-unused-sound) · [Tidy](#tidy-the-project) · [Template](#make-a-template)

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

Which file to use, and whom not to give the project to, is in [Begin a song](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#set-up).

1. `New Session`. **Read every field, also those further down:** folder, tempo and others can hold the values of the last session. Set name, folder, `Sample Rate`, `Resolution` (24 bits), tempo, time signature and key signature.
2. **Switch off `Stretch Audio Files to Session Tempo`.** Otherwise an imported file that names its tempo is stretched. If the lower fields are out of sight, start with an empty session in a new folder. Check the rate, resolution and stretch switch in `Session Setup` and the tempo and time signature in the transport bar. Read the tempo again after leaving the field.
3. [Put the original in](#a-sound). In the inspector of its track, set `Tempo` to `Don't Follow`.
4. The audio device is in the preferences, under `Audio Setup`. The inputs and outputs of the session are in `Session Setup`, `Audio I/O Setup` (stated in the manual).
5. A file with another sample rate: convert the file, not the session. `Convert Files` in the menu of the `Pool` does it (not verified), or FFmpeg before the import.

A session is a folder. It holds the `.song` file, `Media` (imported sound), `Samples` (sound inside samplers), `Bounces`, `Stems`, `Mixdown` and `History` (earlier versions).

## Shift the start

- **By cutting:** go to the time of the first strong beat with the item of `Transport` that asks for a time, select one event, and cut its start at the playhead. With more than one selected the item is grey, so do it for the original and for each stem. Then set the playhead to bar 1, select only the trimmed events, and move them to the playhead with Command-L. Check the new start and end. Moving and trimming have separate undo steps.
- **By `Delay`:** the inspector of a track has `Delay` in milliseconds, and a negative number plays it earlier (not verified, and so is whether an export holds it).

After cutting, bar 1 is at 0 in the session. The file on the disk still has its empty time: keep its number for `@` and `--bar1`.

## Split a song

1. Select the original and choose `Separate Stems`. It needs an extension that is installed separately. Take vocals, drums, bass, guitar, piano and other. The computing is done on this computer.
2. The stems arrive in a folder track under the original, and the event of the original is muted. Check that all six files cover the source. Their sum can differ from the original, so keep it. To hear the original again, select the event and take its mute off (shift and M).
3. **Do not use the items named after Moises.** They send the sound to a server. The licence agreement says so in section 9.3 ([sources](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/sources.md#s001)).
4. Single drums out of the drum stem: no such function was found. Separate them with another app on this computer.
5. Words at the end of a line, sung softly, can be missing in the stem of the voice. [Measure the gaps](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/melody.md#measure-gaps-in-the-separated-voice) before you trust it.

## Turn sound into notes

- **Voice and bass:** select the stem and choose `Extract Note`. A new track with a simple sound holds the notes. Check starts separately from pitch. One correctly pitched test note started about 132 ms late. In a voice, notes are missing and some have the wrong name; in a bass, some are an octave off. Count first ([when to use it](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#start-with-the-converter-of-the-daw)).
- **Drums:** select the drum stem and choose `Extract Drum`. All kit pieces are in one track, which plays a drum kit that came with Studio Pro. There are too many notes, and the low part of a snare is written as a kick. Picking by strength does not remove those: correct them with [Drums](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/drums.md). `Explode Pitches to Tracks` splits by pitch. Check for extra notes near each hit before splitting. In a test, 16 hits gave 29 notes. Splitting kept all 29, including the extras.
- **Chords:** `Detect Chords`, then `Extract to Chord Track`. It writes names, one after the other. A single C major chord gave C. Which notes sound has to be measured ([Chords](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/chords.md)).

## Put notes or sound in

### A MIDI file

**For a new session in Codex**, open the MIDI file from `File`. Decline the General MIDI instruments if you will assign your own. Check the new session and count its tracks before saving to a fresh folder. Both tracks opened without instruments in the test. Check the session rate before adding audio. Continue at step 4.

**For an existing session**, use the browser with these steps. Dropping a multitrack MIDI file from the browser is not verified with Codex.

1. Open the tab for files in the browser and find the file.
2. Drag it to the empty space below the last track, to the line of bar 1. Let go when the small display shows `1.01.01.00`. Each track of the file becomes a track with its name.
3. Dropped on a track that is there already, the notes go into that track.
4. The new tracks have no instrument. Choose one that is in the session below the name of the track, or [add a new one](instruments.md#change-an-instrument).
5. **Tracks made in this way do not follow the transposition of the song.** See [Transpose the notes](#transpose-the-notes).
6. Read the bar in which the parts begin, and the tempo of the session (whether a MIDI file changes it is not verified). Then [export the notes](#export-the-notes) and compare them with your file. `general` is the [folder of the general skill](../SKILL.md#scripts):

   ```bash
   general="FOLDER OF THE GENERAL SKILL"
   python3 "$general/scripts/same_midi.py" exported.mid mine.mid
   ```

**Avoid `Session` import for multitrack MIDI.** With an empty instrument track selected and the playhead at bar 1, only the first track of the file was added. Check which tracks are new. Old tracks can make the total look right. If the file is grey, show all documents. Entering its path in the Mac file chooser also worked in Codex.

### A sound

1. Drag the file from the browser to the empty space below the last track. It makes a new audio track. Several files at once make several tracks.
2. **It lies where you let go, not at bar 1.** Set the playhead to bar 1, select the event, and move it to the playhead (command and L).
3. **Avoid menu import onto a selected audio track.** A new event can cover an existing one without warning. With only instrument tracks present, importing two WAV files together from `Session` at bar 1 created two new audio tracks there. Check both starts and track names before continuing.
4. Studio Pro does not ask about the tempo of the sound. It shows a guess in red in the inspector, which changes nothing while `Tempo` of the track is `Don't Follow` (stated in the manual).
5. Is it copied? The preferences have a choice for external files under `Locations`, in the part for your own data. When it is set to copy always, saving puts the file into `Media`. Otherwise it is only linked: copy it with `Copy External Files` in the menu of the `Pool` before you delete the file outside.

## Save and go back

- Save before every larger change. The time of the `.song` file tells whether it was saved. Autosave runs every few minutes, but not while the song plays, and puts its versions into `History`. A right click on the session in the list of recent files shows them.
- `Save New Version` keeps the present state under a name, and `Restore Version` brings one back (not verified). **All versions share the same sound files:** they do not bring back a deleted sound.
- **For a full copy,** first choose `Copy External Files`: a sound that is only linked lies outside the folder. Then save, close the session and copy its folder. Open the copy once and see that no sound is missing. Whether it reads its own sound files or still those of the first folder is not verified.
- `Save to New Folder` switched the active session to the new location. Check its path. The copy reopened with the six separated tracks and the effect intact. Keep the original until you verify every audio file in the copy. Saving under another name alone does not collect the audio ([saving options](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/names-and-limits.md#ways-of-going-back)).
- `History` lists the steps since the session was opened, and closing the session clears it. Faders and mutes in the console are in it only while `Enable Undo` is on in the preferences, `Advanced`, then the console (stated in the manual). [Hiding](#hide-rows) has a list of its own.
- Closing asks whether to save changes. Quit with the item in the menu of the app. In [Codex](screen.md#codex-on-a-mac), check the running apps without reopening Studio Pro.

## Copy a track

- **With its notes:** `Duplicate (Complete)`. The copy has the instrument, the effects and all other settings of the track, and its name ends in a number.
- **Without notes:** `Duplicate`. **The copy of an instrument track then plays through the instrument of the first one** (stated in the manual; not verified). For another sound, make a complete copy and change the instrument there.
- **Name it:** double-click the name, type, press Return.
- **Check the channel name separately.** Renaming an audio track also renamed its channel in the test. An instrument channel can keep the instrument name, such as `Impact St 1`. One of the two lists of [`Export Stems`](#export-the-parts) uses it. Select the track and choose the item of `Track` that gives the name to the channel. It works on the selected track only.
- **Move it:** drag the head of the track. **Delete it:** select it, read its name, then remove it with the item in `Track`.

## Group tracks

- Select the tracks and choose `Pack Folder`. The folder has no output of its own at first, so the sound does not change its way. Leave it like that: only choosing a bus on the folder changes it.
- `S` and `M` of the folder act on all tracks inside.
- **There is no item that takes a folder apart.** Open it, select a track outside first and then only the one that you want, and drag its head above the folder. While the folder is selected too, the whole folder moves.
- The other way of grouping, with `Edit Groups`, ties the tracks together for editing. It is not needed here.

## Switch between rows

What becomes a row, what to check and what to write for the user is in [Prepare a listening comparison](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#prepare-a-listening-comparison).

| Action | Effect |
|---|---|
| Click `S` | adds this row to those that play. For a guide over the song |
| Option and click `S` | only this row plays. For changing between rows |
| Command and click `S` | clears all solos. In the console the same click again restored the previous solos |
| Up and down arrow | moves the solo to the next row, also while the song plays. Only with `Solo Follows Selection`, see below |

- **How to see it.** The row that plays has a filled `S`. While a solo is on, `M` of all other rows is red. It goes off with the solo, so do not press it.
- A muted row plays as soon as it gets `S`, and is muted again afterwards.
- `S` of a [folder](#group-tracks) plays all rows in it.
- **Try it without sound:** pull the fader of `Main Out` to the bottom and write its number down first. **Do not mute `Main Out`: that takes every solo off.**
- `Dim Solo` in the options of the console only lowers the other rows. See that it is off.
- Sounds that come through an effect channel go on playing during solo (stated in the manual; not verified).

**The arrow keys** are the easiest way for the user: set `S` on the first row, start, and press up and down. The switch is in the preferences, `Advanced`, then the console: `Solo Follows Selection`. It is off at first, moves a solo only when one is on, and belongs to the program, not to the session. Ask before you change it, and offer to put it back.

**Afterwards,** take all solos off, see that `Main Out` has its number back, and delete the rows that you added.

## Loop a range

- Select the parts or events of these bars. In `Transport`, set the loop to the selection and switch the loop on. A bar above the tracks shows the range. The button `Loop` in the transport bar, or the key /, switches it on and off.
- Press P to set the left and right boundaries to the selection. P alone did not turn the loop on. Check the loop button before pressing /. Drawing at the upper edge of the ruler is not verified.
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
| Begins | where the part begins: needs `@` when that is not bar 1 | where the event begins |
| Ends | where the part ends: **the end of an echo is cut off** | at the end of a bar |

- Look in `Bounces` for the new 32-bit float file. Check its name and length. An audio bounce kept the event name after the track was renamed and added `(2)` to an existing name.
- To keep the end of an echo, make the part longer before you bounce, or [export the track](#export-the-parts) with `Auto Tail`.
- For an audio event with effects, use `Bounce to New Track`. With `Beat Delay` on the channel, the new file contained echoes during a gap that was silent in the source. Check the original event mute before playing both tracks.
- To go back, delete the new track, take the mute of the part off (shift and M), and [remove the file](#remove-unused-sound).

## Export the parts

`Export Stems` offers two lists. **A tick does not guarantee a file.** Two ticked instrument tracks without assigned instruments produced no WAV files. Check the assignments, then compare the files with the expected list.

| | `Tracks` | `Channels` |
|---|---|---|
| Name of the file | your prefix, ` - `, and the name of the track | the same with the name of the channel |
| Fader, pan and effects | in it | in it |
| **Level of `Main Out`** | **in it** | **not in it** |
| Fade on `Main Out` | in it | absent (inference) |

- **For the checks and the calculated sum, take `Channels`.** With no output effects, give the steady level of `Main Out` to `join_parts.py` with `--gain`. Check the [fade](#fade-the-whole-song) separately. With `Tracks`, leave out both `--gain` and `--fade`.
- [Give the names of the tracks to their channels](#copy-a-track) first, or the files are called after the instruments.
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
- Check the actual frame count when files must line up exactly. For a fixed range without a tail, multiply seconds by the export rate in Hz. An 8-second mix and stems exported at 48 kHz from a session opened from MIDI had 383998 frames. A mix from a new 48 kHz session had the expected 384000. Check each file before trimming or aligning it. For a WAV with `time_base` equal to 1 divided by `sample_rate`, `duration_ts` is the frame count. Replace the example name with the actual export.

  ```bash
  ffprobe -v error -select_streams a:0 -show_entries stream=sample_rate,time_base,duration_ts -of default=noprint_wrappers=1 "mix.wav"
  ```

- Finder can come to the front afterwards.

## Export the notes

- **All:** `File` → `Convert To`, then the MIDI file. Tempo and the names of the tracks are in it, and the notes keep place, pitch and strength.
- **Some:** right-click the parts and choose `Export Selection`, then the standard MIDI file (not verified).
- **Check what was written.** With `Convert To`, hiding a drum track and, separately, muting it both left all 29 notes in the file. With `Follow Global Transpose` on for one instrument and the global setting at +1, the exported pitches stayed unchanged. With the setting back at 0, raising one selected note in the piano roll changed just that note in the file. Compare the export with `same_midi.py` and check [playback pitch](#transpose-the-notes) in the audio.

## Set fader and pan

- **Fader.** Double-click the number, check for a cursor, type and press Return. Read the value after leaving the field. In Codex, typing −6 dB left the previous −7.2 dB on the display. Use the confirmed value. The top of the fader is +10 dB.
- **Pan:** press or drag on the line of the panner. It shows `<C>` in the middle, then `L` or `R` with a number up to 100. A double click on that number did not open it. A double click on the panner opens a larger one, and a number can be entered (stated in the manual).
- **At R56 the left side of a stereo channel measured about 7.16 dB below centre and the right side was unchanged.** A sound that is only on the left is silent at the right end. The general skill’s `mix_parts.py` uses a different pan law. Give it both sides as `=LEFT/RIGHT` in dB. Use the formula below for an estimate and the measured levels for a closer match.

  | Knob | Approximate change on the side turned away from |
  |---|---|
  | n of 100 | `20 × log10(1 − n ÷ 100)` dB |
  | R25 | −2.5 dB on the left |
  | R50 | −6.0 dB on the left |
  | R56 | −7.1 dB on the left |

  With the fader at −3 dB and R50, that is `=-9/-3`.
- That is `Balance`, the kind that a channel has at first. A right click on the panner offers `Dual` and `Binaural`, which work in another way (not verified). The centred mono test signal measured about −3 dB on each side relative to the mono input.
- The level of the whole is the fader of `Main Out`.

## Fade the whole song

1. Write the shape down first: the dB at the start, at the end and at three or four places between.
2. In the console, right-click the fader of `Main Out` and choose the item that edits the automation of its volume. If the menu stays open, check the highlighted command before using the arrows and Return. A row for `Main Out` appears below the tracks, with a line.
3. Click on the line to set a point. Right-click the point and type its dB.
4. Between two points the level falls in a straight line in dB. For a bend, set points between, or drag the handle in the middle of the line (stated in the manual).
5. Play the end and compare with your table.

The whole mix and `Tracks` of `Export Stems` include the fade. In a mix with a straight line from 0 to −12 dB over two seconds, the level fell about 3 dB every half second. The fade may be absent from `Channels` (inference from the steady level). Compare the exported sound before applying a fade. The `--fade` option of `join_parts.py` fades out at the end. It cannot reproduce an arbitrary line that stops at −12 dB. Never apply a fade twice. The points stay on their bars when the tempo changes.

## Transpose the notes

1. In the inspector of every track of notes except the drums, switch `Follow Global Transpose` on. It was off on the checked MIDI track even when the file was opened as a session. If the inspector is closed, open it with F4. If the track controls are collapsed, double-click the divider to expand them. See that it is off on the drums, on the original and on its stems.
2. Set `Transpose` in the transport bar, from −12 to +12 semitones. Scroll over the number.
3. [Export the parts](#export-the-parts) and [measure](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/key.md#measure-the-change): the drums stay, everything else moves by the same amount.

For one track, there is `Transpose` in the inspector (not verified).

## Remove unused sound

A deleted track leaves its sound in the `Pool` and on the disk.

1. Decide what may go ([rule](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small)). Make a [full copy](#save-and-go-back): older versions in `History` use the same files (inference).
2. Delete the event, then the track, and save.
3. Choose `Remove Unused Files` in `Session` or in the menu of the `Pool`. Its window lists only the files that nothing uses, with their folders, and can cut off the names at the right.
4. **The files stay on the disk unless you tick the box that deletes them for good.** It is off at first. Treat the deletion as final. Leave the box off when you cannot read every name, or when a file lies outside the folder of the session.
5. See that the file is gone from the folder, and that the session opens without a message about missing files.

**A delete with a file selected in the browser means the file, not the notes.** A window asks whether to delete it from the disk. Answer no, press the part on the track, and try again.

## Tidy the project

When to offer it is in [What the DAW has to do](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md#tidy-the-project). The single steps were tried, but not one after the other on a whole song.

1. Save, make a [full copy](#save-and-go-back), and take screenshots of the console with all channels that stay.
2. Write the list of tracks to keep. Delete the others, and [remove their sound](#remove-unused-sound).
3. Put the same kind of instrument together and [pack it into a folder](#group-tracks).
4. Give each track its name, colour and icon, then [give the names to the channels](#copy-a-track). Icons have to be switched on in the options of the arrange window first (colours and icons are not verified).
5. Mute the tracks to hide, then [hide them](#hide-rows).
6. Save, compare with the screenshots, export the parts, and compare them with their accepted sound (`same_as_trial.py` of the general skill).

## Make a template

`Save as Template` keeps the session as it is at that moment. **Everything comes along:** instruments, effects, notes, sounds, levels, hidden tracks and the fade. Empty a copy first, never the song.

1. Save the song and close it. Open a [full copy](#save-and-go-back), and see its name in the title.
2. Show all tracks. Select all events and delete them, with the row of `Main Out`. Take out instruments and effects, set all faders to 0 and all pans to the middle, and take words of the old song out of the names. Choose `Remove Unused Files` **with the box for deleting off:** the copy may still read the sound files of the song. (This emptying was not tried.)
3. `Save as Template`: title and description. Both can be read by others when you share the file.
4. Try it: `New Session`, the tab with your own templates, choose it. See that there are no notes, no sound in the `Pool`, no fade, and no words of the old song. Close it without saving.
5. Delete the copy.

- **Sounds that stay in a template still point into the old session.** Saving the new session copies them only when the preferences say so ([A sound](#a-sound)).
- Begin a song with it: choose it, set tempo, key and folder in the same window. With another tempo, notes and points stay on their bars, and sounds keep their seconds.
- The files are in your user data folder under `templates` (the preferences show the folder under `Locations`): one `.songtemplate` and one `.data` for each. Delete both to remove a template.
