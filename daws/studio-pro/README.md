# DAW cover workflow for Studio Pro

[日本語](README.ja.md)

This guide adapts the [DAW cover workflow](https://github.com/semnil/daw-cover-workflow) to Studio Pro. The common skill uses generic names for the steps to recreate a backing track and guide melody in a digital audio workstation (DAW). This guide maps those steps to Studio Pro menus and explains the limitations of each operation.

- **A skill for Claude Code, Codex and Grok.** [`skills/daw-cover-workflow-for-studio-pro/`](skills/daw-cover-workflow-for-studio-pro/SKILL.md) covers [operations](skills/daw-cover-workflow-for-studio-pro/references/operations.md), [instruments and effects](skills/daw-cover-workflow-for-studio-pro/references/instruments.md) and [screen controls](skills/daw-cover-workflow-for-studio-pro/references/screen.md). The operations and instruments pages follow the headings and order of the [common operations list](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md). It has no script of its own.
- **Names and limits.** [`docs/en/`](docs/en/names-and-limits.md) has the names on the Japanese screen, and explains the features of Studio Pro that the [background documents](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/README.md) speak of in general, with [sources](docs/en/sources.md).

## What you need

| Needed for | Software |
|---|---|
| Everything | Studio Pro 8, and the common `daw-cover-workflow` plugin. The steps were tried on a Mac |
| The skills | Claude Code 2.1.275 or later, Codex CLI (installation and skill discovery tested with 0.177.3), or Grok (plugin install and skill discovery tested with 2.0.31) |
| Common scripts | Python 3 (standard library only) and [FFmpeg](https://ffmpeg.org/) |
| Letting the assistant operate the screen | Claude Code or desktop Codex with Computer Use. Otherwise, operate the screen yourself. See [what was tried](skills/daw-cover-workflow-for-studio-pro/SKILL.md#what-was-tried). Screen control with Grok is not verified |

None of this software is part of this folder. Each has its own licence.

## Install both skills in Claude Code

Run this in a terminal. It installs the common skill with this one:

```bash
claude plugin install daw-cover-workflow-for-studio-pro --marketplace semnil/daw-cover-workflow
```

In a session of Claude Code, type `/plugin` instead of `claude plugin`. Claude Code reads this skill whenever the common one is used with Studio Pro. To update both later, run `claude plugin marketplace update daw-cover-workflow`, then `claude plugin update daw-cover-workflow@daw-cover-workflow` and `claude plugin update daw-cover-workflow-for-studio-pro@daw-cover-workflow`, and restart Claude Code.

## Install both skills in Codex

Run this in a terminal. In Codex, installing the Studio Pro plugin alone leaves out the common skill. Install both in order.

```bash
codex plugin marketplace add semnil/daw-cover-workflow
codex plugin add daw-cover-workflow@daw-cover-workflow
codex plugin add daw-cover-workflow-for-studio-pro@daw-cover-workflow
codex plugin list --marketplace daw-cover-workflow
```

Check that the last command shows `installed, enabled` for both plugins. Start Codex CLI in the folder for your song and use `/skills` to select `daw-cover-workflow-for-studio-pro:daw-cover-workflow-for-studio-pro`. Ask Codex to read both skills and report their paths without touching the screen. To update both later, run `codex plugin marketplace upgrade daw-cover-workflow`.

This covers installation and discovery. To let Codex operate Studio Pro, use the desktop app and check that Computer Use is available there. The limits are in [Codex on a Mac](docs/en/names-and-limits.md#codex-on-a-mac).

## Install both skills in Grok

Run this in a terminal. In Grok, installing the Studio Pro plugin alone leaves out the common skill. Install both in order.

```bash
grok plugin marketplace add semnil/daw-cover-workflow
grok plugin install daw-cover-workflow --trust
grok plugin install daw-cover-workflow-for-studio-pro --trust
grok plugin list
```

Check that the last command lists both plugins. Start a new Grok session in the folder for your song and use `/daw-cover-workflow-for-studio-pro`. Ask Grok to read both skills and report their paths without touching the screen. To update both later, run `grok plugin marketplace update daw-cover-workflow`, then `grok plugin update daw-cover-workflow` and `grok plugin update daw-cover-workflow-for-studio-pro`.

This covers installation and discovery. Screen control with Grok is not verified.

## Limits

- Individual steps were tested in small sessions on a Mac running Studio Pro 8.2.2, most of them once. The workflow has yet to be tested on a complete song in Studio Pro. Steps not tested on screen for this project are marked "not verified".
- English names come from the English manual. Testing used the Japanese interface. The labels and steps in the English interface remain unverified. Labels may vary by language or version.
- Notes, instruments and settings of a session are compared on the screen. No script reads or writes them.

## Tests

```bash
python3 -m unittest discover -s daws/studio-pro/tests
```

The automated tests check the wording and structure of the skill. The tests use no recordings of existing songs or content supplied with Studio Pro.

## Licence

The documentation and tests are available under the [MIT licence](LICENSE). The documentation was researched and written with AI assistance. It summarizes the sources without reproducing or translating their prose. Rights to the linked materials remain with their respective rights holders.

Studio Pro and Fender are trademarks of Fender Musical Instruments Corporation. This is an independent project. Fender has not authorized, sponsored or approved it.
