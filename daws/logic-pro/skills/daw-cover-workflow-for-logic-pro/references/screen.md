# Logic Pro: the screen

Read this directly before you operate Logic Pro, after [Operate the screen](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md), which holds the rules that do not depend on one DAW. Everything here was done in Logic Pro 13 on a Mac, with the computer use tools of Claude; what was not tried is marked "not verified". Where an operation is in the menus is in [operations.md](operations.md) and [instruments.md](instruments.md).

## What works in the background

- **Menus.** Letter shortcuts often do not arrive. Look for the same command with `app_menu`.
- **Several tracks in a row:** in the mixer, start on the empty place just above a name and drag sideways with 5 to 14 points, the last ones close together. Starting on the letters selects nothing. Have all wanted channels visible first: near the edge the mixer scrolls and selects too much. Then read `N selected` in the inspector.
- **Several regions:** make the tracks low so that all fit on the screen, and drag a frame from an empty place.
- **Move a region:** select it, then drag with two points only, from its place to the target. Close plug-in windows first: a target behind a window is not reached, and no error appears. One region at a time.
- **Small moves.** A button that ignores a click can react to a drag of 1 to the right: the power button of a track, the triangle of a folder, `S` and `M` in the track list, check boxes in the import list.
- **`M` in the channel at the left edge.** Select the track, press `M` there. The answer says `most likely did nothing` although it worked. Pressing again takes it back, so look at the screenshot. That answer also stops the rest of an `app_batch`.
- **While the user is typing** ([idle time](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md#take-over-the-screen)), letters that belong to the user can end up in Logic Pro and start a recording. Menus and actions answered with `AXPress on` can go on.

## What needs the full screen

- `Cut` and `Paste` (the clipboard is closed to background tools; drag instead)
- the Return that confirms a number in the mixer, and `Transpose` in the inspector: double-click, type, Return
- `Start` and `End` in the bounce window
- selecting separate tracks with `command` and a click
- the pictures in the window for track icons
- a `Continue` in a warning that lies over a small list
- lists, double clicks and Return inside some plug-in windows, such as Kontakt

## Before you type or press

- In the answer to a key or text, `AXWindow` means that every letter works as a shortcut: it can copy tracks, open windows, or start a recording. A recording leaves its file in `Media/Audio Files`: look what it is, then delete it.
- **Solo and mute are linked.** `S` on a muted row takes `M` away, and `M` returns when `S` goes off. Look before you press an `M` that has returned already.
- **On means filled, not coloured.** An outline or a coloured letter alone is off, for the metronome, for `R` and for `M`.
- Select a track by its name. After a click near a knob, see that no value moved.
- Read `N selected` before you cut, delete, move or add an effect. Old selections stay.

## Read all `M` and `S`

Scroll to the top, take a screenshot, enlarge it, then scroll on until the end. The row numbers must go on without a gap. Count the rows that play and compare with the number of your tracks. Folders, and rows inside a muted folder, do not count. Take all `S` off first and read `M` after that.
