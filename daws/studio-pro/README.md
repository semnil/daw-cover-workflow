# DAW cover workflow for Studio Pro

[日本語](README.ja.md)

The part of the [DAW cover workflow](https://github.com/semnil/daw-cover-workflow) that belongs to Studio Pro. The common part rebuilds the backing track and the guide melody of an existing song in any DAW (music production software), and calls every operation by a neutral name. This folder says where each operation is in Studio Pro and what to watch out for. It holds two things:

- **A skill for Claude Code and Codex.** [`skills/daw-cover-workflow-for-studio-pro/`](skills/daw-cover-workflow-for-studio-pro/SKILL.md) has the [operations](skills/daw-cover-workflow-for-studio-pro/references/operations.md), the [instruments and effects](skills/daw-cover-workflow-for-studio-pro/references/instruments.md) and the [screen](skills/daw-cover-workflow-for-studio-pro/references/screen.md), with the same headings in the same order as the [list of the common part](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md). It has no script of its own.
- **Names and limits.** [`docs/en/`](docs/en/names-and-limits.md) has the names on the Japanese screen, and explains the features of Studio Pro that the [background documents](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/README.md) speak of in general, with [sources](docs/en/sources.md).

## What you need

| Needed for | Software |
|---|---|
| Everything | Studio Pro 8, and the common part. The steps were tried on a Mac |
| The skills | Claude Code 2.1.275 or later, or Codex CLI (installation and skill discovery tested with 0.177.3) |
| The scripts of the common part | Python 3 (standard library only) and [FFmpeg](https://ffmpeg.org/) |
| Letting the assistant operate the screen | Claude Code or Codex with Computer Use and your permission. Otherwise, operate the screen yourself. See [what was tried](skills/daw-cover-workflow-for-studio-pro/SKILL.md#what-was-tried) |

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

The CLI check covers installation and discovery. To control Studio Pro, check that the current Codex session offers Computer Use. See [Codex on a Mac](docs/en/names-and-limits.md#codex-on-a-mac) for the steps tried on screen and their limits.

## Limits

- The single operations were tried in Studio Pro 8.2.2 on a Mac, most of them once, in a small session. No whole song was made in it with this skill. What nobody has tried is marked "not verified".
- The names are those of the English manual. They were tried on a Japanese screen; pressing them on an English screen is not verified. On another language or version they differ.
- Notes, instruments and settings of a session are compared on the screen. No script reads or writes them.

## Tests

```bash
python3 -m unittest discover -s daws/studio-pro/tests
```

The tests read the text of the skill. They use no recording and no content of Studio Pro.

## Licence

[MIT](LICENSE), for the documents and the tests. The documents were researched and written with an AI assistant, in our own words. The linked sources belong to their owners.

Studio Pro and Fender are trademarks of Fender Musical Instruments Corporation. This is an independent project. Fender has not authorized, sponsored or approved it.
