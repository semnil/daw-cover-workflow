# Studio Pro: the screen

Read this directly before you operate Studio Pro, after [Operate the screen](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md), which holds the rules that do not depend on one DAW. Use the section for your assistant, then continue at [Window placement and visibility](#window-placement-and-visibility). These steps were tried on a Mac with the Japanese interface of Studio Pro 8.2.2. Where an operation is in the menus is in [operations.md](operations.md) and [instruments.md](instruments.md). Screen control with Grok is not verified.

## Codex on a Mac

1. **Identify the session.** The accessibility tree can show the menus, window title and file path while leaving out the tracks. Read the selected rows, playhead and switches in a fresh screenshot. After opening, selecting, duplicating or extracting an instrument track, check for automatic record enable and monitoring. Turn off any you just triggered unintentionally before playback.
2. **Use menus first.** Click the menu by its current index, read the tree again and check that the item is enabled. Repeat for a submenu. Check the result on screen. A right-click menu can appear in a separate window. If a click only highlights an item, use the arrows and press Return only with the right item highlighted.
3. **After `AXError.failure`, check what changed before retrying.** Clicks by position, drags and scrolling can fail. Check focus and use the menu or Tab and arrows where possible. The full screen of Studio Pro makes some controls answer. Dialogs can still refuse clicks. Read new positions after any window change and restore the previous view afterwards.
4. **Check the destination twice.** Start with the [folder chosen by the user](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-folder). In `New Session`, press the folder button right after opening the dialog from the menu: later it can refuse. In the Mac file chooser press Command-Shift-G, identify the path field, set and read back the path, then check the selected folder in the chooser and again in Studio Pro. Cancelling a change can leave the previous folder in effect.
5. **Confirm once.** Check the name, folder and settings. Finish any text conversion first. If Return leaves the same `New Session` dialog open, check for a warning or an active edit before trying keypad Enter (`KP_Enter`). Read the saved `.song` path and verify its folder against the choice before importing anything.
6. **Check the active app.** Finder can come forward after export. Select Studio Pro again and verify the session. To quit, use the app menu and check `isRunning` with `cua.listApps()`. Do not query the closed window or call `cua.getApp` to check for exit.

## Claude Code on a Mac

### What works in the background

- the items of the menus, by their path, such as saving, bouncing, and opening an export window
- selecting a track by its name, scrolling, ticking a box, reading the screen

**These do not work in the background:**

- dragging: files, instruments, effects, tracks and points
- lists that open after a press, and the menus of a right click
- typing. The characters go to the window and work as shortcuts: they change the tool, start a recording, or duplicate a track
- the window of `New Session`. It is treated like a window for opening files, and every press is refused

Collect these steps, ask for the full screen once and say for how long, and give it back at once.

### With the full screen

- **First letter.** In the search field of the browser, the first typed letter can come out as another one. Select all, press the first letter as a key, and type the rest. Read the field before you go on.
- **Numbers open with a double click** at the faders and at some knobs. At the panner and at `Beats` of `Beat Delay` that did not work. See the cursor in the field before you type. After a miss, look which tool is selected and take the arrow again.
- **A part has two halves.** With the usual tool, a press on the upper half selects a range or moves the playhead, and a press on the lower half selects the part and drags it. A selected part has a white frame.
- **A press on an item of a right-click menu** sometimes only colours it. Look, and press again when the menu is still open.
- **Before you drag a track,** see that no other row is selected. A selected folder comes along.
- **Before you delete,** see where the last press was. With a file selected in the browser, a delete means the file on the disk.
- Dragged files and events stay where you let go. Read the position in the small display, or move them to the playhead afterwards.
- **After an export the Finder is in front.** Bring Studio Pro to the front before the next step, or it is refused.
- Command and Q is refused by the tools: quit with the item in the menu of the app.

## Window placement and visibility

- `New Session` and the export windows can open on another display. An export window that was moved once opens at its new place the next time. Moving `New Session` between displays is not verified.
- The windows of instruments and effects lie over the tracks. Close each one after use.
- `New Session` and the start page show the name of the user. Leave them out of pictures that others will see.

## Before an export

Take a screenshot and read all of these:

- **every `S` and `M`.** A red `M` on all rows but one means that a solo is on, perhaps in a hidden track. [Take all solos off](operations.md#switch-between-rows), then read `M`.
- the metronome in the transport bar
- the original and its stems: muted, or not ticked in the list of `Export Stems`
- in the window: folder, name, format, `Export Range` with its length, `Auto Tail`, publishing

## Leave alone

- the items named after Moises, and the assistant that answers questions: they send sound or data of the session to a server ([names and limits](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/names-and-limits.md#separation-and-assistants))
- the tabs for cloud services and shops, `Backup and Restore`, and every choice under publishing
- windows for signing in, for a licence, or for an update: tell the user, and wait
