# Logic Pro: the screen

Read this directly before you operate Logic Pro, after [Operate the screen](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md), which holds the rules that do not depend on one DAW. The notes on background and full-screen input throughout this skill refer to Claude Code on a Mac with Logic Pro 13. Where an operation is in the menus is in [operations.md](operations.md) and [instruments.md](instruments.md).

## Codex on a Mac

This part was tried with desktop Codex in Logic Pro 13.0.1 with a Japanese interface. Follow the [Codex instructions](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md#codex-on-a-mac), and skip Claude Code tool calls in the operations and instrument pages. In Codex, actions that are not listed here are not verified.

**Read:**

- Check the project name first. The Tracks window, the selected track and region, playback, recording, and the mute and solo controls of visible track headers can be read.
- Read each switch under its own track, not in the channel strip of the inspector. A collapsed stack can hide tracks, so one view does not show the state of the whole project.
- The fader slider and its text field can report different levels. Read the visible value. If they disagree, do not set a new level from the slider alone.

**Act.** The inspector button and the File menu were tried in an open song. Everything else was tried only once or twice, in a new empty project with one audio track and a short test sound. In another project, check the result each time.

- **Inspector button, File menu:** click by index. Indexes change, so read the menu again each time.
- **Mute:** a click on the checkbox by index left it off. See the row and the button in a screenshot, then drag the button one point to the right. The same drag turns it off again. Check both the track header and the checkbox value before you repeat it.
- **Level:** drag the vertical fader in the inspector. A drag on the horizontal volume control left the level unchanged. Check the track name and read the level in decibels again.
- **Rename Track:** after this command the tool reported the focus on a different control. Do not type in that state.
- **Files:** a new empty project, a new audio track, saving a package, importing a local WAVE file, exporting the selected region to a new folder and saving under a new name worked. In the file dialog, check the destination and the file name example before you export. With volume and pan automation excluded and normalization set to overload protection only, the exported test sound matched its input sample for sample. Check your own export.
- **Before a new project:** verify the [chosen folder](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-folder) and check that the user has saved any work they want to keep. Write the current project path, selection and playhead into the project notes. Do not rely on a prompt to keep the old window open.
- **After a close command** a timeout can leave the active window unknown. Do not repeat the command. With permission, open the exact original package from Finder: this brought the Tracks window back. Then check the path, selection, playhead, playback and recording again.

## Grok on a Mac

This part was tried with Grok on a Mac with Logic Pro 13.0.1 and a Japanese interface. Follow the [Grok instructions](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md#grok-on-a-mac), and skip Claude Code tool calls in the operations and instrument pages. In Grok, actions that are not listed here are not verified.

Screen control with Grok is still difficult. Check the value after every action. When it does not change, stop and give the user the step.

**Read:** The Tracks window, its title, the accessibility tree and a screenshot of the display can be read. A capture of the Logic window can report that the window is covered while the display shows Logic in front.

**Act.** One click with `computer_click` on `Quick Help` turned it off: the value went from on to off, and the Quick Help area closed. Earlier presses and clicks on the same button returned success and left it on. Other actions are not verified.

## What works in the background

- **Menus.** Letter shortcuts often do not arrive. Look for the same command with `app_menu`.
- **Several tracks in a row:** in the mixer, start on the empty place just above a name and drag sideways with 5 to 14 points, the last ones close together. Starting on the letters selects nothing. Have all wanted channels visible first: near the edge the mixer scrolls and selects too much. Then read `N selected` in the inspector.
- **Several regions:** make the tracks low so that all fit on the screen, and drag a frame from an empty place.
- **Move a region:** select it, then drag with two points only, from its place to the target. Close plug-in windows first: a target behind a window is not reached, and no error appears. One region at a time.
- **Small moves.** A button that ignores a click can react to a drag of 1 to the right: the power button of a track, the triangle of a folder, `S` and `M` in the track list, check boxes in the import list.
- **`M` in the channel at the left edge.** Select the track, press `M` there. The answer says `most likely did nothing` although it worked. Pressing again takes it back, so look at the screenshot. That answer also stops the rest of an `app_batch`.
- **While the user is typing** ([idle time](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md#claude-code-on-a-mac)), letters that belong to the user can end up in Logic Pro and start a recording. Menus and actions answered with `AXPress on` can go on.

## What needs the full screen

- `Cut` and `Paste` (the clipboard is closed to background tools; drag instead)
- the Return that confirms a number in the mixer (for the volume a [click on the track](operations.md#set-fader-and-pan) does it too), and `Transpose` in the inspector: double-click, type, Return
- `Start` and `End` in the bounce window
- selecting separate tracks with `command` and a click
- the pictures in the window for track icons
- a `Continue` in a warning that lies over a small list
- lists, double clicks and Return inside some plug-in windows, such as Kontakt

## Before you type or press

- In a Claude Code response to a key or text, `AXWindow` means that every letter works as a shortcut: it can copy tracks, open windows, or start a recording. A recording leaves its file in `Media/Audio Files`: identify it and ask before deleting it.
- **Solo and mute are linked.** `S` on a muted row takes `M` away, and `M` returns when `S` goes off. Look before you press an `M` that has returned already.
- **On means filled, not coloured.** An outline or a coloured letter alone is off, for the metronome, for `R` and for `M`.
- Select a track by its name. After a click near a knob, see that no value moved.
- Read `N selected` before you cut, delete, move or add an effect. Old selections stay.

## Read all `M` and `S`

Scroll to the top, take a screenshot, enlarge it, then scroll on until the end. The row numbers must go on without a gap. Count the rows that play and compare with the number of your tracks. Folders, and rows inside a muted folder, do not count. Take all `S` off first and read `M` after that.
