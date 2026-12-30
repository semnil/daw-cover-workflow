# Names and limits in Studio Pro

[日本語](../ja/names-and-limits.md)

The [background documents of the common part](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/README.md) speak of a DAW in general. This page holds the names and the limits in Studio Pro for the items that need them. The steps on the screen are in the skill: [operations](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md), [instruments and effects](../../skills/daw-cover-workflow-for-studio-pro/references/instruments.md), [screen](../../skills/daw-cover-workflow-for-studio-pro/references/screen.md).

"Vendor documentation" is what the maker writes about its own product.

## Names on the Japanese screen

The skill uses the English names of the manual. The right side was read on the screen of 8.2.2.

| English name | Japanese screen |
|---|---|
| `File` / `Edit` / `Session` | `ファイル` / `編集` / `セッション` |
| `Track` / `Event` / `Audio` / `Transport` | `トラック` / `イベント` / `オーディオ` / `トランスポート` |
| `New Session` | `新規...` |
| `Stretch Audio Files to Session Tempo` | `オーディオファイルをテンポにストレッチ` |
| `Save New Version` / `Restore Version` | `新規バージョンを保存...` / `バージョンを復元...` |
| `Save to New Folder` | `新規フォルダーに保存` |
| `Save as Template` | `テンプレートとして保存...` |
| `Convert To` | `変換先` |
| `Remove Unused Files` / `Copy External Files` | `使用されていないファイルを削除` / `外部ファイルをコピー...` |
| `Don't Follow` | `追従しない` |
| `Separate Stems` | `ステムを分割` |
| `Extract Note` / `Extract Drum` | `音符を抽出` / `ドラムを抽出` |
| `Detect Chords` / `Extract to Chord Track` | `コードを検出` / `コードトラックに抽出` |
| `Duplicate` / `Duplicate (Complete)` | `複製` / `複製（完全）` |
| `Pack Folder` | `フォルダーにパック` |
| `Explode Pitches to Tracks` / `Merge Events` | `ピッチをトラックへ展開` / `イベントを結合` |
| `Bounce Selection` / `Bounce to New Track` | `選択をバウンス` / `新規トラックにバウンス` |
| `Export Mixdown` / `Export Stems` | `ミックスダウンをエクスポート...` / `ステムをエクスポート...` |
| `Tracks` / `Channels` | `トラック` / `チャンネル` |
| `Session Content` / `Between Loop` | `セッションコンテンツ` / `ループ間` |
| `Between Session Start/End Marker` | `セッションスタート/エンドマーカー間` |
| `Auto Tail` | `自動テイル` |
| `Follow Global Transpose` | `グローバルトランスポーズに従う` |
| `Solo Follows Selection` | `選択したトラックでソロを有効` |
| `Store Preset…` / `Replace Preset` | `プリセットを保存...` / `プリセットを更新` |
| `Main Out` | `メイン` |

The manual gives no name for these items. They are described in the skill by their place.

| What it does | Japanese screen |
|---|---|
| imports a file | `セッション` → `ファイルをインポート...` |
| goes to a time that you type | `トランスポート` → `時間へ移動...` |
| sets the loop to the selection, switches the loop on | `トランスポート` → `選択をループ`, `ループ有効` |
| cuts the start of an event at the playhead | `イベント` → `スタートからカーソルまでトリム` |
| takes the mute off an event | `イベント` → `イベントのミュートを解除` |
| moves the selection to the playhead | `編集` → `カーソルへ移動` |
| gives the name of a track to its channel | `トラック` → `トラック名をチャンネルに適用` |
| edits the automation of the volume | right click on the fader → `オートメーション "ボリューム" を編集` |

## Codex on a Mac

[Computer Use](../../skills/daw-cover-workflow-for-studio-pro/references/screen.md#codex-on-a-mac) was tried on the Japanese screen of Studio Pro 8.2.2 (build 115879) with generated audio and MIDI. The observations below apply to these small sessions. Accuracy on a whole song and sound quality by ear are not verified.

- Menus were accessible even when track controls appeared only in the picture. After `AXError.failure`, check the screen before repeating a click. Full screen helped with some controls. Dialogs could still refuse clicks.
- Check the folder every time you start a session. Cancelling after choosing another folder left the previous destination in place. When Return did nothing, keypad Enter worked. Check the settings again before importing.
- After export, Finder may be in front. Before continuing, check the session name. After quitting, check the running apps without opening Studio Pro again.

## Ways of going back

The rule for choosing is [B32](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b32).

- **Save New Version:** a further file of the session in the same folder. The sound is not copied, so it does not replace a copy of the sound ([A20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/process.md#a20), [C10](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/vocal-mix-listening.md#c10)). With "Incremental version" you go on in the new file, without it in the old one ([S002](sources.md#s002), vendor documentation)
- **Save to New Folder:** copies the session and the sound that it uses, and leaves unused sound behind. You go on in the copy ([S002](sources.md#s002), vendor documentation)
- **Save As:** only the session file moves to the new place. It still points to the sound in the old folder ([S002](sources.md#s002), vendor documentation)
- **Autosave:** does not run while the song plays ([S002](sources.md#s002), vendor documentation)
- **History:** the list of the steps since the document was opened. It is cleared when you close it, and stays when you save ([S003](sources.md#s003), vendor documentation)

After **Save to New Folder**, check the active path. The copy reopened with all 6 separated tracks and the effect. Whether every file can be read without the original folder is not verified. Keep the originals.

## Copying, grouping and pan

The rules are [B33](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b33), [B7](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b7) and [B8](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b8).

- **Duplicate:** on an instrument track, the copy sends its notes to the instrument of the first track. **Duplicate (Complete):** has an instrument of its own ([S004](sources.md#s004), vendor documentation)
- **Folder Track:** mute and solo work on the tracks inside. Only when a bus is chosen on it do the tracks go through that bus. A track that is taken out afterwards keeps the bus as its output ([S005](sources.md#s005), vendor documentation)
- The panner is "Balance" at first. "Dual" places left and right separately, and "Binaural" changes the width. On a stereo channel, "Balance" changes only the ratio of the two sides ([S006](sources.md#s006), vendor documentation)
- **Solo Safe:** a channel in this state plays along during any solo. Effect channels are in it from the start ([S006](sources.md#s006) and [S007](sources.md#s007), vendor documentation)

For a listening comparison, check the parts after copying. `Duplicate` gave an empty instrument track and `Duplicate (Complete)` kept the notes. Command-clicking solo in the console cleared the solos and repeating it restored them. P set the loop boundaries without starting the loop. Use / to switch it on or off.

## Importing and exporting

The rules are [B34](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b34), [C15](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/vocal-mix-listening.md#c15) and [D6](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/basics.md#d6).

- A track has three modes for the tempo. "Don't Follow" leaves its events alone, "Follow" moves their starts with the tempo, "Timestretch" also stretches them. A file without a tempo in it is not stretched ([S008](sources.md#s008), vendor documentation)
- A new session takes the sample rate of the audio interface, and changing it in the window changes the interface as well ([S009](sources.md#s009), vendor documentation)
- An imported file in another format, such as MP3, is turned into a WAV file in the folder of the session ([S010](sources.md#s010), vendor documentation)
- **Export Stems:** a file is what you hear when you put solo on this track or channel, with its effects ([S011](sources.md#s011), vendor documentation). The list "Channels" leaves out the level of the main output (tried; the manual does not say it)
- **Session Content:** counts only the events on the tracks, not markers or automation. **Auto Tail:** works only with this range ([S011](sources.md#s011), vendor documentation)
- **Bounce Selection:** effects, volume and pan are in the sound of a part with notes, and the new track begins with volume and pan at their first values ([S012](sources.md#s012), vendor documentation)

### Instruments and effects in Codex

Use the + in the instrument list of the console for `Mai Tai` and the + at `Inserts` on the target channel for `Beat Delay`. Search, check the selected result and press Return. Assign the instrument to the track. After a browser drag in Codex, the assignment could not be confirmed. The waveform and octave changed on screen. The delay showed `2-Ch` and `Feedback` at 19.50%. These are display checks. To check the effect in the file, listen or measure during a gap in the source.

### Which tracks survive import and export

- For a new session, open the MIDI file from `File`. Declining the General MIDI instruments left both tracks unassigned. After `Convert To`, `same_midi.py` matched the starts, lengths, pitches and velocities of all 8 notes on 2 tracks. Importing the same file from `Session` into an empty instrument track at bar 1 added only the first track (4 notes).
- With only instrument tracks present, importing 2 WAV files together from `Session` at bar 1 created 2 audio tracks. Check for overlap when an audio track is selected.
- Check the MIDI file separately from the sound. Hiding the hi-hat track and muting it in separate exports both left all 29 drum notes in the MIDI file.

### Checks on the exported sound

| Check | What to compare |
|---|---|
| Bounce | `Bounce Selection` replaced an audio event on its track. For MIDI it created an audio track and muted the part. With `Bounce to New Track` and `Beat Delay`, echoes were present at 1.1–1.2 seconds where the source was silent. Check the event name and any `(2)` suffix in `Bounces`. |
| Files and length | 2 checked tracks without instruments produced no WAV files. For an 8-second range, the 44.1 kHz bounce had 352800 frames (32-bit float). The 48 kHz mix and stems at 24 bits had 383998 frames. A mix from a new 48 kHz session had 384000. Check the [frame count](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md#export-the-whole-song), especially when changing rates. |
| Level | After an attempt to type −6 dB, the main fader still showed −7.2 dB. The track export was about 7.18 dB below the channel export. At R56 the stereo left side fell by about 7.16 dB from centre and the right stayed level. Centred mono gave about −3 dB on each side. |
| Fade | With a straight line from 0 to −12 dB between 4 and 6 seconds, the mix measured about −1.5, −4.5, −7.5 and −10.5 dB relative to the source at 4.25, 4.75, 5.25 and 5.75 seconds. Whether channel exports omit this automation is not verified. |

## Transposing

The steps for the key are in the [skill](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/key.md).

- **Global Transpose:** from −12 to +12 semitones, for tracks with notes and tracks with sound, as far as "Follow Global Transpose" is on ([S013](sources.md#s013), vendor documentation)

Check the sounding key in exported audio. On a track opened from MIDI, `Follow Global Transpose` was off. Turning it on and setting the global shift to +1 left all 8 exported MIDI pitches unchanged. With the shift back at 0, raising the first note in the piano roll changed only that note from MIDI 69 to 70 in the file.

## Separation and assistants

What to expect from separated sound is in [B17](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b17) to [B20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b20).

- **Separate Stems:** needs an extension that is installed separately. The stems arrive in a folder below the track, and the last settings are kept ([S014](sources.md#s014), vendor documentation)
- **What stays on the computer:** taking out notes and drums, separating stems, and finding chords run locally, and no sound is sent (section 9.1 of the licence agreement, [S001](sources.md#s001))
- **What is sent:** the functions of Moises work on servers in the United States and get the sound (section 9.3, [S001](sources.md#s001))
- **What is sent, too:** Studio Assistant works in the cloud and gets data of the session (section 9.5, [S001](sources.md#s001))

### Checks on generated sounds

- Keep the original. All 6 stems covered the full 8 seconds, but their sum differed from the input. The difference was about −32.34 dB relative to the input. This does not measure how well real instruments are separated.
- Check the timing even when the pitches match. For 4 notes each at 440 Hz and 220 Hz, all 8 pitches matched. The largest start errors were about 9.4 ms and 132.3 ms respectively. A single C major chord appeared as C on the chord track.
- Count hits before splitting by pitch. For 16 identical hits there were 16 hi-hat and 13 snare notes. Both appeared near 13 of the hits. `Explode Pitches to Tracks` kept all 29 notes, including the extra detections.

## Supplied sounds

- The agreement allows the audio and music files that are supplied with Studio Pro only for purposes that are not commercial. A video or a sound on a social platform counts as allowed, also when it earns money. A release on a streaming service is not allowed (section 5.9, [S001](sources.md#s001))
- The section does not say whether the sounds of a supplied instrument, played from your own notes, count as such files. Ask the maker before you release a song with them outside of social platforms (inference)

## What could not be confirmed

- No page on the web with the text of this licence agreement was found. It was read in the file that comes with the app.
- The maker has not published how the separation works, nor any numbers for its performance.
- The English names were checked in the manual, not on an English screen. The Japanese names in the two tables were read on the screen.
