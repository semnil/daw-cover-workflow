---
name: daw-cover-workflow-for-studio-pro
description: >-
  Find the menus, windows, instruments and effects used by daw-cover-workflow in Studio Pro 8 (formerly Studio One).
  This guide covers product-specific controls and changes that occur without a warning. Use it with daw-cover-workflow for the workflow, measurements and user decisions.
  Read it first whenever a backing track, a guide melody or a cover of a song is made in Studio Pro,
  and before any click, drag or key there: separate stems, extract notes or drums, import MIDI or sound, switch between tracks with solo, bounce a selection,
  export stems, the mixdown or MIDI, save presets, remove unused files, pack folders, make a template.
  Triggers: Studio Pro, Fender Studio Pro, Studio One, .song file, Export Stems, Bounce Selection, Global Transpose, Mai Tai, Presence, Impact, Beat Delay, Mixtool.
  Not for: other DAWs, the mastering page, the show page.
---

# Studio Pro for the DAW cover workflow

The [general skill](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/SKILL.md), `daw-cover-workflow`, tells what to do and when, what to measure and what to ask. It names what a DAW has to do, and not where that is. This skill has the same names and tells where it is in Studio Pro. You need both.

## Before the first step

1. Find the common skill in the list by its exact name, `daw-cover-workflow` or `daw-cover-workflow:daw-cover-workflow` in a plugin listing. In Codex and Grok, installing this part alone leaves out the common skill. If it is missing, explain which checks are unavailable and offer the [installation steps](https://github.com/semnil/daw-cover-workflow/blob/main/README.md). Wait for it before starting the combined workflow.
2. Read the general skill by its listed name, then continue here. If it sent you here, it is already loaded.
3. Before starting or resuming a song, follow the common [project folder check](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-folder). Before creating a project, importing, converting or separating audio, follow the [sample rate decision](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate).
4. Directly before the first click, key or drag, read [Operate the screen](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/screen.md) of the general skill, then [the screen of Studio Pro](references/screen.md).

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
| What an item is called on a Japanese screen; what the maker says about a function; what the licence agreement allows | [Names and limits](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/names-and-limits.md) |

## What goes wrong without a message

| What | Where |
|---|---|
| `Export Range` is still at the loop of another session | [Export the whole song](references/operations.md#export-the-whole-song) |
| Exported parts hold the level of the output, or not, depending on the list | [Export the parts](references/operations.md#export-the-parts) |
| A ticked track without an instrument gives no file | [Export the parts](references/operations.md#export-the-parts) |
| The end of an echo is cut off | [Bounce one track](references/operations.md#bounce-one-track), [Export the parts](references/operations.md#export-the-parts) |
| Tracks from a MIDI file do not follow a change of key | [Transpose the notes](references/operations.md#transpose-the-notes) |
| A MIDI import loses tracks or a MIDI export keeps muted notes | [Put notes or sound in](references/operations.md#a-midi-file), [Export the notes](references/operations.md#export-the-notes) |
| An imported sound lies on top of another one | [Put notes or sound in](references/operations.md#put-notes-or-sound-in) |
| Muting the output takes off every solo | [Switch between rows](references/operations.md#switch-between-rows) |
| A template holds the notes and sounds of the old song | [Make a template](references/operations.md#make-a-template) |

## Scripts

This part has no script of its own. No script reads or writes a session or a preset: compare those on the screen.

- **The scripts belong to the general skill.** A command that calls one sets `general` to the folder of that skill first. Write the folder that was shown when that skill was loaded: it differs from computer to computer and changes with an update. Do not go there from this folder with `..`: the two are installed apart from each other.
- Exit status: 0 passed, 1 something was found, 2 it could not be measured. 2 does not mean passed.

## What was tried

Individual operations were tried on a Mac with the Japanese interface of Studio Pro 8.2.2, most only once.

- **Claude Code** used eight bars of a song for shifting the start, splitting, extracting notes, looping, exporting MIDI and transposing, and a small session with computed sounds for the other steps.
- **Desktop Codex with Computer Use** used generated MIDI and audio for session setup and saving, import, editing, solo and loop, local separation and extraction, transposition, `Mai Tai`, `Beat Delay`, bounces, volume automation and exports. See [Codex on a Mac](references/screen.md#codex-on-a-mac). Recording, online services, deletion, restoring backups, storing presets or templates, loading libraries or external instruments and assigning sampler pads are not verified with Codex. Screen control with Grok is not verified.

**No whole song was made in Studio Pro with this skill.** "Not verified" marks steps not tested on screen for this project. "Stated in the manual" identifies behavior described by the vendor but not independently confirmed here. The English names come from the [manual](https://fenderstudiopromanual.fender.com/en/). An English screen, Windows and Linux are not verified. Check the manual again if a menu moves.
