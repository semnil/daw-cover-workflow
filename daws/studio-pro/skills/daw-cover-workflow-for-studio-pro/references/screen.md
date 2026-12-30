# Studio Pro: the screen

Read this directly before you operate Studio Pro, after [Operate the screen](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md), which holds the rules that do not depend on one DAW. Everything here was tried with Claude Code on a Mac, in Studio Pro 8.2.2 with a Japanese screen. **Codex was not tried:** check there what each input does on a session that you can throw away. Where an operation is in the menus is in [operations.md](operations.md) and [instruments.md](instruments.md).

## What works in the background

- the items of the menus, by their path, such as saving, bouncing, and opening an export window
- selecting a track by its name, scrolling, ticking a box, reading the screen

**These do not work in the background:**

- dragging: files, instruments, effects, tracks and points
- lists that open after a press, and the menus of a right click
- typing. The characters go to the window and work as shortcuts: they change the tool, start a recording, or duplicate a track
- the window of `New Session`. It is treated like a window for opening files, and every press is refused

Collect these steps, ask for the full screen once and say for how long, and give it back at once.

## With the full screen

- **First letter.** In the search field of the browser, the first typed letter can come out as another one. Select all, press the first letter as a key, and type the rest. Read the field before you go on.
- **Numbers open with a double click** at the faders and at some knobs. At the panner and at `Beats` of `Beat Delay` that did not work. See the cursor in the field before you type. After a miss, look which tool is selected and take the arrow again.
- **A part has two halves.** With the usual tool, a press on the upper half selects a range or moves the playhead, and a press on the lower half selects the part and drags it. A selected part has a white frame.
- **A press on an item of a right-click menu** sometimes only colours it. Look, and press again when the menu is still open.
- **Before you drag a track,** see that no other row is selected. A selected folder comes along.
- **Before you delete,** see where the last press was. With a file selected in the browser, a delete means the file on the disk.
- Dragged files and events stay where you let go. Read the position in the small display, or move them to the playhead afterwards.
- **After an export the Finder is in front.** Bring Studio Pro to the front before the next step, or it is refused.
- Command and Q is refused by the tools: quit with the item in the menu of the app.

## Windows

- `New Session` and the export windows can open on another display. An export window that was moved once opens at its new place the next time; `New Session` was not tried again.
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
