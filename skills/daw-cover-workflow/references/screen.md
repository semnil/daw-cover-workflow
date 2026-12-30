# Operate the screen

Read this in full directly before you operate a DAW, and before you decide to give the user a list of steps instead. It holds what does not depend on the menus of one DAW, for the computer use tools of Claude on a Mac. It was tried with one DAW only: when something behaves in another way, write that into the notes of the project. What the screen of one DAW does with these tools is in the [skill of that DAW](daw.md#skills-for-single-daws): read that too. When there is none, try once at the beginning whether a menu, a click, a drag and typed text arrive in the background, and write the result into the notes of the project.

## Take over the screen

Before you write steps for the user to do, offer to do them yourself once you have permission. Say what you will touch and for how long. Judging by ear stays with the user.

Start with the **background tools** (`app_click`, `app_drag`, `app_menu`, `app_type` and so on): the user can go on using the Mac. **Full-screen tools** (`computer_batch` and so on) take the screen away. Collect what only they can do, ask once, do it in one go, and give the screen back at once.

**Do not take the full screen only to be faster.** Waiting for permission takes longer than it saves, and a long batch can go wrong without anybody seeing it.

**A result `ok` does not mean that something happened.** Take a screenshot after every action whose effect you need.

- **Menus** are safer than letter shortcuts: a shortcut may not arrive in the background. Look for the same command with `app_menu`.
- **Cut and paste** need the full screen, because the clipboard is closed to background tools. Drag instead.
- **Undo:** choose the item in the menu by its full name. Do not press an undo whose name you cannot read.
- **Idle time of the user.** `ioreg -c IOHIDSystem | awk '/HIDIdleTime/ {print $NF/1000000000; exit}'` prints the seconds since the last key or mouse move. While the user is typing, do not open lists with a search field and send nothing that is answered with `delivered via raw input`: the user's letters can end up in the DAW.

### Windows

- Read `bounds` with `app_list_windows` before you press anything in a new window. When it is not on the display that the user wants, follow the rule in the notes of the project. If there is none, ask once whether small windows that close at once may stay where they are.
- Windows opened with background tools can appear on another display. Windows opened with full-screen tools appear on the display that you chose with `switch_display`. Its name is written in the language of the Mac.
- A window of the system for opening and saving (`belongs to a different process`) cannot be pressed in the background.
- To move a window you need the full screen: press on the title, wait a second, move by 10, look, switch the display, take a screenshot there, move, wait, release. Without the waits the move is refused. If it stops halfway, go back to the first display and release the button.
- Close a window when you have finished with it.

### Read solo and mute of all tracks

Scroll to the top, take a screenshot, enlarge it, then scroll on until the end, without leaving a row out. Count the rows that play and compare with the number of your tracks. Folders, and rows inside a muted folder, do not count.

## Before you type or press

When many actions are sent at once and one of them misses, the rest goes to wrong places. In a DAW, letters that miss a field can work as shortcuts. **Cut the batch where the next step depends on what you see.** Send together only what does not depend on it, and read all names at the end.

### Type

1. Press the field, take a screenshot, and see the cursor in it. Use `target: focused` only then. `No elements matched` for a field can mean that it is not open: do not type before you see the cursor.
2. Read the answer. `AXTextField` means that the text is in a field. `AXWindow` means that it went to the window, where letters can be shortcuts: stop playback and recording at once, and see [When something went wrong](#when-something-went-wrong).
3. Remove old text and unfinished input of an input method first.
4. Enlarge and read the text before you confirm it.
5. In a file window, do not type a path. Go through the folders by pressing, with a screenshot after each.

### Press

1. After a change of window, take the screenshot in a message of its own. Coordinates in one batch refer to the picture before it.
2. Read name and number of what is selected before you cut, delete, move or add an effect. Old selections can stay.
3. Read on or off before you press a switch. Find out once how "on" looks in this DAW.
4. After an error such as `cannotComplete`, look before you press again. The window may have opened.
5. Do not leave several windows open that look alike.
6. Take a screenshot of an opened list before you press in it. The entries can move.
7. Read the name of the channel and write down the number before you drag a fader. The undo list may not hold it.

### Save, import, export

Windows can remember the last values, or forget them after a restart. Read tempo, switches, start and end, folder, file name and file type before you confirm.

### When something went wrong

1. Send nothing more. Take a screenshot. Stop a recording and undo it. Look whether its file stayed in the project.
2. Close windows that you do not know. While one is open, other actions may have no effect.
3. Undo step by step, reading each name, and see in a screenshot that it is back. Do not save before.
4. At the end of each piece of work, see that no switch is on that nobody pressed: solo, record, metronome.
