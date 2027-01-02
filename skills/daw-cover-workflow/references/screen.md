# Operate the screen

Read this in full directly before you operate a DAW, and before you decide to give the user a list of steps instead. Read the [skill of the DAW](daw.md#skills-for-single-daws) too. Check which tools this session offers. A terminal that runs the scripts may have no access to the screen.

For project dialogs, compare the full path with the [chosen project folder](start.md#choose-the-project-folder) before confirming. Check the saved location again before importing anything. A matching name alone is insufficient.

## Take over the screen

Use the mode available in this session for every screen step, including screenshots and checks before export. If you cannot see a state, ask the user to verify it. Apply display placement instructions only when the user has chosen a display and it is available. Follow platform examples only where the named controls exist.

- **No screen tools or no permission.** Give one step at a time. Name the control and the result to check. Wait for that result before relying on it. You can still measure files the user exports locally.
- **Read access.** Identify the project and window. Check the current selection and the state of playback and recording. Report only what you can see. Leave changes to the user.
- **Input available.** Say what you will touch and for how long. Wait for permission before sending input. If the target or focus is unclear, stop. Judging by ear stays with the user.

The [checks before input](#before-you-type-or-press) apply to each assistant. Use the instructions for your own tools below. A command returning successfully does not prove the screen changed.

### Codex on a Mac

When Computer Use provides `cua`, check the running apps with `cua.listApps()` before calling `cua.getApp(name)`. The latter can launch the app. Use the returned app object to read the accessibility tree (the controls and their values) and the screenshot with `app.getAXStateAndScreenshot()`. If tools differ, use only what the current session documents.

- Use the current control index for `app.click(index)`. For a drag, take both points from the current screenshot. After each action, use `app.getAXState()` to check the result before choosing the next target. After a screenshot alone, request a full tree with `app.getAXState({disableDiffing: true})` before using indexes. Discard old indexes and coordinates.
- For text, verify focus first, then use `app.typeText(text)`. Read the text back before a separate confirmation. For a named editable field you can use `app.setValue(index, text)` and read it back. A shortcut, a menu command or a drag can change the project. If you cannot verify the effect, stop and ask the user to check it before continuing.
- Do not assume that a background action, clipboard restriction or tool response described for Claude applies to Codex. See the DAW's screen page for what was tried. Other screen actions are not verified.

### Grok on a Mac

Screen control with Grok is still at a difficult stage. Use the screen tools of this session only when they are offered. After every action, read the control again. A tool that returns success does not prove that the screen changed.

When this session offers Computer Use, list the running apps with `computer_apps`. Read the accessibility tree with `computer_app_state` and take a screenshot with `computer_screenshot`. Click with `computer_click` on that app. If tools differ, use only what the current session documents.

- A capture of one window can report that the window is covered while a capture of the display shows it. Use the display capture and the values in the tree.
- An action aimed at one app does not move the real pointer. A pointer drawn on the capture is not the real pointer.
- Do not send a click from the terminal with `CGEventPost` or another tool that posts mouse events, unless that process is allowed to control the Mac. Without that permission the pointer stays where it was, and the DAW does not change.
- See the DAW's screen page for what was tried. Other screen actions are not verified.
- When a click does not change the control, stop. Give the user one step at a time.

### Claude Code on a Mac

These observations come from one DAW. With a new DAW, check background input on a disposable project with permission and record the results in the project notes.

Start with the **background tools** (`app_click`, `app_drag`, `app_menu`, `app_type` and so on): the user can go on using the Mac. **Full-screen tools** (`computer_batch` and so on) take the screen away. Collect what only they can do, ask once, do it in one go, and give the screen back at once.

**Do not take the full screen only to be faster.** Waiting for permission takes longer than it saves, and a long batch can go wrong without anybody seeing it.

**A result `ok` does not mean that something happened.** Take a screenshot after every action whose effect you need.

- **Menus** are safer than letter shortcuts: a shortcut may not arrive in the background. Look for the same command with `app_menu`.
- **Cut and paste** need the full screen, because the clipboard is closed to background tools. Drag instead.
- **Undo:** choose the item in the menu by its full name. Do not press an undo whose name you cannot read.
- **Idle time of the user.** `ioreg -c IOHIDSystem | awk '/HIDIdleTime/ {print $NF/1000000000; exit}'` prints the seconds since the last key or mouse move. While the user is typing, do not open lists with a search field and send nothing that is answered with `delivered via raw input`: the user's letters can end up in the DAW.

#### Windows

- Read `bounds` with `app_list_windows` before you press anything in a new window. When it is not on the display that the user wants, follow the rule in the notes of the project. If there is none, ask once whether small windows that close at once may stay where they are.
- Windows opened with background tools can appear on another display. Windows opened with full-screen tools appear on the display that you chose with `switch_display`. Its name is written in the language of the Mac.
- A window of the system for opening and saving (`belongs to a different process`) cannot be pressed in the background.
- To move a window you need the full screen: press on the title, wait a second, move by 10, look, switch the display, take a screenshot there, move, wait, release. Without the waits the move is refused. If it stops halfway, go back to the first display and release the button.
- Close a window when you have finished with it.

### Read solo and mute of all tracks

Scroll to the top, take a screenshot, enlarge it, then scroll on until the end, without leaving a row out. Inspect parent folders and hidden tracks before counting. A muted parent can silence a track that looks enabled. Check region and track mutes separately. Count the tracks that actually play, excluding folder rows and silenced children. Restore the intended visibility afterwards.

## Before you type or press

When many actions are sent at once and one of them misses, the rest goes to wrong places. In a DAW, letters that miss a field can work as shortcuts. **Cut the batch where the next step depends on what you see.** Send together only what does not depend on it, and read all names at the end.

### Type

1. Press the field, take a screenshot, and see the cursor in it. In Claude Code, use `target: focused` only then. `No elements matched` for a field can mean that it is not open: do not type before you see the cursor.
2. Check the destination. In a Claude Code input response, `AXTextField` means that the text is in a field. `AXWindow` means that it went to the window, where letters can be shortcuts: stop playback and recording at once, and see [When something went wrong](#when-something-went-wrong).
3. Remove old text and unfinished input of an input method first.
4. Enlarge and read the text before you confirm it.
5. In Claude Code, navigate file windows one folder at a time and check each screenshot. In Codex on a Mac, use the path field of the Go to Folder sheet only when you can identify it. Read back the path before confirming, then check the actual destination in the file dialog. Never accept a replacement prompt without permission.

### Press

1. After a change of window, take the screenshot in a message of its own. In Claude Code, coordinates in one batch refer to the picture before it.
2. Read name and number of what is selected before you cut, delete, move or add an effect. Old selections can stay.
3. Read on or off before you press a switch. Find out once how "on" looks in this DAW.
4. After an error such as `cannotComplete`, look before you press again. The window may have opened.
5. Do not leave several windows open that look alike.
6. Take a screenshot of an opened list before you press in it. The entries can move.
7. Read the name of the channel and write down the number before you drag a fader. The undo list may not hold it.

### Save, import, export

Windows can remember the last values, or forget them after a restart. Read tempo, switches, start and end, folder, file name and file type before you confirm.

### When something went wrong

1. Stop the sequence. Check the active project and take a screenshot. If you started an unintended recording, stop it and check its name before undoing it. Look whether its file stayed in the project.
2. Identify any unexpected dialog before dismissing it. If the effect is unclear, stop and ask.
3. Undo step by step, reading each name, and see in a screenshot that it is back. Do not save before.
4. At the end of each piece of work, see that no switch is on that nobody pressed: solo, record, metronome.
