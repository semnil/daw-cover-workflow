# DAW cover workflow

[日本語](README.ja.md)

Use this workflow to recreate a backing track and a guide melody for vocal practice in a digital audio workstation (DAW).

- **A skill for Claude Code, Codex and Grok.** [`skills/daw-cover-workflow/`](skills/daw-cover-workflow/SKILL.md) guides the assistant from source separation to file delivery. It explains when to ask the user for a decision. The included scripts check local audio and MIDI files for missing or extra notes, pitch errors, level, stereo width, note timing and clashes with the key.
- **Background knowledge.** [`docs/en/`](docs/en/README.md) introduces beginners to terminology, production stages, sound design, recording vocals, mixing and listening comparisons. Each entry cites its sources and distinguishes how closely they agree from the type of evidence they provide.

The assistant helps with preparation and measurement. It can also operate the interface when screen controls are available. The user listens and decides which version to use.

## How a song goes

```mermaid
flowchart TD
    subgraph first["Before the backing"]
        direction LR
        rights["1. Rights"] --> tempo["2. Tempo<br>and sections"] --> guide["3. Guide<br>melody"]
    end
    first --> backing["4. Backing with<br>the sounds of<br>the DAW only"]
    backing --> try{{"Try other sounds<br>for some parts?"}}
    try -- yes --> sounds["5. Compare<br>those parts with<br>other sounds"]
    try -- no --> package["6. Package for<br>the singer"]
    sounds --> package
    package --> singer["7. Singer,<br>conditions, key"]
    singer --> settled
    subgraph settled["Each only when it is needed"]
        direction LR
        change["Change<br>the key"] --> waiting["5. Compare the<br>parts that<br>waited for it"] --> again["Hand over<br>again"]
    end
    settled --> later
    subgraph later["Not tried with this skill yet"]
        direction LR
        record["8. Record, clean<br>and tune<br>the voice"] --> mix["9. Mix,<br>then master"] --> publish["10. Publish"]
    end
    classDef optional stroke-dasharray: 5 5
    class sounds,change,waiting,again optional
```

A dashed box is done only when it is needed: the key is changed only for a singer who needs another one, and files are handed over again only when their sound changed and the user agrees. Whether to try other sounds is decided by the user at the end of stage 4: it depends on the parts that still need work, on the instruments that the user owns, and on the key. Parts can wait until the key is settled in stage 7, and are then compared in that key. The numbers are those of the [table in the skill](skills/daw-cover-workflow/SKILL.md#stages-of-a-song), which says when each stage ends and when to go back.

## What you need

| Needed for | Software |
|---|---|
| The song itself | Any DAW |
| The skill | Claude Code 2.1.275 or later, Codex CLI (installation and skill discovery tested with 0.177.3), or Grok (plugin install and skill discovery tested with 2.0.31) |
| All scripts | Python 3 (standard library only) and [FFmpeg](https://ffmpeg.org/) |
| `check_original.py`, `rebuild_blind.py`, `check_space.py` | macOS |
| Letting the assistant operate the screen | Claude Code, desktop Codex, or Grok with the screen tools of that session. Otherwise, operate the screen yourself. See [what was checked](skills/daw-cover-workflow/references/screen.md#codex-on-a-mac). Screen control with Grok is still difficult: see [Grok on a Mac](skills/daw-cover-workflow/references/screen.md#grok-on-a-mac) |
| Finding out what a voice says | `whisper-cli` from [whisper.cpp](https://github.com/ggml-org/whisper.cpp) and one of its models |

The tests of the scripts run on macOS and Linux. Windows was not tried, and `run_checks.py` cannot run there.

None of this software is part of the repository. Each has its own licence: FFmpeg comes under the LGPL or the GPL, depending on the build.

## Install the skill in Claude Code

This repository is a plugin marketplace for Claude Code, Codex and Grok. Run this in a terminal, or use the Claude Code command for [your DAW](#use-it-with-your-daw) instead.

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

## Install the skill in Grok

Run this in a terminal. If [your DAW](#use-it-with-your-daw) has a plugin, run its Grok command next.

```bash
grok plugin marketplace add semnil/daw-cover-workflow
grok plugin install daw-cover-workflow --trust
grok plugin list
```

Check that the last command lists the common plugin. Start a new Grok session in the folder for your song and use `/daw-cover-workflow`. To update later, run `grok plugin marketplace update daw-cover-workflow`, then `grok plugin update daw-cover-workflow`. Screen control with Grok is still difficult: see [Grok on a Mac](skills/daw-cover-workflow/references/screen.md#grok-on-a-mac). Operate the screen yourself when a click does not change the control. Importing this repository in the Agents Window was not tried.

The documents and the scripts need no AI assistant: clone the repository, and run a script with `--help`.

## Use it with your DAW

The skill names the operations that a DAW has to offer, such as turning one track into sound, and does not say which menu they are in. [`references/daw.md`](skills/daw-cover-workflow/references/daw.md) lists them. Before the first song, find each of them in the manual of your DAW and write its name into the notes of your project.

If a dedicated skill is available for your DAW, it lists the menus and limitations for each operation. Run only the command for your assistant.

- **Logic Pro:** [`daws/logic-pro/`](daws/logic-pro/README.md)

  Claude Code (installs both skills)

  ```bash
  claude plugin install daw-cover-workflow-for-logic-pro --marketplace semnil/daw-cover-workflow
  ```

  Codex (install the common skill first)

  ```bash
  codex plugin add daw-cover-workflow-for-logic-pro@daw-cover-workflow
  ```

  Grok (install the common skill first)

  ```bash
  grok plugin install daw-cover-workflow-for-logic-pro --trust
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

  Grok (install the common skill first)

  ```bash
  grok plugin install daw-cover-workflow-for-studio-pro --trust
  ```

Every other DAW can get a folder of its own under `daws/`. [Skills for single DAWs](skills/daw-cover-workflow/references/daw.md#skills-for-single-daws) says how to write one.

## Limits

- A whole song was made with one DAW only. For another, its own page says which steps were tried. Everything else is not verified.
- The steps are written for songs in 4/4 with a constant tempo. The skill names the scripts that depend on it.
- Most thresholds come from parts approved by ear for a single song. Each script identifies any thresholds chosen without checking audio. For a different song, first run the script on a part you have approved by ear and verify that it passes.
- No script reads or writes the notes, instruments or settings inside the project of a DAW; those are compared on the screen.
- A song has rights of its own. Before you publish a cover, find out who manages the rights of the composition where you live. Never put the original recording, or a sound separated from it, into the finished work.

## Tests

```bash
python3 -m unittest discover -s tests
python3 -m unittest discover -s daws/logic-pro/tests
python3 -m unittest discover -s daws/studio-pro/tests
```

The test code generates the audio and MIDI files it needs. The tests use no recordings of existing songs or content supplied with a DAW.

## Licence

The documentation and scripts are available under the [MIT licence](LICENSE). The documentation was researched and written with AI assistance. It summarizes the sources without reproducing or translating their prose. Rights to the linked materials remain with their respective rights holders.

The respective rights holders retain their rights to product names. This project is independent of the companies that supply the products mentioned here.
