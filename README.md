# DAW cover workflow

[日本語](README.ja.md)

A way to rebuild the backing track and the guide melody of an existing song in a DAW (music production software), so that people can sing over it. It holds two things:

- **A skill for Claude Code and Codex.** [`skills/daw-cover-workflow/`](skills/daw-cover-workflow/SKILL.md) tells an AI assistant what to do, what to measure and what to ask, from the first separated sound to the finished files. Its scripts measure sound and MIDI files on your own computer: missing and extra notes, wrong pitch, level, stereo width, the start and the end of notes, clashes with the key.
- **Background knowledge.** [`docs/en/`](docs/en/README.md) explains the terms, the order of the work, sound design, vocals, mixing and listening comparisons for a reader who starts from zero. Every item names its sources and says how strong they are.

The person listens and decides. The assistant prepares, measures and operates.

## What you need

| Needed for | Software |
|---|---|
| The song itself | Any DAW |
| The skill | Claude Code 2.1.275 or later, or Codex CLI (installation and skill discovery tested with 0.177.3) |
| All scripts | Python 3 (standard library only) and [FFmpeg](https://ffmpeg.org/) |
| `check_original.py`, `rebuild_blind.py`, `check_space.py` | macOS |
| Letting the assistant operate the screen | Claude Code or desktop Codex with Computer Use. Otherwise, operate the screen yourself. See [what was checked](skills/daw-cover-workflow/references/screen.md#codex-on-a-mac) |
| Finding out what a voice says | `whisper-cli` from [whisper.cpp](https://github.com/ggml-org/whisper.cpp) and one of its models |

The scripts were run on macOS only. `run_checks.py` cannot run on Windows.

None of this software is part of the repository. Each has its own licence: FFmpeg comes under the LGPL or the GPL, depending on the build.

## Install the skill in Claude Code

This repository is a plugin marketplace for Claude Code and Codex. Run this in a terminal, or use the Claude Code command for [your DAW](#use-it-with-your-daw) instead.

```bash
claude plugin install daw-cover-workflow --marketplace semnil/daw-cover-workflow
```

In a session of Claude Code, type `/plugin` instead of `claude plugin`. The skill is then offered in every project. To update later, run `claude plugin marketplace update daw-cover-workflow`, then `claude plugin update daw-cover-workflow@daw-cover-workflow`, and restart Claude Code. A plugin for one DAW needs an update command of its own.

## Install the skill in Codex

Run this in a terminal. If [your DAW](#use-it-with-your-daw) has a plugin, run its Codex command next.

```bash
codex plugin marketplace add semnil/daw-cover-workflow
codex plugin add daw-cover-workflow@daw-cover-workflow
codex plugin list --marketplace daw-cover-workflow
```

Check that the last command shows `installed, enabled` for the common plugin. Start Codex CLI in the folder for your song and use `/skills` to select `daw-cover-workflow:daw-cover-workflow`. To update later, run `codex plugin marketplace upgrade daw-cover-workflow`. To use Computer Use, open the project in desktop Codex and check that the skills and screen tools are available there.

The documents and the scripts need no AI assistant: clone the repository, and run a script with `--help`.

## Use it with your DAW

The skill names the operations that a DAW has to offer, such as turning one track into sound, and does not say which menu they are in. [`references/daw.md`](skills/daw-cover-workflow/references/daw.md) lists them. Before the first song, find each of them in the manual of your DAW and write its name into the notes of your project.

A skill for one DAW takes over this part. It lists the same operations with the menus and the peculiarities of that DAW. Use only the command for your assistant.

- **Logic Pro:** [`daws/logic-pro/`](daws/logic-pro/README.md)

  Claude Code (installs both skills)

  ```bash
  claude plugin install daw-cover-workflow-for-logic-pro --marketplace semnil/daw-cover-workflow
  ```

  Codex (install the common skill first)

  ```bash
  codex plugin add daw-cover-workflow-for-logic-pro@daw-cover-workflow
  ```

- **Studio Pro:** [`daws/studio-pro/`](daws/studio-pro/README.md)

  Claude Code (installs both skills)

  ```bash
  claude plugin install daw-cover-workflow-for-studio-pro --marketplace semnil/daw-cover-workflow
  ```

  Codex (install the common skill first)

  ```bash
  codex plugin add daw-cover-workflow-for-studio-pro@daw-cover-workflow
  ```

Every other DAW can get a folder of its own under `daws/`. [Skills for single DAWs](skills/daw-cover-workflow/references/daw.md#skills-for-single-daws) says how to write one.

## Limits

- A whole song was made with one DAW only. For another, its own page says which steps were tried. Everything else is not verified.
- The steps are written for songs in 4/4 with a constant tempo. The skill names the scripts that depend on it.
- Most limits inside the scripts come from the accepted sound of one song. A few were chosen without a sound to check them against, and the script says so. Run a script on a part that you have accepted by ear, and see it pass, before you trust it on a new song.
- No script reads or writes the notes, instruments or settings inside the project of a DAW; those are compared on the screen.
- A song has rights of its own. Before you publish a cover, find out who manages the rights of the composition where you live. Never put the original recording, or a sound separated from it, into the finished work.

## Tests

```bash
python3 -m unittest discover -s tests
python3 -m unittest discover -s daws/logic-pro/tests
python3 -m unittest discover -s daws/studio-pro/tests
```

The tests make their own sound and MIDI files. They use no recording and no content of a DAW.

## Licence

[MIT](LICENSE), for the documents and the scripts. The documents were researched and written with an AI assistant, in our own words. The linked sources belong to their owners.

Product names belong to their owners. This project is not connected with any of them.
