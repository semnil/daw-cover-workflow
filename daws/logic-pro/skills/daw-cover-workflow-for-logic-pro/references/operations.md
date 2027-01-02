# Logic Pro: operations

The headings have the names and the order of [What the DAW has to do](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md), which tells what each operation is for. The operations with instruments and effects are in [instruments.md](instruments.md). **Read [screen.md](screen.md) before you touch anything.** Background and full-screen instructions here describe Claude Code. For Codex, see [what was tried](screen.md#codex-on-a-mac). How the commands are written is in [Scripts](../SKILL.md#scripts).

The English labels come from the Logic Pro 13 user guide. Neither the labels nor the steps have been verified in the English interface. Labels may vary by language and version. Look up the operation in Apple’s [Logic Pro User Guide](https://support.apple.com/guide/logicpro/welcome/mac) in the user’s language. For Japanese, insert `ja-jp/` after `support.apple.com/`.

Contents: [Where things are](#where-things-are) · Begin: [Set up](#set-up-a-project) · [Shift the start](#shift-the-start) · [Split](#split-a-song) · [Turn sound into notes](#turn-sound-into-notes) · [Put notes or sound in](#put-notes-or-sound-in) · [Save and go back](#save-and-go-back) · Listen: [Copy a track](#copy-a-track) · [Group tracks](#group-tracks) · [Switch between rows](#switch-between-rows) · [Mark passages for listening](#mark-passages-for-listening) · [Loop a range](#loop-a-range) · [Hide rows](#hide-rows) · Sound out: [Bounce one track](#bounce-one-track) · [Export the parts](#export-the-parts) · [Export the whole song](#export-the-whole-song) · [Export the notes](#export-the-notes) · Level: [Fader and pan](#set-fader-and-pan) · [Fade](#fade-the-whole-song) · [Transpose](#transpose-the-notes) · Clean up: [Remove unused sound](#remove-unused-sound) · [Tidy](#tidy-the-project) · [Template](#make-a-template)

## Where things are

| Place | What is there |
|---|---|
| `File` → `Import` | `Audio File…`, `MIDI File…` |
| `File` → `Export` | `Selection as MIDI File…`, `All MIDI Tracks as MIDI File…`, `N Regions as Audio Files…`, `N Tracks as Audio Files…` |
| `File` → `Bounce` | `Project or Section…`, `Track in Place…`, `And Replace All Tracks…` |
| `Track` | `New Tracks…`, `Rename Track`, `Assign Track Color…`, `Assign Track Icon…`, `Delete Unused Tracks`, `Replace or Double Drum Track…`, `Create Track Stack…` |
| `Edit` above the track list | `Cut`, `Paste at Original Position`. It holds other items than `Edit` at the top of the screen |
| `Functions` above the track list | `Stem Splitter…`, `Name Tracks by Region/Cell Name`, `Color Tracks by Region/Cell Color` |
| Region inspector | `Mute`, `Transpose`, `Delay` |
| Right click on a region | `Analyze Chords` |
| Display in the middle | position, tempo, metre, key. Double-click the position and type a bar number to go there |

- `M` below the name of a track is mute, `S` is solo. The output of the song is the channel `Stereo Out`. A loop is called cycle.
- Clicking the name of a track selects all its regions.
- The metronome is on when its button is filled, not when only its outline has a colour. **While it is on, its click gets into an export.**
- Several channels of the mixer can be selected at once. An effect that you add then goes into all of them.

## Set up a project

First [check the user's chosen project folder](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-folder). Before creating a project, follow the [common sample rate decision](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate). For the source and sharing limits, see [Begin a song](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#set-up).

1. Choose `Empty Project`, or a [template](#make-a-template). Set tempo, the agreed sample rate, and the audio input and output that the project names under `Details`.
2. Save under the agreed name and location. Verify the saved project path before importing anything.
3. Check the project rate before importing. If conversion was approved and is still needed, [use the DAW for conversion](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#use-the-daw-for-conversion). Import a separate [24-bit WAV copy](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#keep-24-bits) and choose `Convert File` when offered for the agreed rate. **A FLAC file arrives as a 16-bit copy,** without a message, even with `Bit Depth` at 24-bit in the recording settings. If no conversion is due, use the verified file and stop on an unexpected conversion prompt.
4. Locate the file actually in use in `Media/Audio Files/` of the project, and [verify the working file](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#verify-the-working-file) before analysis or separation.
5. Set the key in the display.

**Save even a short song trial in the chosen folder.** Verify its path before importing or editing. Only a [disposable test of a control](#save-and-go-back) with no work on the song may stay unsaved.

### Analyse the tempo

This is the side of the DAW in [Measure the tempo in two ways](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#measure-the-tempo-in-two-ways). It was tried on one song that slows down at the end. **Without the corrections below, the last three bars were half a beat off, and no message said so.**

1. Turn Flex and Smart Tempo off for imported files (`File` → `Project Settings` → `Smart Tempo…`, `Set Imported Files To`: `Flex Off`) before the import. Save the project and [make a copy](#save-and-go-back).
2. In the same settings set `Export Tempo Resolution` to `Beats`. With `Smoothed`, its first value, most beats came about 30 ms late. The setting belongs to the project: read it every time.
3. Select the region of the original, `Window` → `Open Smart Tempo Editor`, and press `Analyze`. It can work although the screen tool returns an error: take a screenshot before you press again.
4. **Read the metre that it found.** It can differ from that of the project.
5. In the menu `Edit` inside that window choose `Apply Region Tempo to Project Tempo…`, then save. Opening this menu, dragging a beat marker and selecting a range with shift need the full screen.
6. Read the bar numbers again. Applying can move the region, and bar 1 of the song can lie at bar 2 of the project.
7. Read the beats in the `Tempo List` of the list editors. It shows the position and the tempo of every beat. Compare them with your table.

Correct where the table from the file is nearer to the attack:

- **The first beat of a bar:** put the playhead there and press control and D (`Set Downbeat to Playhead Position`). Beats in the next bar can move too: look at both sides.
- **One beat:** switch `Hint Mode` off, select the beat marker, and drag its `Move Marker` handle, the uppermost one. The lower ones stretch all beats.
- **One tempo for a steady passage:** take the tick off `Edit` → `Snap to Transients` first, or the beats jump back without a message. Select the passage without the part that slows down, and choose `Set Average Tempo for Selection`. Read the tempo at the upper left. Do all passages, then apply to the project once more.
- **One or two beats later on:** change the values in the `Tempo List`, which keeps the steady passages. The tempo of a beat is 60 divided by the seconds to the next beat. See that the next correct beat stays where it was.
- An extra bar before the song is cut with `Edit` → `Cut/Insert Time`. This uses the clipboard of the user: tell them first.

The analysis is stored at the end of the audio file. The sound itself stayed the same.

## Shift the start

Place the original and stems relative to the shared origin at project bar 1. Preserve any pickup before the downbeat. In the region inspector use negative `Delay` only for verified silence before the origin. If a file starts later, keep its positive offset. At constant tempo `Delay` counts ticks, 960 per beat: `ticks = seconds × tempo ÷ 60 × 960`. The picture does not move, the sound does. Leave `Delay` at 0 for the guide and for all parts of your own. Check the first sound, downbeat and tail after export. The pickup procedure is not verified.

In the background, drag the number up or down, then read it: large steps first, short ones to finish.

## Split a song

Check the [agreed rate and working file](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate) before splitting.

1. Select the region for the verified working file and choose `Functions` → `Stem Splitter…`. Select missing stems among `Vocals`, `Drums`, `Bass`, `Guitar`, `Piano`, `Other` where available. For the drums choose `Individual Kit Pieces` too, which is off at first and splits them in the same pass into kick, snare, hi-hat, toms, cymbals and the rest. Then `Apply`. Selection combinations are not verified, nor is the result with the kit pieces. If the set is fixed, use one pass and reuse the outputs.
2. The stems arrive in one folder, and the original is muted. The kit pieces get a stack of their own inside. Whether the undivided drum stem stays is not documented: look. If it does not, [play the pieces together](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#split-a-song) for the checks. Check the actual parts and time coverage against the original.
3. Set `Delay` of the stems ([above](#shift-the-start)).
4. Only if the kit pieces were left out of the first pass and detail is missing, select the drum stem and split it again with the preset `Drums (Individual Kit Pieces)`. `Delay` is back at 0: restore the verified offset if required.

For production, follow the [playable draft steps](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#from-stems-to-a-playable-draft) and continue with [Turn sound into notes](#turn-sound-into-notes) for the requested stems.

## Turn sound into notes

**Voice and bass, one note at a time: `Flex Pitch`.**

1. Double-click the region so that the audio editor opens below.
2. Press the Flex button of the editor and choose `Turn on Flex`. The analysis takes some seconds.
3. Choose `Flex Pitch` in the list of modes.
4. In the editor choose `Edit` → `Create MIDI Track from Flex Pitch Data`. A new track holds the notes.
5. Select the region and [export it](#export-the-notes) with `Selection as MIDI File…`.

The draft has more notes than the lyrics have sounds, because the voice slides. It is late by the `Delay` that you set.

**Drums: one kit piece at a time.**

1. Select the track of the kit piece and choose `Track` → `Replace or Double Drum Track…`.
2. Set `Mode` to `Doubling`. Set `Instrument` to the entry for other sounds: the named ones may ask to download content. Begin with a `Relative Threshold` near −24 dB.
3. Export the notes, and correct them with [Drums](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/drums.md). MIDI made this way is late by the same time as the sound it came from.

**Chords: names only.** Right-click the region of the original and choose `Analyze Chords`. The chord track then shows a name for each bar. In sections where the harmony changes its pattern, some names are wrong. Which notes sound, where, and in how many instruments has to be measured ([Chords](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/chords.md)).

For the [playable draft](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#from-stems-to-a-playable-draft), check the timing against the aligned stem after accounting for `Delay`. Keep a suitable `Software Instrument` track or [put the notes on one](#a-midi-file). A silent `GM Device` track still needs an instrument. [Check the patch and channel](instruments.md#change-an-instrument). [Check every note in the instrument output](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/export.md#check-every-midi-note-against-audio). Correct [timing and overlaps](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#check-note-timing-and-overlaps), [set up the draft](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening) and [mark passages for listening](#mark-passages-for-listening) before you [save and verify the project](#save-and-go-back).

## Put notes or sound in

### A MIDI file

1. Prepare the file: one silent event at the beginning of bar 1 of each track (controller 3, value 0), and the tracks in the order of the target tracks. One file for several tracks: drop it on the top one.
2. Make the target tracks: `Track` → `New Tracks…` → `Software Instrument`, with the number you need. When you replace notes, read that the old ones are deleted before you drag.
3. Put the playhead on bar 1. Drag the file from the browser on the right to the line of bar 1 on the first target track, with two points. More points did not help: nothing happened in 9 of 126 drags with two points, and in 18 of 44 with five or more. It fails more often while the user is at work. Look, then try once more; selecting another file first and then this one again helped. Do not send two in one batch. **Do not use the import button at the lower right, below the list of files:** it put the notes on the first track instead of the selected one, two of two times. Moving the new region away left the sound of that track cut. Two undos, each chosen by its full name, brought it back. Later in the same song, after five drags without effect, it did put the notes on the selected track: the old region had been deleted and the track selected. Why it differs is not known. Use it only when dragging keeps failing, and look where the notes went.
4. A small window may ask about the tempo of the file, sometimes on another display. Check the open windows about three seconds later (`app_list_windows` in Claude Code). If you see the tempo question, press `No`.
5. **Read the bar in which the regions begin.** A file can land in another bar. Then undo and import again. Do not save before you see the new notes.
6. `File` → `Import` → `MIDI File…` works too, but puts the notes on silent `GM Device` tracks. Cut them region by region, choose the target track and use `Paste at Original Position`. Delete the empty `GM Device` tracks.
7. Check track names and their channel mapping after instrument assignment, before exporting by name. Export all MIDI once per changed batch. Compare edits with their sources and untouched tracks with the preceding export. `general` is the [folder of the general skill](../SKILL.md#scripts):

   ```bash
   general="FOLDER OF THE GENERAL SKILL"
   python3 "$general/scripts/same_midi.py" exported.mid mine.mid
   ```

**One note:** select it in the event list by place and pitch, and delete it. For its velocity, drag the number in the column `Val` up or down.

### A sound

**From bar 1:** select the track above, `Track` → `New Audio Track`, find the file under `All Files` in the browser, and drag its name to bar 1. Selecting a sound there can start to play it: the button with the loudspeaker below the list stops that. Logic Pro copies it into the project (`Media/Audio Files/`), a FLAC file with only 16 bits: [import a 24-bit WAV copy](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#keep-24-bits). Before you delete the file outside, compare the sound of both (`same_sound.py --print A B`, a [script of the general skill](../SKILL.md#scripts)), save, and see `used` in [`project_audio.py`](#remove-unused-sound).

Sound for a few bars goes to the line of its bar, not to bar 1 (not verified).

## Save and go back

- Save, and make one copy of the project, before long work and before you delete a lot. Logic Pro keeps up to ten earlier saves (`File` → `Revert to`; not verified on screen). They hold no audio.
- `Save` cannot be pressed: usually another window is selected. Click a track name and try again.
- The time of `Alternatives/000/ProjectData` inside the project tells whether it was saved. After `cmd+s` that file can be gone for some seconds. Wait until it is back:

  ```bash
  f=project.logicx/Alternatives/000/ProjectData; until [ -f "$f" ]; do sleep 1; done; stat -f %Sm "$f"
  ```

- **Undo:** choose the item in `Edit` by its full name, such as `Undo Bounce Track in Place`. **A list of the menu can show a bare `Undo` although the item has its name.** Do not read the list again: ask for the full name of the operation that you want back (`path` of `app_menu` in Claude Code). If that name is not there, nothing is pressed, and the answer lists the names that are. When none of them names an operation, click a track name or wait some seconds, then ask once more. Never ask for `Undo` alone: it can press an undo whose name you have not read. A fader does not appear in the undo list.
- **A copy** takes almost no room: `cp -cR project.logicx /path/to/project/copies/copy.logicx`. When you open a copy, or an older state, and Logic Pro asks whether to open an auto-saved version, read the two times in the window. Take your own save when it is newer.
- Before a disposable test of a control, tell the user that closing a project that was never saved asks whether to keep it. They can press `Delete` to discard the empty test.
- On a saved trial copy, use `Don’t Save` only for changes the user has agreed to discard. Keep the saved copy.
- Quit from the menu. See that it has ended: `pgrep -lf "Logic Pro.app/Contents/MacOS"`.

## Copy a track

- **With its notes:** `Track` → `Other` → `New Track with Duplicate Settings and Content`. One track at a time: with many selected, it copies only one.
- **Without notes:** `Track` → `Other` → `New Track with Duplicate Settings`.
- **When both are grey:** this happens in the background now and then. The cause is not known. Selecting the track again did not help, and the button for it above the track list made no track. Do not repeat. Make an empty track with `Track` → `New Software Instrument Track`, or `New Audio Track` for sound: both could still be chosen then. The new instrument track held `ES2`, no effects, and its fader at 0. [Load the setting](instruments.md#save-a-setting) of the instrument, and set effects, level and pan as far as the copy needs them. Put the notes in only when you want the copy with its notes. Otherwise leave the track empty. An unused empty track from the template does as well. For many copies, ask for the full screen: with Logic Pro in front, the button worked.
- **Name it:** click the name, `Track` → `Rename Track`, verify the name field has focus, replace its text (Claude Code uses `app_type` with `mode: replace`), then **click the name of another track**. That confirms it. When the regions have the right names: select all regions, `Functions` → `Name Tracks by Region/Cell Name`; `Color Tracks by Region/Cell Color` does the same for colours.
- **Move it:** drag from the icon of one row to the icon of another. Upwards it lands above the target, downwards below it. After each move the rows between shift by one.
- **Delete it:** select it, read its name, then `Track` → `Delete Track`. Afterwards the next track is selected.

## Group tracks

For the [draft](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening), [check the guide name](#copy-a-track) and channel against the mapping made when loading the patch. Keep the original full mix visible on a separate track outside the `Stem Splitter…` folder and any performance stack. Use `Folder Stack` for visual grouping where needed. Check the stack and child mutes before you [hide the stems](#hide-rows) or close their stack.

A `Track Stack` is a folder that holds several tracks in one row.

- Select all of them in the mixer, `Track` → `Create Track Stack…` → `Folder Stack` → `Create`. Name it.
- Do not make a folder of one track and drag the others in later: that does not work in the background.
- `Flatten Stack` takes a folder apart and keeps the tracks.
- **For listening `Folder Stack`, not `Summing Stack`:** the second changes the output of the tracks.
- **For the [mix](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/master.md#use-one-project-for-the-voice-and-the-backing) `Summing Stack`:** all its tracks go through one bus, so one fader and one effect act on all of them. One can lie inside another.
- **Switch a track off** with the `On/Off` button in its head. This frees the computing that its plug-ins use, which `M` does not. The button is hidden at first: `Track` → `Configure Track Header…`.
- When +6 dB on a fader are not enough: `Create Track Stack…` → `Summing Stack` on that one row gives a second fader. Take `M` off inside. Hand this over without saving, and undo it afterwards step by step with `Edit`. `Flatten Stack` would leave the output of the rows on a bus.

## Switch between rows

**For the [draft](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening) before listening:** start with no `S` active and use the original track's `M` for the track mute. Keep the generated backing and guide enabled. The full sequence is not verified on screen.

1. Stop, note the output state and silence monitoring downstream while preserving solo. Keep `Stereo Out` at normal output level for measurements. If only an output mute is available, use it for a silent switch test only after checking solo behavior. Measure equivalent local renders at normal level with playback stopped (not verified). Select only one track. Check the original's region mute in the region inspector after [separation](#split-a-song). With the track still muted, clear `Mute` only on regions needed for the full mix. Check parent stacks, hidden rows and channels exempt from solo.
2. Play a passage with the performance active and monitoring silent. Click `S` on the original track only. Verify the full mix alone reaches the output. Click that same `S` again. Check that the original track mute returns, the performance resumes and the guide keeps its previous state. Check the channels inside each stack and allow time for meters to fall.
3. Follow the [switch checks](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md#switch-between-rows) for both guide states and any leakage. Click `M` on the guide track once to mute it and again to restore it. Stop, verify all `S` buttons are off and restore the output state. Give the user only the controls verified on this project.

**For later comparisons:** what becomes a row, what to check and what to write for the user is in [Prepare a listening comparison](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#prepare-a-listening-comparison).

1. Take a screenshot of the present state and save: cycle and its range, faders, `S`, `M`.
2. Reuse matching rows and put missing ones next to them. Only if the original needs its own comparison copy, add an empty track above them and [drag the sound in](#a-sound). Mute the unused reference.
   - **When only the pitch of notes differs**, add no sound. Select the present row, [copy it](#copy-a-track) without notes, name the new row, and put a MIDI file with the other pitches at bar 1. Bounce it and measure pitch and level before you hand over.
3. Put tracks that belong to one row into a [folder](#group-tracks).
4. Make start and level equal. For empty time at the beginning of the original, lower [`Delay`](#shift-the-start). Then measure and move only the faders of the rows that you added. For a folder, move the faders of the tracks inside by the same amount.
   - Do this before you set `S`: undoing a bounce can take `S` away. For the `_bip.wav` file, follow [Bounce one track](#bounce-one-track).
   - To play a row on one side, drag its pan knob. The further it is turned, the softer it sounds at the same fader: measure again.
5. [Hide](#hide-rows) what is not needed, and make the rows high and wide enough to see the waves.
6. Make a [cycle](#loop-a-range).
7. Select one track only. With many selected, one `S` goes to all.
8. Test candidate rows and the guide alone with monitoring silent as above. Play, switch `S` in both directions, verify the intended tracks and stop. Restore the output and solo states.
   - Pressing play while it plays starts again from the beginning of the range: use stop.
   - A row that plays has a green meter; regions of a silent row are grey. An open folder shows neither: look at the rows inside. A closed folder can stay dark although it plays.
   - A meter takes some seconds to fall. The number above it stays.
9. Set `S` on the first row only, verify normal playback settings and save.

### What to tell the user

- **What to press.** Space starts; the row with `S` plays first. To change, hold `Option` and click the `S` that is not yellow yet: the other `S` go off. The same click on a yellow `S` turns all off (this is in the [help of Apple](https://support.apple.com/guide/logicpro/mute-and-solo-channel-strips-lgcpbc21a09d/mac); not verified here).
- **How to see it.** The row with the yellow `S` plays. A green meter moves in it, or in the rows inside its folder.
- **With no `S` at all, hidden rows play too.** Hiding does not mute.

**Inside the backing** no `S` is set, and `after` and `original` have `M`:

- Space starts the backing with `before`. No row should have a yellow `S`.
- Press `M` on `before` and take `M` off `after` to hear the changed one; the other way round to go back. `M` is on when the button is filled.
- For the original, press only its `S`. Press it again to return to the backing. While `S` is on, the `M` of that row goes off by itself and other `M` letters blink. Both are right; do not touch `M`.

A muted row plays as soon as it gets `S`. Its `M` returns when `S` goes off. **Pressing `M` after that takes the mute away.**

**A guide with the original voice:** drag the track of the voice by its icon out of the folder that `Stem Splitter…` made, onto the icon of the guide. It lands below the guide, and it plays straight into the stereo output. Rename it and leave its `M` on: `S` plays it all the same, and `M` is back when `S` goes. Move only its fader to make it as loud as the guide. Hand over with `S` on the voice. To switch, the user clicks the `S` of the other track with `Option`; without `Option` both play together. The click with `Option` was not tried here in the background.

**A guide with the song:** the folder that `Stem Splitter…` made serves as the song without the voice. Solo the folder, mute the voice if it is still inside, and solo the guide too, without taking its `M` off. Tell the user to leave the `S` of the folder on, and to press only the `S` of the guide, without `Option`, to hear the song with and without it. A new part over a finished backing is switched in the same way: the `S` of the backing stays on.

### Afterwards

**Put everything back after the answer.** Without `S`, old and new sound play together, and an unmuted original gets into the next export.

- Clear all solos and restore the previous cycle range and state.
- Mute the comparison reference and any unused copies.
- New sound not chosen: mute the candidate and check that the present sound plays.
- New sound chosen: unmute it, **mute the old track and keep it**. If you compared only a few bars, first check the new sound in every passage it affects. When both folders hold a copy of another drum, do not mute the whole old folder, or that drum is gone: mute only the replaced track in it, and mute the copy in the new folder.
- Retain role names set at assignment. Update affected scripts and check lists for any changed name.
- Leave the fader of an accepted row as it was heard.
- Use `Track` → `Unhide All Tracks`, restore the previous visibility, height and width, and check which tracks play.
- Keep the unused rows muted until the user approves their removal under the [cleanup rules](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small). For approved tracks in a folder, [remove them one by one](#remove-unused-sound). The folder goes with the last one. Whether deleting the folder row deletes its tracks is not verified. If an older track is inside, take the folder apart with `Flatten Stack` first.

## Mark passages for listening

Use a separate set for the [remaining candidates](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#identify-passages-to-revisit). [Marker controls](https://github.com/semnil/daw-cover-workflow/blob/main/daws/logic-pro/docs/en/names-and-limits.md#listening-markers) are described in the manual. This procedure is not verified on screen.

1. Stop playback. Choose `View` → `Show List Editors` and open `Marker`. In the `Marker List`, note the original set, its entries and lengths, the playhead, cycle state, locators and export range.
2. In `Marker Set`, select the matching review set. If a new one is needed, choose `New Set` and use `Rename Set` to identify the draft. Only the selected set is visible. Check which set is selected before adding anything.
3. Move the playhead to each unmarked position. In the list choose `Options` → `Create Without Rounding` to keep the exact beat or subdivision. Confirm a new entry appeared in the review set before editing it. Double-click its name and enter the label in the marker text area. If the position differs, double-click that new entry's `Position` value and type the exact location. Recheck all positions and lengths before saving. Leave the cycle and all other sets alone.
4. [Save](#save-and-go-back) with the review set selected, visibility, switch and levels ready in one presentation save. After saving, check the selected set and click the name of each review marker to verify the playhead position. Switch to the original set to check its entries, then return to the review set. Verify the cycle, locators and export range, and restore the playhead. Tell the user both set names and how to switch back.

## Loop a range

With about 36 bars on the screen, drag over the upper half of the ruler from the first line to the last, and read both bars. When you see the whole song, a drag can be off by a bar. To move one end, take it just inside the yellow range. When the range is grey (cycle off), draw a new one.

## Hide rows

- Open the folder in the mixer, select all channels to keep with their contents, `Track` → `Hide Unselected Tracks`. When the folder is closed, its contents disappear too.
- `Track` → `Hide/Show Selected Tracks` hides the selected ones. See that they are muted first, because afterwards you cannot.
- `Track` → `Unhide All Tracks` brings them back.

## Bounce one track

`File` → `Bounce` → `Track in Place…` makes one track into sound and needs no save window. While you try sounds, use it for one track at a time.

1. Save first. Muted tracks give no sound: take `M` off while you measure.
2. Click the track name and choose `Track in Place…`. Check the name in the small window before `OK` on every bounce, and that `Bypass Effect Plug-ins` is off unless you want the sound without effects: the window keeps the choice of the last time.
3. **The sound already holds the fader and the pan of its track, but not the level of `Stereo Out`.** Note the fader before you measure, and add the result to it. To compare a bounced track with a file from the whole project, add the dB of `Stereo Out` to the bounced one. If you forget it, no error appears. **The sound of a send, such as the reverb on a bus, can be missing too** (inference), although you hear it in the project. In a trial with an open send to a room reverb, the file went fully silent about 1 to 1.6 s after the sound fell below −45 dB. A bounce with the send closed was not compared, and `Stereo Out` was muted: whether that took the reverb away is not verified. Turn a send that you do not want down to `-∞` before you measure ([look at the channel](instruments.md#change-an-instrument)).
4. **Do not choose the file by its name.** The first is `NAME_bip.wav`. While that one is there, the next becomes `NAME_bip_1.wav`, and you measure the old sound again. The script waits for the new one and copies it. Run `start` once before the first bounce, and `take` after each `OK`.

   ```bash
   python3 scripts/take_bounce.py start song.logicx
   python3 scripts/take_bounce.py take song.logicx chord=trial/chord-2.wav
   ```

5. Check that the bounce succeeded and choose the undo by its full name. Check that the notes came back. Do not save before that. Then look at the knobs of the instrument, not only at the name of its setting: undoing can bring back the setting that was loaded before, while the screen shows the new name. Load the right one again if needed ([how](instruments.md#save-a-setting)). **Knobs and switches of effects and instruments that you changed by hand can go back too**, even while the name of the setting stays, also when you undo an effect that was added to another track. This was seen when the project had not been saved after the change. When it had been saved, the values that could be read were still there after the undo (three tracks, four times). So save before the bounce, press `Copy` in the window of the effect or instrument, write the values down, and read them in the window after the undo. If they went back, press `Paste`: it sets all values of that window at once and replaces the name of the setting. Save. Whether a second `Copy` in another window replaces the first is not verified.
6. The `_bip.wav` file stays after the undo. Identify the file that was just copied and follow the [cleanup rules](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small) before [removing unused sound](#remove-unused-sound).
7. For several tracks, verify the first one step by step. Read the rows again after every undo. The list can move by one row. Stop if the selection or focus changes unexpectedly. With knobs or switches of an effect or an instrument changed by hand, read them after every undo (step 5), before the next bounce.

**All tracks at once:** save, then `File` → `Bounce` → `And Replace All Tracks…` → `OK`. Copy the new files, then undo. **Do not save before the undo**, or the project keeps sound in place of all notes. Save again afterwards, compare the settings in their windows, and follow the [cleanup rules](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small) for the new files.

## Export the parts

There are two kinds with different contents.

| | `N Regions as Audio Files…` | `N Tracks as Audio Files…` |
|---|---|---|
| Begins | where the region begins: needs `@` with a negative value | all at bar 1 |
| Fader and pan | not in it | in it with `Include Volume/Pan Automation` |
| Sound of a send | not verified | not verified |

- **Tracks:** select them, then `File` → `Export` → `N Tracks as Audio Files…`. Switch on `Include Audio Tail` and `Include Volume/Pan Automation`, switch off `Normalize`, choose 24-bit, and empty the `Custom` field of the file name.
- **Regions:** read the number of selected regions in the inspector (`N selected`). The number in the menu item can be wrong for regions.
- After a restart, folder, file name and file type are back at their first values. The windows remember the last values otherwise. Read them every time.

## Export the whole song

Take away the selection of regions first, then `File` → `Bounce` → `Project or Section…`.

| Field | Choose | Watch out |
|---|---|---|
| File type | WAVE | the first value is AIFF |
| Bit depth, sample rate | 24-bit, the rate of the project | |
| Normalize | off | it is on at first and changes the level |
| Start, end | bar 1, and a bar after the last sound has died away. The same for all files | they follow the selected region. Read them every time |

## Export the notes

- One region: `File` → `Export` → `Selection as MIDI File…`. All: `All MIDI Tracks as MIDI File…`.
- **It leaves muted tracks out without a word.**
- It fills a short way from one pitch bend to the next with steps. `same_midi.py` of the general skill does not count that as a difference.
- Whether the file holds the value of `Transpose` is not verified.

## Set fader and pan

- The numbers of volume and pan can be typed after a double click, once the field shows a blue frame. Without the frame, the characters work as shortcuts and can start a recording. The Return that confirms the number needs the full screen. In the background, confirm the volume with a click on the track in the list instead: select the track, double-click the number below the fader at the left edge, type with `app_batch` (`target: focused`, `mode: replace`), and click the track again. The answer names a text field when the number went into it. One after another, this set the volume for the automation points of a track.
- In the background, drag pan up or down, then read it.
- A fader does not appear in the undo list. Read the name of the channel and write down the number before you drag. It ends at +6 dB.
- **The pan knob goes from −64 to +63 and makes only the other side softer.** `mix_parts.py` of the general skill calculates this kind, the one that a stereo track gets at first; other kinds are not verified.
- The level of the whole is the fader of `Stereo Out`.

## Fade the whole song

Put the fade into the volume of `Stereo Out`. Background tools are enough.

1. When the fade is also calculated for the finished file, write its shape down first: the dB at the start, at the end and at three or four places between.
2. `Mix` → `Create Track Automation` → `Create Volume Fade-Out on Main Output`. A row `Stereo Out` appears with a line. Its length cannot be chosen. If it fits, you are done.
3. Otherwise remove the points of this row with `Mix` → `Delete Automation`. Which of the entries in there leaves the other tracks alone is not verified; `Delete All Track Automation` does not. **Do not drag points**: with the wrong tool in hand, a drag deletes them.
4. Show only the last bars. See that the row `Stereo Out` is selected.
5. For each point: press in the lower half of the ruler, drag the fader of `Stereo Out`, read the number, `Mix` → `Create Track Automation` → `Create 1 Automation Point for Visible Parameter`. This command can be chosen only while `Mix` → `Show Automation` is on. The fader moves further the lower it stands. For a track in the list [type the number](#set-fader-and-pan) instead.
6. Move the playhead between points and compare with your table.
7. Hide the automation, play the end, look at the meter, save.

From now on the fader of `Stereo Out` follows the line: to change the level, change the points. An export of the whole song holds the fade. A backing added from parts does not, so it needs the same shape by calculation. Never apply both.

## Transpose the notes

For [missing notes after a key change](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/export.md#check-every-midi-note-against-audio), read `Transpose` on each affected region and compare the actual pitch with the instrument range. Check whether the [MIDI export](#export-the-notes) already includes the shift before applying it in a check.

Select the regions and type the number of semitones into `Transpose` of the region inspector: double-click, type, Return. This needs the full screen. Read the number of selected regions. Afterwards the names of the regions show the change, for example `(-2)`. Do not stop there: [measure](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/key.md#measure-the-change).

## Remove unused sound

Deleting a track leaves its audio on disk and in the project browser. This script checks references in the saved project. With `--delete` it checks only the specified names. It never deletes files or checks whether another project needs them.

```bash
python3 scripts/project_audio.py project.logicx
python3 scripts/project_audio.py project.logicx --delete old-part.wav
```

1. Decide what may go ([rule](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small)). When you keep a sound outside, compare both with `same_sound.py --print` of the general skill. Save, and make one copy of the project: its own backups hold no audio, so a wrong file comes back only from this copy.
2. **Delete the region first, then the empty track.** Click the track name, read which regions are selected, `Edit` → `Delete`, look, `Track` → `Delete Track`. Afterwards the next track is selected: read its name before you go on.
3. Save and run the script. Go on with files that are `unused, still registered`. `used` means that another track needs it.
4. Open the browser on the right, press `Project`, and widen the column of the names. **Drag the filename slightly to the right to select its row.** In Claude Code, `app_click` often only colours it, and the next `Delete` then hits the tracks. Press the upper of the two rows of a file, the one whose name ends in `wav`. The list moves: read the name again.
5. **Before `Edit` → `Delete`, see that it will act on the browser.** The inspector must say `Region Defaults`. If it shows a region, press the row in the browser again. If that does not help, add an empty audio track: then no region is selected, and a delete that misses takes only this track. When `Edit` lists `Repeat` or `Split`, it acts on the tracks. Take a screenshot after each file.
6. Save and run the script with `--delete` and the selected filenames. Exit code 0 means only that the saved project lists none of them. If the exit code is 1 or 2, stop and resolve the reported issue. On 0, delete only the files from step 1 that you have confirmed are no longer needed elsewhere. Remove them by name from `Media/Audio Files/`. Run the script again without `--delete` and verify that the output contains no `MISSING` warning.
7. The copy of the project still holds the old sound, so no space is free yet. Make a new copy, see that it is the same, and ask before you delete the old one.

## Tidy the project

Remove only the tracks approved for deletion, and set order, colours, names, icons and hidden rows. Background tools are enough, except for the pictures of the icons. When to offer it is in [What the DAW has to do](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md#tidy-the-project).

1. Save, make one copy of the project, verify that backup and take screenshots of the mixer with all tracks that stay: name, `M`, `S`, fader, pan, instrument, effects.
2. **Write the list of tracks to keep first:** those in the export, the guides, the original for comparisons. `M` alone does not decide: kept rows can be muted.
3. **Delete.** First remove the regions of the rows that go, and only of those, from the bottom to the top: click the name, `Edit` → `Delete`. Rows stay in place, so one screen can go in one batch. Read the names in the answers, and see in a screenshot that only these regions are gone. `is disabled` in an answer means that nothing was deleted. Then select a track that stays, and press `Track` → `Delete Unused Tracks` once. **It deletes every track without a region, selected or not**, also one that you have not filled yet. When such a track has to stay, use `Track` → `Delete Track` for each of the others instead. Remove the audio as [above](#remove-unused-sound), from step 3 on.
4. **Order.** Put the same kind of instrument together. Colour and folder then take one step each.
5. **Colour.** Select the tracks in the mixer, `Track` → `Assign Track Color…`, and drag on the colour by 4 to the right. A click changes nothing.
6. **Folders.** `Folder Stack`, not `Summing Stack` ([why](#group-tracks)).
7. **Icons.** Decide on the pictures before you take the screen. Then right-click the icon of a track and press the kind on the left and the picture on the right. With several tracks selected, all get it. In Claude Code, send `app_release` first if you used background tools on the app. One-colour pictures take the colour of the track.
8. **Hide.** See that the tracks are muted, then [hide them](#hide-rows).
9. Save, and compare the tracks that stayed with the screenshots of step 1. Undo unintended changes. For verified name-only changes reuse the matching audio. Bounce tracks with changed or uncertain routing and compare them with their accepted sound (`same_as_trial.py` of the general skill). No script compares two projects. Read the list of tracks that are gone as well.
10. After renaming, search scripts, check lists and notes for the old names and run the affected checks once. Check the screenshots and bounced files against the [cleanup rules](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md#keep-the-work-folder-small) before removing any of them.

## Make a template

Names, order, folders, colours and icons of a finished song make a template for the next one. Do it when the user asks. The song itself is not touched: work on a copy.

**Do not take instruments out of the copy one by one.** Channels that no track uses keep the old instrument, and the next new track may get it. Empty the copy, then import only the frame from the song.

1. **Copy.** Save the song and close it. Use a fresh, empty folder for the copies inside the chosen project folder, outside the source package. After copying, open the copy and verify its full path before editing.

   ```bash
   cp -c song.logicx/Alternatives/000/ProjectData /path/to/project/copies/before
   cp -c -R song.logicx /path/to/project/copies/frame.logicx
   ```

   The first file is there to see in step 10 that the song has not changed.
2. **Empty it.** `Track` → `Unhide All Tracks`. `Edit` → `Select` → `All`, look, `Edit` → `Delete`. `Track` → `Delete Unused Tracks`; the selected row and `Stereo Out` stay. In the browser under `Project`, select one file as [above](#remove-unused-sound), then all, and delete them.
3. **Import the frame.** Under `All Files`, select the song (do not open it) and press `Import…`. Mark `I/O` for the tracks to keep and `Automation` for the folders, each with a drag of 1 to the right, then `Add`. Names, icons, colours, folders and mutes come along; instruments, effects and regions do not. **`I/O` brings fader and pan too.** Delete the row that was left from step 2.
4. **Names.** Open the folders, see in the channel that no row has an instrument, effect or send, and take words of the old song out of the names.
5. **Values.** `Mix` → `Delete Automation` → `Delete All Track Automation`. Unfold all folders, and set every fader to 0.0 and every pan to the middle.
6. **History.** `Edit` → `Delete Undo History` → `Delete`, save, and close. The history holds the settings of the old song. Then, inside the copy only (read the path before you press Return):

   ```bash
   rm -r "/path/to/project/copies/frame.logicx/Media" "/path/to/project/copies/frame.logicx/Alternatives/000/Project File Backups"
   plutil -remove ExternalRecordPath "/path/to/project/copies/frame.logicx/Resources/ProjectInformation.plist"
   ```

   `ExternalRecordPath` is the folder for recordings. It still points into the old song.
7. **Check.** No script looks into an empty project. Open the copy again, unfold and unhide everything, and see in the mixer: no instrument, effect or send, every fader at 0.0, every pan in the middle, nothing on `M` and `S` that should not be there. See that there are no regions, that `Edit` → `Undo History` is empty, and that the browser lists no sound under `Project`. Read the names of the tracks for words of the old song.
8. **Put it in place** with `cp -R` into `~/Music/Audio Music Apps/Project Templates/`.
9. **Try it.** `File` → `New from Template…` → `My Templates` → `Choose`. See all rows, and `Project` as the folder under `File` → `Project Settings` → `Recording…`. Close it without a change. If a window asks whether to save, the user presses `Delete`. Remove the empty `Autosave` folder that may be inside the template now (`rmdir`).
10. **See that the song has not changed** before you open it again. Delete copy and `before` only when this prints `same`:

    ```bash
    cmp song.logicx/Alternatives/000/ProjectData /path/to/project/copies/before && echo same
    ```

**Begin a song with it:** check the [agreed sample rate](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate), then choose it under `My Templates`, set tempo, key, metre and sample rate below (they show the values of the old song; changing them there is not verified), press `Choose`, then [save under a new name and verify the folder](#set-up-a-project) before editing. Delete rows one by one with `Delete Track`. `Delete Unused Tracks` would remove all empty rows.
