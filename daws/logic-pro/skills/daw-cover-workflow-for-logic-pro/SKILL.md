---
name: daw-cover-workflow-for-logic-pro
description: >-
  Find the menus, windows, instruments and effects used by daw-cover-workflow in Logic Pro on Mac.
  This guide covers product-specific controls and changes that occur without a warning. Use it with daw-cover-workflow for the workflow, measurements and user decisions.
  Read it first whenever a backing track, a guide melody or a cover of a song is made in Logic Pro, and before any click, drag or key there:
  split a song with Stem Splitter, turn audio into MIDI with Flex Pitch, import MIDI or sound, switch between tracks with solo, bounce in place,
  export tracks, regions, MIDI or the song, save and load settings, remove unused audio, tidy a project, make a template.
  Triggers: Logic Pro, .logicx, Flex Pitch, Stem Splitter, Track Stack, Bounce in Place, Stereo Out, ES2, Sampler, Stereo Delay, Kontakt in Logic Pro.
  Not for: other DAWs.
---

# Logic Pro for the DAW cover workflow

The [general skill](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md), `daw-cover-workflow`, tells what to do and when, what to measure and what to ask. It names what a DAW has to do, and not where that is. This skill has the same names and tells where it is in Logic Pro. You need both.

## Before the first step

1. Find the common skill in the list by its exact name, `daw-cover-workflow` or `daw-cover-workflow:daw-cover-workflow` in a plugin listing. In Codex and Grok, installing this part alone leaves out the common skill. If it is missing, explain which checks are unavailable and offer the [installation steps](https://github.com/semnil/daw-cover-workflow/blob/main/README.md). Wait for it before starting the combined workflow.
2. Read the general skill by its listed name, then continue here. If it sent you here, it is already loaded.
3. Before starting or resuming a song, follow the common [project folder check](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-folder). Before creating a project, importing, converting or separating audio, follow the [sample rate decision](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate).
4. Directly before the first click, key or drag, read [Operate the screen](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md) of the general skill, then [the screen of Logic Pro](references/screen.md).

The links to the general skill lead to GitHub. When it is installed, open the same file in its folder instead.

## What to read

| What comes next | Page |
|---|---|
| Any click, key, drag or window | [Screen](references/screen.md), in full |
| Set up a project, shift the start, split a song, turn sound into notes, put notes or sound in, save and go back | [Operations](references/operations.md), the heading of the same name |
| Copy or group tracks, switch between rows, loop a range, hide rows | [Operations](references/operations.md) |
| Mark passages for listening before saving a draft | [Mark passages for listening](references/operations.md#mark-passages-for-listening) |
| Bounce one track, export the parts, the song or the notes | [Operations](references/operations.md) |
| Set fader and pan, fade the whole song, transpose the notes | [Operations](references/operations.md) |
| Remove unused sound, tidy the project, make a template | [Operations](references/operations.md) |
| Change an instrument, save or load a setting, load a sound library, play short sounds from keys, add an effect, delay left and right, list the sounds there are | [Instruments and effects](references/instruments.md) |
| Background: what the documents of Apple say about a function, what it shares with others and what cannot be undone | [Names and limits](https://github.com/semnil/daw-cover-workflow/blob/main/daws/logic-pro/docs/en/names-and-limits.md) |

## Scripts

| Script | What it does |
|---|---|
| `take_bounce.py` | waits for the sound of a track that was just bounced in place and copies it out, never an older one |
| `project_audio.py` | reports file references in the saved project. It cannot check other uses or delete files |

- Neither changes the project. No script reads or writes its notes, instruments or settings: compare those on the screen. The scripts need Python 3; `take_bounce.py` also needs FFmpeg.
- `python3 scripts/NAME.py` starts in the folder of this skill. Write the places of your own files in full.
- **The other scripts belong to the general skill.** A command that calls one sets `general` to the folder of that skill first. Write the folder that was shown when that skill was loaded: it differs from computer to computer and changes with an update. Do not go there from this folder with `..`: the two are installed apart from each other.
- Exit status: 0 passed, 1 something was found, 2 it could not be measured. 2 does not mean passed.

## What was tried

The Claude Code steps were tried in Logic Pro 13 on a Mac with a Japanese interface. See [Codex on a Mac](references/screen.md#codex-on-a-mac) for the separate Codex checks. See [Grok on a Mac](references/screen.md#grok-on-a-mac) for the separate Grok checks. The English labels come from the manual. Neither the labels nor the steps have been verified in the English interface. "Not verified" marks steps not tested on screen for this project. An update of Logic Pro can move a menu or change the folder of a project: when something is not where a page says, look it up in the [Logic Pro User Guide](https://support.apple.com/guide/logicpro/welcome/mac).
