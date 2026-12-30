# DAW cover workflow for Logic Pro

[日本語](README.ja.md)

The part of the [DAW cover workflow](https://github.com/semnil/daw-cover-workflow) that belongs to Logic Pro. The common part rebuilds the backing track and the guide melody of an existing song in any DAW (music production software), and calls every operation by a neutral name. This folder says where each operation is in Logic Pro and what to watch out for. It holds two things:

- **A skill for Claude Code and Codex.** [`skills/daw-cover-workflow-for-logic-pro/`](skills/daw-cover-workflow-for-logic-pro/SKILL.md) has the [operations](skills/daw-cover-workflow-for-logic-pro/references/operations.md), the [instruments and effects](skills/daw-cover-workflow-for-logic-pro/references/instruments.md) and the [screen](skills/daw-cover-workflow-for-logic-pro/references/screen.md), with the same headings in the same order as the [list of the common part](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md). 2 scripts help with the files of a project.
- **Names and limits.** [`docs/en/`](docs/en/names-and-limits.md) explains the features of Logic Pro that the [background documents](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/README.md) speak of in general, with [sources](docs/en/sources.md).

## What you need

| Needed for | Software |
|---|---|
| Everything | A Mac with Logic Pro, and the common part |
| The skills | Claude Code 2.1.275 or later, or Codex CLI (installation and skill discovery tested with 0.177.3) |
| The scripts | Python 3 (standard library only). `take_bounce.py` also needs [FFmpeg](https://ffmpeg.org/) |
| Letting the assistant operate the screen | Claude Code or desktop Codex with Computer Use. Otherwise, operate the screen yourself. See [what was checked](skills/daw-cover-workflow-for-logic-pro/references/screen.md#codex-on-a-mac) |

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

## Limits

- The names are those of the English screen of Logic Pro 13. They were compared with the guide of Apple; pressing them on an English screen is not verified. On another language or version they differ.
- The scripts look at the sound files in the folder of a project and at the property list that names them. An update of Logic Pro can change that folder. No script reads or writes the notes, instruments or settings of a project; those are compared on the screen.

## Tests

```bash
python3 -m unittest discover -s daws/logic-pro/tests
```

The tests make their own files. They use no recording and no content of Logic Pro.

## Licence

[MIT](LICENSE), for the documents and the scripts. The documents were researched and written with an AI assistant, in our own words. The linked sources belong to their owners.

Logic Pro and Mac are trademarks of Apple Inc. This is an independent project. Apple has not authorized, sponsored or approved it.
