# DAW cover workflow for Logic Pro

[日本語](README.ja.md)

This guide adapts the [DAW cover workflow](https://github.com/semnil/daw-cover-workflow) to Logic Pro. The common skill uses generic names for the steps to recreate a backing track and guide melody in a digital audio workstation (DAW). This guide maps those steps to Logic Pro menus and explains the limitations of each operation.

- **A skill for Claude Code, Codex and Grok.** [`skills/daw-cover-workflow-for-logic-pro/`](skills/daw-cover-workflow-for-logic-pro/SKILL.md) covers [operations](skills/daw-cover-workflow-for-logic-pro/references/operations.md), [instruments and effects](skills/daw-cover-workflow-for-logic-pro/references/instruments.md) and [screen controls](skills/daw-cover-workflow-for-logic-pro/references/screen.md). The operations and instruments pages follow the headings and order of the [common operations list](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md). The skill includes 2 scripts for working with project files.
- **Names and limits.** [`docs/en/`](docs/en/names-and-limits.md) explains the features of Logic Pro that the [background documents](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/README.md) speak of in general, with [sources](docs/en/sources.md).

## What you need

| Needed for | Software |
|---|---|
| Everything | A Mac with Logic Pro, and the common `daw-cover-workflow` plugin |
| The skills | Claude Code 2.1.275 or later, Codex CLI (installation and skill discovery tested with 0.177.3), or Grok (plugin install and skill discovery tested with 2.0.31) |
| The scripts | Python 3 (standard library only). `take_bounce.py` also needs [FFmpeg](https://ffmpeg.org/) |
| Letting the assistant operate the screen | Claude Code, desktop Codex, or Grok with the screen tools of that session. Otherwise, operate the screen yourself. See [what was checked](skills/daw-cover-workflow-for-logic-pro/references/screen.md#codex-on-a-mac). Screen control with Grok is still difficult: see [Grok on a Mac](skills/daw-cover-workflow-for-logic-pro/references/screen.md#grok-on-a-mac) |

None of this software is part of this folder. Each has its own licence.

## Install both skills in Claude Code

Run this in a terminal. It installs the common skill with this one:

```bash
claude plugin install daw-cover-workflow-for-logic-pro --marketplace semnil/daw-cover-workflow
```

In a session of Claude Code, type `/plugin` instead of `claude plugin`. Claude Code reads this skill whenever the common one is used with Logic Pro. To update both later, run `claude plugin marketplace update daw-cover-workflow`, then `claude plugin update daw-cover-workflow@daw-cover-workflow` and `claude plugin update daw-cover-workflow-for-logic-pro@daw-cover-workflow`, and restart Claude Code.

## Install both skills in Codex

Run this in a terminal. In Codex, installing the Logic Pro plugin alone leaves out the common skill. Install both in order.

```bash
codex plugin marketplace add semnil/daw-cover-workflow
codex plugin add daw-cover-workflow@daw-cover-workflow
codex plugin add daw-cover-workflow-for-logic-pro@daw-cover-workflow
codex plugin list --marketplace daw-cover-workflow
```

Check that the last command shows `installed, enabled` for both plugins. Start Codex CLI in the folder for your song and use `/skills` to select `daw-cover-workflow-for-logic-pro:daw-cover-workflow-for-logic-pro`. Ask Codex to read both skills and report their paths without touching the screen. To update both later, run `codex plugin marketplace upgrade daw-cover-workflow`. For screen control, check that desktop Codex offers both skills and Computer Use.

## Install both skills in Grok

Run this in a terminal. In Grok, installing the Logic Pro plugin alone leaves out the common skill. Install both in order.

```bash
grok plugin marketplace add semnil/daw-cover-workflow
grok plugin install daw-cover-workflow --trust
grok plugin install daw-cover-workflow-for-logic-pro --trust
grok plugin list
```

Check that the last command lists both plugins. Start a new Grok session in the folder for your song and use `/daw-cover-workflow-for-logic-pro`. Ask Grok to read both skills and report their paths without touching the screen. To update both later, run `grok plugin marketplace update daw-cover-workflow`, then `grok plugin update daw-cover-workflow` and `grok plugin update daw-cover-workflow-for-logic-pro`. Screen control with Grok is still difficult: see [Grok on a Mac](skills/daw-cover-workflow-for-logic-pro/references/screen.md#grok-on-a-mac).

## Limits

- The English names come from the English Logic Pro 13 guide. Neither the labels nor the steps have been verified in the English interface. Labels may vary by language or version.
- The scripts look at the sound files in the folder of a project and at the property list that names them. An update of Logic Pro can change that folder. No script reads or writes the notes, instruments or settings of a project; those are compared on the screen.

## Tests

```bash
python3 -m unittest discover -s daws/logic-pro/tests
```

The test code generates the files it needs. The tests use no recordings of existing songs or content supplied with Logic Pro.

## Licence

The documentation and scripts are available under the [MIT licence](LICENSE). The documentation was researched and written with AI assistance. It summarizes the sources without reproducing or translating their prose. Rights to the linked materials remain with their respective rights holders.

Logic Pro and Mac are trademarks of Apple Inc. This is an independent project. Apple has not authorized, sponsored or approved it.
