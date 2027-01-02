# Logic Pro: instruments and effects

The headings have the names and the order of [What the DAW has to do](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md#sounds). All other operations are in [operations.md](operations.md), with the language of the names used here. **Read [screen.md](screen.md) before you touch anything.** Background and full-screen instructions here describe Claude Code. Instrument and effect controls in Codex are not verified. How the commands are written is in [Scripts](../SKILL.md#scripts).

Contents: [Change an instrument](#change-an-instrument) · [Save a setting](#save-a-setting) · [Load a sound library](#load-a-sound-library) · [Play short sounds from keys](#play-short-sounds-from-keys) · [Add an effect](#add-an-effect) · [Delay left and right](#delay-left-and-right) · [List the sounds there are](#list-the-sounds-there-are)

## Change an instrument

For [notes that do not sound](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/export.md#check-every-midi-note-against-audio), check that the region reached the intended `Software Instrument` track, its channel and the loaded patch. Check the playable keys and [region transposition](operations.md#transpose-the-notes). Compare the instrument channel with its bus and `Stereo Out`.

Take a patch that came with Logic Pro, change only the values that do not fit, and [save the result](#save-a-setting) as a setting of your own.

1. Select the track, then `Library` → `Plug-in Presets` → folder → name. Read the name in the answer: the list scrolls by itself. A setting that you saved is listed only while a track with the same instrument is selected, and a search in the whole library does not find it. For a track with another instrument, first load a patch that has only the wanted instrument. The list of patches can also change its order after every choice, so take a new screenshot before each press and read the name on the channel after it. **Choosing the suggestion below the search field can load a sound at once**: it put the first sound of the list shown before onto the selected track (two of two times), and once it was heard. Never search while a finished track is selected. Select the track that is meant to get the sound, mute `Stereo Out`, search, then choose the wanted sound. The list inside the `Sampler` window cannot be used in the background.
2. **Look at the channel.** Loading a patch can bring a send to a bus and a pan along. Take out what is not wanted. The sound of a send can be missing from a [bounced track](operations.md#bounce-one-track) (inference), so with a send left open you may measure something else than you hear. Loading can also rename the track, so find it by its number too.
3. Open the window of the instrument and change one value at a time.

- **A single wave in ES2:** switch the others off, and see on the screen that their numbers are grey. Moving the balance to one end leaves some of the others in.
- More overtones in ES2: `drive`.
- Detuned voices are called `Unison` and `Detune`, moving pitch `Pitch Mod`.
- **A held note that grows or fades in `Studio Strings`:** turn on `Dynamics via CC` (on the screen: `Dynamics via Ctrl`), and put the values of a controller into the MIDI next to the note. `Dynamic Controller` in the extended parameters tells which one. In the patch that was tried it was controller 1, and its values changed the level by more than 10 dB. With the switch off, controller 11 did not change the level. In the mode `Controller (Absolute)`, velocity has no effect on the dynamics ([Studio Strings extended parameters](https://support.apple.com/guide/logicpro/extended-parameters-lgcpeedd5d4a/mac), vendor documentation). `Vibrato Controller` can have the same number. Whether the vibrato then changes too is not verified, so listen.
- **Velocity changes the level of some instruments only a little.** In one song one step gave 0.12 to 0.17 dB in `Studio Strings` and about 0.3 dB in `Steinway Grand Piano`. In the piano the level jumped by about 3 dB between 89 and 90. [Measure it for your patch](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/tune.md#strength-note-by-note) before you correct levels with velocity. For larger differences use a controller or another track.
- **A plucked bass that fades in `Studio Bass`:** in the one patch that was tried, controller 20 (`Mute`) shortened the sound like a hand on the string, and controller 11 changed the level (about `38 × log10(value ÷ 127)` dB). Draw controller 11 in steps of 40 ticks or so.
- **A held note that grows in `Sampler`:** in the one patch that was tried (`Sweet Dream Flute`), controller 11 changed the level: 13 dB softer at 64 and 25 dB softer at 32 than at 127. Controller 1 made no clear difference. Pitch bend made a small vibrato: a quarter of its range gave 40 to 45 cents. Try it on your patch first.

## Save a setting

1. Open the window of the instrument, then its `Settings` pop-up menu → `Save Setting As`, and give a new name. Do the same for each effect that belongs to the sound. `Save Setting` without `As` writes over the old one. Then save the project.
2. **`Compare`** in the window switches between the present knobs and what was last saved with the project. It does not tell whether the setting under its name is the same: load it and compare the sound ([how](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/tone.md#keep-the-settings-of-an-accepted-sound)).
3. **Load.** To load a setting that is selected already, press next and then previous in the window, or choose another one first in the browser: pressing the selected row again loads nothing. In the background: previous, then next, in the open window. **This does not work for `Sampler`: [use a new name](#play-short-sounds-from-keys).**

## Load a sound library

Kontakt was tried. Inside its window, background tools can press the filters and the pictures of the products, but not double-click, scroll or drag. Playing Kontakt from a program without a window gave no sound.

1. Decide the way of playing first. Low keys often switch it, for example open or muted strings. Look them up in the manual and put that key before the notes in the MIDI. When you are not sure, measure all bars with both.
2. In the background: put Kontakt on a track, put the notes in, open the window, set the filters.
3. Wait until the number of presets stops growing. While it grows, the rows move.
4. Ask for the full screen. Press the product, double-click the instrument, and wait until the progress window is gone.
5. Close welcome windows. Switch off effects and doubling that you do not want. Their place differs from product to product.
6. For the next one, copy the track with its notes, name it at once, and double-click another instrument in the library: it replaces the first one. Look at the name in the list of instruments on the left. Its effects are back at their first state.
7. Give the screen back. Bounce in the background, once the memory number has stopped growing.

## Play short sounds from keys

Single hits go into `Sampler` and are played by MIDI notes. The order of the work and the measuring are in [Short sounds in a sampler](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/tone.md#short-sounds-in-a-sampler).

1. **Make an instrument** by dragging the sounds into the `Sampler` window (not verified): one sound per key, played to its end whatever the length of the note. Put it under `~/Music/Audio Music Apps/Sampler Instruments/`. Do not move the sounds afterwards.
2. **Save a changed instrument under a new name.** Logic Pro remembers what it loaded, and the old contents can come back. Whether the new version plays is measured.
3. **Make an empty track for the notes** from a `Sampler` track without effects: [copy it](operations.md#copy-a-track) without notes.
4. Set `Sample Select Random` to 0 before you measure single hits. Otherwise `Sampler` can take another recording at each hit, and the start of the hit moves with every export.
5. Check the `Sampler` response to soft notes against the intended dynamics. If the response needs adjusting, try velocity ranges on a copy. The predicted 1 dB volume steps limit precision (calculated, not verified in Logic Pro). Check every affected strength before adopting the result.

**A row can become much softer by itself**, also after it has passed.

- **See it:** play a few bars and stop, select the row, and read the number on the right above its fader (the peak). Compare with `max_volume` of the same seconds of the accepted sound (`ffmpeg -t SECONDS -i FILE.flac -af volumedetect -f null -`). Stop before the next hit begins. For unexplained drift beyond normal variation at the same signal point, measure all hits with `same_hits.py` of the general skill.
- **Possible cause:** `Sampler` remembers a MIDI volume (controller 7) that came from outside. Neither the fader nor the window shows it. Whether other instruments do the same is not verified.
- **Sign:** the same wave, the same dB off at every strength, and an unchanged fader.
- **Correct:** check controller 7 input, automation, MIDI channel and the receiving tracks. Protect intended changes. Only for a confirmed cause and isolated destination, preserve the current state and restore the last verified value for that passage. Never assume maximum volume. If the value or scope is unknown, send nothing. Verify the target and neighboring rows, and roll back unexpected changes. This restoration procedure is not verified.

## Add an effect

The slot `Audio FX` answers `cannotComplete`, but its list opens. Take a screenshot, type the name into the search field, address the field by its number, and press the entry. The entries move after each use. The slot named `EQ` adds a `Channel EQ` with one click.

| What | Where |
|---|---|
| Equalizer | `Channel EQ`. The `Gain` slider on its right moves everything. In the background, drag a number up or down for large steps (100 points: about four times the frequency; 10 points: about 1 dB), then click the right or left end of its box for single steps. If dragging does nothing, the box waits for typing: close the window and open it again. Do not begin or end a drag on a pop-up menu. For the sides only, set `Processing` to `Side Only`. [A calculated cut needs another `Q`](#a-calculated-cut-in-channel-eq) |
| Widen one band | `Imaging` → `Stereo Spread`. This effect is in a region export; fader and pan are not |
| Invert one side | `Phase Invert` in the `Gain` effect, for the right channel only |
| Compressor | `Compressor`. Set `Auto Gain` to `Off` and switch `Auto Release` off. Otherwise it raises the level again and changes the release by itself |
| Limiter | `Limiter`, with `True Peak Detection` on. **`Output Level` moves the whole sound, not only the ceiling.** For a ceiling of −1 dB set `Gain` to the wanted change plus 1 |

Every effect on `Stereo Out` and on a stack is in the bounce of the whole song. Set and compare the values as in [Mix and master in the DAW](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/master.md).

### A calculated cut in Channel EQ

`Channel EQ` changes its width with the gain, so the same `Q` gives another shape than in ffmpeg. How much depends on `Q-Couple` and its strength, which a setting stores as `gain-q-coupling` (1 is on) and `gain-q-couple-strength`. With `Q-Couple` on, a cut is narrower than in ffmpeg. `dB` is the size of the cut or the raise, without a sign:

| Strength in the setting | Seen in | For a cut enter | To raise enter |
|---|---|---|---|
| 10 | equalizers added with one click on the slot `EQ` | `Q × 10^(−dB ÷ 40)` | not verified |
| −1 | the default file of Logic Pro, and settings made from it | `Q ÷ (1.26 × 10^(1.2 × dB ÷ 40))` | `Q ÷ (0.92 × 10^(0.46 × dB ÷ 40))` |

A cut of 5 dB calculated with a `Q` of 8 needs 6.0 in the first row and 4.5 in the second. With a strength of −1 a shelf needs `Q ÷ (0.87 × 10^(−0.1 × dB ÷ 40))`. With 10 a shelf of −4 dB fitted with the same `Q`.

- **Strength 10:** two exports of the same notes with three cuts of 9 to 18 dB. With the rule all 91 semitones were within 0.3 dB of the calculation. With the same `Q` 34 of them were more than 1 dB off. A third export with four other cuts fitted in 75 of 76 semitones.
- **Strength −1:** the rule was fitted to the exports of two pianos, each with four bands and two shelves. It is within 0.2 dB of both. With the rule for 10 they were up to 4.1 and 1.5 dB off.
- **`Q-Couple` off:** one cut only. 7 dB at 900 Hz with a `Q` of 1.50 was like a `Q` of 1 in ffmpeg, so the cut is wider there.

Other strengths, and which entry of the menu is which number, are not verified. So always check yours with [`eq_curve.py`](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/tune.md#equalizer). If many semitones differ, try the other row.

To read both values of a saved setting, `Q-Couple` first:

```bash
python3 -c 'import struct, sys; print(*struct.unpack_from("<2f", open(sys.argv[1], "rb").read(), 192))' FILE.pst
```

## Delay left and right

A delay that answers left and right in turns can be made with one `Stereo Delay`. The names are those of its window; the values are to be measured afterwards. Making it by hand in the window is not verified.

| Control | Value |
|---|---|
| `Input` | on the left `Left`, on the right `Off`. With both on, the two sides answer together |
| `Tempo Sync` | on |
| `Note`, `Deviation` | the same on both sides, so that the distance is the one that you measured |
| `Feedback` | 0 on both sides |
| `Crossfeed Left to Right`, `Crossfeed Right to Left` | the same: the loss from answer to answer (71 is 3 dB) |
| `Output Mix` | the same on both sides: the level of the first answer. At m it is `20 × log10(m ÷ (100 − m))` dB against the source. Take the first value from this formula, then measure |

- **`Output Mix` makes the source softer**, by `20 × log10(1 − m ÷ 100)` dB (−3.7 dB at 35). Give it back with the `Gain` slider of a `Channel EQ` behind the delay. Calculate it beforehand to save one bounce.
- If two tracks carry the left and right sides of one sound, check their [combined return against the original](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/effects.md#measure-echoes-left-and-right). Match the timing on each side. Do not apply a shared delay twice.

## List the sounds there are

```bash
ls /Applications /Library/Audio/Plug-Ins/Components "/Library/Application Support/Logic" "/Library/Audio/Apple Loops/Apple" ~/Music/"Logic Pro Library.bundle" /Volumes
```
