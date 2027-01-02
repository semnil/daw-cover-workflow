# DAW cover workflow

[日本語](README.ja.md)

Use this workflow to recreate a backing track and a guide melody for vocal practice in a digital audio workstation (DAW).

- **A skill for Claude Code, Codex and Grok.** [`skills/daw-cover-workflow/`](skills/daw-cover-workflow/SKILL.md) guides the assistant from source separation to file delivery. It explains when to ask the user for a decision. The included scripts check local audio and MIDI files for missing or extra notes, pitch errors, level, stereo width, note timing and clashes with the key.
- **Background knowledge.** [`docs/en/`](docs/en/README.md) introduces beginners to terminology, production stages, sound design, recording vocals, mixing and listening comparisons. Each entry cites its sources and distinguishes how closely they agree from the type of evidence they provide.

The assistant helps with preparation and measurement. It can also operate the interface when screen controls are available. The user listens and decides which version to use.

## How a song goes

Before starting a song, [choose a permanent project folder](skills/daw-cover-workflow/references/start.md#choose-the-project-folder). The assistant waits for your choice before analysis, checks the path for temporary locations and verifies where the DAW actually saved the project before importing files.

Start with the intended use and what must stay unchanged. The chart shows the usual order. In the project notes, distinguish decisions from working assumptions and record what can proceed while an answer is missing. On resuming, check the current files and version before repeating work. Reuse [verified work](skills/daw-cover-workflow/SKILL.md#avoid-repeating-work) that still applies. During corrections check what changed and what depends on it. Check the full set of required results on the finished version.

Check the [source sample rate](skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate) before creating a project or separating audio. The default is 48 kHz. If the source differs, choose between a separate 48 kHz copy and a project at the source rate. Keep the original unchanged. Use the DAW's built-in conversion when available and verify the working file's actual rate before analysis or separation.

```mermaid
flowchart TD
    location["Choose the project folder"] --> first
    subgraph first["Before the backing"]
        direction LR
        rights["1. Rights"] --> rate["Check the<br>sample rate"] --> tempo["2. Tempo<br>and sections"] --> chooseDaw["2a. Choose the<br>production DAW"] --> guide["3. Guide<br>melody"]
    end
    first --> backing["4. Backing with<br>the sounds of<br>the DAW only"]
    backing --> try{{"Compare any<br>parts now?"}}
    try -- yes --> sounds["5. Compare<br>those parts with<br>other sounds"]
    try -- no --> package["6. Package for<br>the singer"]
    sounds --> package
    package --> singer["7. Singer,<br>conditions, key"]
    singer --> settled
    subgraph settled["Each only when it is needed"]
        direction LR
        change["Change<br>the key"] --> waiting["5. Compare the<br>parts that<br>waited for it"] --> again["Hand over<br>again"]
    end
    settled --> ready{"Approved for recording<br>in this version?"}
    ready -->|Yes| later
    ready -->|No| review["Resolve the remaining<br>checks or decisions"]
    review --> ready
    subgraph later["8 and 10 not tried yet, 9 for a backing only"]
        direction LR
        record["8. Record, clean<br>and tune<br>the voice"] --> mix["9. Mix,<br>then master"] --> publish["10. Publish"]
    end
    classDef optional stroke-dasharray: 5 5
    class sounds,change,waiting,again optional
```

After analysis, [choose the DAW for production](skills/daw-cover-workflow/references/start.md#choose-the-production-daw) before making even a short trial. The assistant checks which available tools meet the project's needs. The user chooses unless the choice is already recorded and still works. Analysis alone leaves the choice open.

When production is requested, the assistant [turns the separated tracks into a playable draft](skills/daw-cover-workflow/SKILL.md#from-stems-to-a-playable-draft). It prepares MIDI for each requested part, assigns instruments, compares note timing and overlapping pitches with the original, then corrects errors and checks again. It continues without waiting for a new instruction at each step, within your permissions and stopping points.

Across the song, the assistant [checks every expected MIDI note against the actual instrument output](skills/daw-cover-workflow/references/export.md#check-every-midi-note-against-audio). It restores missing sounds and verifies a fresh export before adjusting the level or tone of a note that stands out. Unverified notes leave the draft incomplete.

For remaining clashes, missing or extra drum hits and unusually loud notes, the assistant [marks places to revisit](skills/daw-cover-workflow/references/daw.md#mark-passages-for-listening). It separates confirmed observations from suspected causes, preserves existing markers and ranges, and checks each jump after saving.

The assistant [saves a provisional version and stops before listening](skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening). The generated backing and guide play together. The original full mix stays visible on its own muted track. The separated tracks stay muted and hidden or collapsed. Only the separated voice may stay visible next to the guide, so that you can switch between the two. Before listening, the assistant matches the loudness of both outputs over the same passage and checks their peaks. The source file and the balance between instruments stay intact. The report explains how to switch to the original at the same position and back without mixing the two versions, and how to mute and restore the guide alone. You decide which parts pass after listening.

At the end of stage 4 the user chooses which parts, if any, to compare in stage 5. Some can wait for stage 7. Dashed boxes apply independently. Once the key is settled, change it only if needed, compare all selected parts that waited even if the key stayed the same, and replace delivered audio only if it changed and the user agrees.

A backing for others, without a recorded voice, can go straight from stage 4 or 5 to stage 9: [mix and master in the DAW](skills/daw-cover-workflow/references/master.md). This was tried in one DAW. With a recorded voice it is not verified.

When the user compares two versions, the assistant [tells only which one is before the change and which is after](skills/daw-cover-workflow/SKILL.md#the-request-and-the-answer). What was changed and why follows right after the answer, so that it does not shape what is heard. The assistant then [asks whether to correct the differences from the original that it knows](skills/daw-cover-workflow/SKILL.md#ask-whether-to-correct-known-differences).

A practice copy or a skipped comparison does not authorize recording. Follow the [stage table](skills/daw-cover-workflow/SKILL.md#stages-of-a-song) and [checks before recording](skills/daw-cover-workflow/SKILL.md#before-recording). Permission to publish is separate.

## What you need

| Needed for | Software |
|---|---|
| The song itself | Any DAW |
| The skill | Claude Code 2.1.275 or later, Codex CLI (installation and skill discovery tested with 0.177.3), or Grok (plugin install and skill discovery tested with 2.0.31) |
| All scripts | Python 3 (standard library only) and [FFmpeg](https://ffmpeg.org/) |
| `check_original.py`, `rebuild_blind.py`, `check_space.py` | macOS |
| Letting the assistant operate the screen | Claude Code, desktop Codex, or Grok with the screen tools of that session. Otherwise, operate the screen yourself. See [what was checked](skills/daw-cover-workflow/references/screen.md#codex-on-a-mac). Screen control with Grok is still difficult: see [Grok on a Mac](skills/daw-cover-workflow/references/screen.md#grok-on-a-mac) |
| Finding out what a voice says | macOS, `whisper-cli` from [whisper.cpp](https://github.com/ggml-org/whisper.cpp) and one of its models |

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

[`references/daw.md`](skills/daw-cover-workflow/references/daw.md) lists the operations by purpose. If your DAW has no dedicated skill, look up each operation you need in its manual and keep the result in your project notes.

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

- A backing was completed and finished in only 1 DAW, without a recorded voice. Each other DAW's page lists the steps tried there. Other steps are not verified.
- Beat-based checks assume 4/4 and a constant tempo. A passage without enough matching repeats needs separate review. A missing measurement never counts as a pass.
- Most thresholds come from parts approved by ear for 1 song. Check them on comparable approved material and a known error when available. Distinguish a warning from a technical requirement.
- For `known` findings, [review the current report](skills/daw-cover-workflow/references/export.md#write-a-check-list) and use `--accept NAME --review ID` with the printed ID. This records the reviewed result without running checks. Review older approvals again.
- `finish_exports.py` keeps matching MIDI guides and adds only missing ones. A combined practice mix now requires [an explicit layout](skills/daw-cover-workflow/references/finish.md#two-guides-at-once) with `--together`.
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
