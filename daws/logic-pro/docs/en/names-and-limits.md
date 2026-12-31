# Names and limits in Logic Pro

[日本語](../ja/names-and-limits.md)

This page lists Logic Pro names and limitations for features covered in the [common guide](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/README.md). For step-by-step instructions, see [operations](../../skills/daw-cover-workflow-for-logic-pro/references/operations.md), [instruments and effects](../../skills/daw-cover-workflow-for-logic-pro/references/instruments.md), [screen](../../skills/daw-cover-workflow-for-logic-pro/references/screen.md).

"Vendor documentation" is what the maker writes about its own product. A "practitioner's account" is one person's experience and need not fit others.

## Ways of going back

The rule for choosing is [B32](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b32).

- **Track Alternatives:** other notes or arrangements on the same track. They share the channel strip and the plug-ins ([S009](sources.md#s009), vendor documentation)
- **Project Alternatives:** versions of the project with a different mix or settings. They share the same audio files, so they do not replace a copy of the sound ([A20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/process.md#a20), [C10](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/vocal-mix-listening.md#c10)). With every save, up to 10 backups are kept for each version ([S002](sources.md#s002) and [S010](sources.md#s010), vendor documentation)
- **Freeze:** a temporary change to audio. A frozen track cannot be edited, and freezing cannot be used with an instrument that has several outputs. "Source Only" and "Pre Fader" differ in whether the effects are included ([S011](sources.md#s011), vendor documentation)
- **Bounce in Place:** makes an audio file. The original notes and settings are lost, and Undo brings them back ([S012](sources.md#s012) and [S013](sources.md#s013), vendor documentation)
- **Flatten**, and **Flatten and Merge:** turn takes into one, and delete the parts that the current selection does not use ([S030](sources.md#s030), vendor documentation)

## Grouping, sending and pan

The rules are [B33](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b33), [B7](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b7) and [B8](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b8).

- **Folder Stack:** does not change the path of the sound. **Summing Stack:** collects the tracks in a bus, and the effects of the parent work on all of them ([S014](sources.md#s014), vendor documentation)
- When you take a track out of a Summing Stack, its output changes to Stereo Out ([S015](sources.md#s015), vendor documentation)
- A send is "Post Pan", "Post Fader" or "Pre Fader". "Pre Fader" keeps sending when you turn the volume down ([S016](sources.md#s016), vendor documentation)
- The knob on a stereo track is "Balance" at first. To move the sound together with its width, or to place left and right separately, change it to "Stereo Pan" ([S004](sources.md#s004) and [S017](sources.md#s017), vendor documentation)
- **Stereo Delay** has a value called "Deviation" that moves the echo away from the beat ([S005](sources.md#s005), vendor documentation)

## Importing, meters and exporting

The rules are [B34](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b34), [C2](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/vocal-mix-listening.md#c2), [C15](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/vocal-mix-listening.md#c15) and [D6](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/basics.md#d6).

- **Flex** stretches and shrinks sound, and **Smart Tempo** follows its tempo. With Flex on, an imported file changes with the tempo of the project. "Trim start of new regions" cuts the start to match the first beat ([S018](sources.md#s018), vendor documentation)
- A file whose sample rate differs from that of the project can play at another pitch ([S029](sources.md#s029), vendor documentation)
- A single track may turn red without a problem as long as the output does not clip ([S008](sources.md#s008), vendor documentation)
- **Normalize** has 3 choices. Off does nothing, On raises the sound until the loudest moment reaches the limit, and the one between only turns it down when the limit is exceeded ([S019](sources.md#s019) and [S031](sources.md#s031), vendor documentation)
- **Include Audio Tail** includes the end of the reverb. With a plug-in for finishing the file can become too long, so decide the end by hand then ([S019](sources.md#s019), vendor documentation)

## Features that match things automatically

The rules are [B35](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b35) and [A18](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/process.md#a18).

- **Match EQ:** matches the average components of a sound, not its dynamics ([S007](sources.md#s007), vendor documentation)
- **Flex Pitch:** turns a melody of one note at a time into notes. With chords, mistakes can happen ([S022](sources.md#s022), vendor documentation)
- **Replace or Double Drum Track:** for a track with only 1 drum. "Relative Threshold" decides which hits become notes ([S023](sources.md#s023), vendor documentation)
- **Mastering Assistant:** goes on the output after the mix is finished. The middle of its loudness knob is about -14 LUFS, and Apple writes that this is not a value that must be kept. Switch "Bypass" and "Loudness Compensation" off before you export ([S001](sources.md#s001), [S024](sources.md#s024) and [S025](sources.md#s025), vendor documentation)
- **Humanize:** adds random values to position, velocity and length ([S027](sources.md#s027), vendor documentation)
- **Groove templates:** stop working when the region they came from is deleted ([S028](sources.md#s028), vendor documentation)
- MIDI regions can follow changes of the key, which is off at first. Only Session Player and pattern regions can follow the chord track ([S026](sources.md#s026), vendor documentation)

## Stem Splitter

What to expect from separated sound is in [B17](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b17) to [B20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b20).

- It needs a Mac with M1 or later. Drums can be split into their pieces ([S021](sources.md#s021), vendor documentation)
- From 13.0 on, the level adjustment of a region is reflected in the result. A fault that shifted the drum split in projects of 48 kHz was fixed in 13.0.1 ([S020](sources.md#s020), vendor documentation)
- An impression from 2025: reverb and echo stayed in the stem of their instrument ([S006](sources.md#s006), practitioner's account). An impression from 2024 of an earlier version: the echoes came out with lower quality ([S003](sources.md#s003), practitioner's account)

## Listening markers

- The selected set determines which markers appear and where new markers go ([S032](sources.md#s032)). The list shows their positions and lengths and lets you jump by name ([S033](sources.md#s033)). Long names may be cut short on screen ([S034](sources.md#s034)).
- In the Marker List, `Options` → `Create` can move a marker to the next bar. Use `Create Without Rounding` for positions inside a bar ([S035](sources.md#s035)).
- For a draft, keep a separate review set and record the original set name so the user can switch back (inference). [Saving and checking the jumps](../../skills/daw-cover-workflow-for-logic-pro/references/operations.md#mark-passages-for-listening) is not verified on screen.

## What could not be confirmed

- The sources reviewed for this guide did not describe how Stem Splitter separates audio or report measurements of separation accuracy.
- The names were checked in Apple's guides, in Japanese for the Japanese edition and in English for the English edition. Whether the actual screen shows the same names was not checked.
