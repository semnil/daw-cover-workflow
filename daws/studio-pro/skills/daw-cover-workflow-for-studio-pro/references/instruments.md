# Studio Pro: instruments and effects

The headings have the names and the order of [What the DAW has to do](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md#sounds). All other operations are in [operations.md](operations.md), with the language of the names used here. **Read [screen.md](screen.md) before you touch anything.** How the commands are written is in [Scripts](../SKILL.md#scripts).

Contents: [Change an instrument](#change-an-instrument) · [Save a setting](#save-a-setting) · [Load a sound library](#load-a-sound-library) · [Play short sounds from keys](#play-short-sounds-from-keys) · [Add an effect](#add-an-effect) · [Delay left and right](#delay-left-and-right) · [List the sounds there are](#list-the-sounds-there-are)

## Change an instrument

For [notes that do not sound](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/export.md#check-every-midi-note-against-audio), check the instrument below the track name and the matching channel in the console. Verify the assigned keys in the instrument window, including any keys that change the playing style. Check the [track and global transposition](operations.md#transpose-the-notes) before changing the map.

**With Codex:** open the console (F3) and press the + in the list of instruments. Search for the name, such as `Mai Tai`, check the highlighted result and press Return. Then choose the instrument below the name of the track, and check that it is there. Look at the list before you try again, or a second one is added. Dragging from the browser is not verified with Codex.

**From the browser:**

1. Open the tab for instruments in the browser. It can be sorted by maker. Below each instrument are its patches.
2. Drag the instrument or the patch onto the head of the track. When the track has one already, a small menu offers `Replace`, `Combine` and `Keep` (stated in the manual). Take `Replace`: `Combine` plays both.
3. Open its window with the keyboard symbol on the track, and change one value at a time.

| Instrument | What it is |
|---|---|
| `Mai Tai` | synthesizer with two oscillators |
| `Presence` | plays [libraries](#load-a-sound-library) of recorded instruments |
| `Impact` | drum pads for [short sounds](#play-short-sounds-from-keys) |
| `SampleOne` | sampler for one sound over the keyboard (not verified) |

- **The same note can sound an octave higher or lower with another patch.** In `Mai Tai`, look at `Octave` of the oscillators: at 8' it plays the written pitch, at 16' an octave below it, at 4' an octave above. Scroll over the knob for one step. Always [measure the new sound](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/tone.md#measure-a-new-sound-first).
- **Many patches bring their own delay and reverb.** Switch both off in the window before you compare.
- After you change a control, read it on the screen. The `*` behind the name of the setting tells that something changed, and not what.
- `Osc 1` and `Osc 2` of `Mai Tai` switch the two oscillators on and off. Its other controls after the manual (not verified): `Noise` switches the noise source on or off. `Amp Env` sets the start, held level and end of a note. `Env 2` controls the filter. `Spread` on the first oscillator detunes voices. `Velocity` sets how far soft notes are lowered. `Bend` sets the pitch bend range. Random phase changes the start point of the waves.

## Save a setting

1. In the window of the instrument or effect, press the `Preset Menu` button (a page, at the upper left), then `Store Preset…`, and give a new name. Do the same for each effect that belongs to the sound. Another item stores the instrument together with its effects.
2. **`Replace Preset` writes over the one that is loaded.** `Store as Default Preset` changes what every new instrument begins with: leave it.
3. A changed setting has a `*` behind its name. Choosing the same name in the list again loads the stored values, and the `*` goes away.
4. Compare the sound after loading ([how](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/tone.md#keep-the-settings-of-an-accepted-sound)).

The files are in your user data folder (the preferences show it under `Locations`): `Presets`, then the maker, the instrument, and `NAME.preset`. Copy them for a backup, and do not look inside.

## Load a sound library

`Presence` was tried. Kontakt inside Studio Pro is not verified.

1. Drag a patch from the browser onto the track. It has loaded when its size in MB stands still on the right side of the window.
2. **Red bars above the keyboard are keys that only switch the way of playing.** Look them up before you put notes in, and put that key before the first note.
3. The reverb in the window can be on at first. Switch it off.
4. `Presence` also reads SoundFont, EXS, Giga, and Kontakt files up to version 4 (stated in the manual; not verified). Add their folder in the preferences under `Locations`, `Instrument Library`. Read the terms of use of each library first.

## Play short sounds from keys

The order of the work and the measuring are in [Short sounds in a sampler](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/tone.md#short-sounds-in-a-sampler).

1. Drag `Impact` onto a track, open it, and drag the sound file from the browser onto a pad. The pad at the lower left is note 36, called C 1.
2. **A sound that you drag in plays to its end, however short the note is.** `Trigger` in the settings of the pad decides that: `One Shot` for the end of the sound, `Normal` for the end of the note.
3. **Soft notes are lowered by `20 × log10(velocity ÷ 127)` dB,** and 127 plays the file at its own level: 100 is −2.1 dB, 64 is −6.0 dB. Check the response of the actual instrument and protect deliberate velocity changes. Test any adjustment on a copy first.
4. The file is copied into the folder `Samples` of the session when you save, if the [preferences](operations.md#a-sound) say so.

- **The kit of `Extract Drum` has keys without a sound.** Notes on them are silent and no message appears. After you change notes to another key, export the part and see that it sounds (`check_export.py` of the general skill).
- Whether an instrument keeps a volume that came from outside (controller 7) is not verified. Verify routing, automation and input before attributing a change to it. If the target, cause or previous level is uncertain, send no reset.

## Add an effect

- **From the browser:** open the tab for effects, search for the name, and drag it onto `Inserts` of the channel in the console.
- **With Codex:** read the name of the channel in the console, press the + at `Inserts`, search for the name, check the highlighted result and press Return. See that the effect is on that channel.

| What | Where |
|---|---|
| Equalizer | `Pro EQ3` (not verified) |
| Louder or softer, one side inverted, sides swapped | `Mixtool`: `Gain`, `Ø Invert Left`, `Ø Invert Right`, `Swap Channels`. A double click on the number of `Gain` opens it. The manual does not describe it; the names are in English on the Japanese screen too |
| Widen one band | no effect for it was found. The `Binaural` panner widens everything |
| Compressor, limiter | not verified. Before you set a limiter, measure whether its ceiling only cuts the peaks or moves the whole sound too |

Effects are in both lists of `Export Stems`, in the whole song, and in a bounced part. In a bounced event they are only after [`Bounce to New Track`](operations.md#bounce-one-track).

## Delay left and right

An [echo](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/effects.md#measure-echoes-left-and-right) that answers left and right in turns is made with one `Beat Delay`.

| Control | Value |
|---|---|
| `Ping-Pong` | `Sum`: both sides of the source go in together. `2-Ch` takes them in as they are (stated in the manual; not verified in the sound) |
| `Width` | 100 %. With less, the answers move to the middle |
| `Beats` | the distance to the first answer, as a note value |
| `Pong-Factor` | the distance to the second answer. At its first value, that one comes half of `Beats` after the first |
| `Swap` | the first answer is on the left; with this, on the right (stated in the manual; not verified) |
| `Feedback` | the loss from answer to answer |
| `Mix` | the level of the answers |

- **`Mix` at 30 % does not make the source softer.** Other values are not verified: measure the source once with the effect and once without.
- The side that does not answer is silent at that moment.
- `Beats` did not open with a double click, and typed characters went to the window as shortcuts. Use its list or drag.
- Set distance and levels, export the part, and measure with `echo_sides.py` of the general skill. Do not calculate the level of the answers from `Mix`.

## List the sounds there are

- In Studio Pro: the tabs for instruments, effects and loops of the browser. The preferences show under `Locations` where the supplied sounds, the libraries and your own settings are.
- In the Mac:

  ```bash
  ls /Applications /Library/Audio/Plug-Ins/Components /Library/Audio/Plug-Ins/VST3 /Volumes
  ```

- **The licence agreement limits what may be done with supplied sound and music files:** in a video on a social platform they are allowed, in a release on a streaming service they are not ([section 5.9](https://github.com/semnil/daw-cover-workflow/blob/main/daws/studio-pro/docs/en/names-and-limits.md#supplied-sounds)). Look into it before you choose a sound for a song that will be released.
- The tabs for cloud services and shops download from outside or send something there. Do not use them without a yes from the user.
