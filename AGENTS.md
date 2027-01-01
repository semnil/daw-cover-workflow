# DAW cover workflow project instructions

Override of the general language rule: every `AGENTS.md` and everything under `skills/` and `tests/` are written in English only. Every README and `docs/` are written in English and Japanese. This holds inside `daws/` too. The English file is the base.

## Documents

- Pair `README.md` with `README.ja.md`, and `docs/en/` with `docs/ja/` by file name. Change both in the same commit. Keep the headings, item numbers, bullets, links and numbers the same, and link both ways at the top.
- The issue forms in `.github/ISSUE_TEMPLATE/` are written in English only, and say at the top that Japanese is fine too.
- Never change or reuse the number of an item (`A1`, `B1`, `C1`, `D1`) or of a source (`S001`). Add with the next number.
- Summarize each source independently. Do not copy or translate its sentences. After changing a sentence, open its source and check that it still supports the sentence.
- Name a source by title, publisher, year and link. Leave the names of authors and interviewed people out.
- Write "(inference)" where a statement goes beyond its sources, and "not verified" where a step was not tried on screen.

## No single DAW

- Nothing outside `daws/` names a DAW or describes one: menus, names on the screen, plug-ins, file layout, peculiarities. An operation is called by its name in `references/daw.md`. The exceptions are `docs/*/sources.md`, because the titles of sources hold product names, and the list of parts in the root README.
- What is true of one DAW goes into a folder of its own, `daws/<DAW>/`, with a README, documents, tests and a skill named `daw-cover-workflow-for-<DAW>`. The skill has the headings of `references/daw.md` in the same order: when that list changes, change every part in the same commit. **Before you work on a part, read its `AGENTS.md`.**
- A part is installed without the common files. It links to them by their address on GitHub. The common files do not link to a part, except for the list in the root README.
- What was seen in one DAW is not written as true for all. Support a statement about DAWs with the manuals of several of them.

## Plugin

- Claude Code and Codex use the same `.claude-plugin/marketplace.json`, plugin manifests and skill folders. Grok reads `.grok-plugin/marketplace.json` and `.claude-plugin/marketplace.json`. The Agents Window reads `.cursor-plugin/marketplace.json`. Each marketplace lists the common plugin and one plugin for each folder in `daws/`, which has the common one as a dependency. A plugin, its entry in the marketplace and the folder of its skill have the same name. Keep both descriptions the same. Keep the dependency for Claude Code and give separate install commands for both plugins in Codex and in Grok.
- Every `plugin.json` holds one `version`, the same in all of them. Do not write it in `marketplace.json`. Claude Code updates an installed plugin only when this number changes, so **raise it in every pull request that changes a skill or a `plugin.json`**: the last number for a correction, the middle one for something new, the first one when a user has to change what they do. `tests/version_raised.py` finds a forgotten one.

## What stays out

- Recordings, separated sound, MIDI and lyrics of existing songs. Sound, presets and setting files that come with a DAW or a plug-in.
- Values of one particular song (name, tempo, bar numbers, sound settings), the equipment of one person, and paths of one computer. The skill lists what a user's own project has to provide.
- Records of who decided what and when, and dated notes of trials. Write the resulting rule and its reason.
- Code or text under a licence that MIT cannot carry. Check the origin before adding a file.

## Scripts

- Standard library of Python 3 and FFmpeg only. Nothing sends sound to another computer.
- No script reads or writes a format that the maker of a DAW does not document, such as the data of a project or the settings of an instrument or effect. Licence agreements restrict reverse engineering.
- Exit code 0 means passed, 1 means something looks wrong, 2 means it could not be measured. Never report 2 as passed.
- Every script has a test that passes on good input and a test that fails on input broken on purpose. Tests make their own sound and MIDI. Never use content that came with a DAW or a plug-in: licence agreements can forbid testing other software with it.

## Checks before a commit

```bash
python3 -m unittest discover -s tests
python3 -m unittest discover -s daws/logic-pro/tests
python3 -m unittest discover -s daws/studio-pro/tests
python3 tests/version_raised.py origin/main
```

Also check that every relative link in the documents opens, headings included.
