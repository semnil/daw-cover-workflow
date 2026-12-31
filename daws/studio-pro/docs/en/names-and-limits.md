# Names and limits in Studio Pro

[日本語](../ja/names-and-limits.md)

This page lists Studio Pro names and limitations for features covered in the [common guide](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/README.md). For step-by-step instructions, see [operations](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md), [instruments and effects](../../skills/daw-cover-workflow-for-studio-pro/references/instruments.md), [screen](../../skills/daw-cover-workflow-for-studio-pro/references/screen.md).

"Vendor documentation" is what the maker writes about its own product. "Tried" is what was seen on the screen or measured in files with version 8.2.2, in small sessions and mostly once.

## Names on the Japanese screen

The skill uses the English names of the manual. The right side was read on the screen of 8.2.2.

| English name | Japanese screen |
|---|---|
| `File` / `Edit` / `Session` | `ファイル` / `編集` / `セッション` |
| `Track` / `Event` / `Audio` / `Transport` | `トラック` / `イベント` / `オーディオ` / `トランスポート` |
| `New Session` | `新規...` |
| `Stretch Audio Files to Session Tempo` | `オーディオファイルをテンポにストレッチ` |
| `Save New Version` / `Restore Version` | `新規バージョンを保存...` / `バージョンを復元...` |
| `Save to New Folder` | `新規フォルダーに保存...` |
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

The steps are in [Codex on a Mac](../../skills/daw-cover-workflow-for-studio-pro/references/screen.md#codex-on-a-mac) of the skill. They were tried with the desktop app on a Japanese screen, with computed sound and MIDI. How exact the work is on a whole song, and how the result sounds, is not verified.

- The menus answer even when the controls of the tracks can only be seen in the picture. After `AXError.failure`, look at the screen before you press again. The full screen helps with some controls. Dialogs can still refuse.
- Check the folder each time you begin a session. After a cancelled choice, the earlier folder can still be set. When Return does not create the session, Enter on the number pad can.
- Add instruments and effects with the + in the console. Dragging them from the browser is not verified.
- After an export, the Finder can be in front. Check the name of the session before you go on. After quitting, look at the list of running apps, and do not open Studio Pro again for it.

## Ways of going back

The rule for choosing is [B32](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b32).

- **Save New Version:** a further file of the session in the same folder. The sound is not copied, so it does not replace a copy of the sound ([A20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/process.md#a20), [C10](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/vocal-mix-listening.md#c10)). With "Incremental version" you go on in the new file, without it in the old one ([S002](sources.md#s002), vendor documentation)
- **Save to New Folder:** copies the session and the sound that it uses, and leaves unused sound behind. You go on in the copy ([S002](sources.md#s002), vendor documentation). The copy opens with its tracks and effects (tried). Whether it needs the first folder for a file is not verified, so keep that folder
- **Save As:** only the session file moves to the new place. It still points to the sound in the old folder ([S002](sources.md#s002), vendor documentation)
- **Autosave:** does not run while the song plays ([S002](sources.md#s002), vendor documentation)
- **History:** the list of the steps since the document was opened. It is cleared when you close it, and stays when you save ([S003](sources.md#s003), vendor documentation)

## Copying, grouping and pan

The rules are [B33](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b33), [B7](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b7) and [B8](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b8).

- **Duplicate:** The new instrument track starts without notes (tried). According to the manual, notes entered on that track play through the original instrument (not verified on screen). **Duplicate (Complete):** The new track includes the notes (tried) and has its own instance of the instrument ([S004](sources.md#s004), vendor documentation).
- **Folder Track:** mute and solo work on the tracks inside. Only when a bus is chosen on it do the tracks go through that bus. A track that is taken out afterwards keeps the bus as its output ([S005](sources.md#s005), vendor documentation)
- The panner is "Balance" at first. "Dual" places left and right separately, and "Binaural" changes the width. On a stereo channel, "Balance" changes only the ratio of the two sides ([S006](sources.md#s006), vendor documentation)
- **Solo Safe:** a channel in this state plays along during any solo. Effect channels are in it from the start ([S006](sources.md#s006) and [S007](sources.md#s007), vendor documentation)

### Movement and stereo width

The table pairs the English manual with the Japanese manuals for [Presence](https://fenderstudiopromanual.fender.com/ja/Content/Built-In_Instruments_Topics/Presence.htm) and [the console](https://fenderstudiopromanual.fender.com/ja/Content/Mixing_Topics/The_Console.htm). The complete sequence is not verified on screen.

| English manual | Japanese manual |
|---|---|
| `FX B` / `Pan` | `FX B` / `Pan` |
| `Speed` / `Sync` / `Depth` | `Speed` / `Sync` / `Depth` |
| `Binaural` | `バイノーラル` |

- In Presence, `Pan` moves the sound between the speakers. `Sync` ties its speed to the tempo. `Depth` sets how far it moves. The width control in the chorus changes the modulation of a delay ([S016](sources.md#s016)).
- The `Binaural` panner changes a stereo channel's width ([S006](sources.md#s006)). [Test the depth first](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md#trace-left-right-movement) and adjust the width on that channel only if needed (inference).

## Importing and exporting

The rules are [B34](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b34), [C15](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/vocal-mix-listening.md#c15) and [D6](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/basics.md#d6).

- A track has three modes for the tempo. "Don't Follow" leaves its events alone, "Follow" moves their starts with the tempo, "Timestretch" also stretches them. A file without a tempo in it is not stretched ([S008](sources.md#s008), vendor documentation)
- A new session takes the sample rate of the audio interface, and changing it in the window changes the interface as well ([S009](sources.md#s009), vendor documentation)
- An imported file in another format, such as MP3, is turned into a WAV file in the folder of the session ([S010](sources.md#s010), vendor documentation)
- **A MIDI file with several tracks:** opened from "File", it becomes a new session with all of its tracks. Imported from "Session", only its first track arrives (tried)
- **Convert To:** the MIDI file also holds hidden and muted tracks (tried)
- **Export Stems:** a file is what you hear when you put solo on this track or channel, with its effects ([S011](sources.md#s011), vendor documentation). The list "Channels" leaves out the level of the main output (tried; the manual does not say it). A track of notes without an instrument gives no file, even when it is ticked (tried)
- **Session Content:** counts only the events on the tracks, not markers or automation. **Auto Tail:** works only with this range ([S011](sources.md#s011), vendor documentation)
- **Bounce Selection:** effects, volume and pan are in the sound of a part with notes, and the new track begins with volume and pan at their first values ([S012](sources.md#s012), vendor documentation)
- **Bounce to New Track:** puts the effects into the sound of an event as well. "Bounce Selection" leaves them out there (tried)
- **Length of a file:** it can be a few frames shorter than its range (tried). When files must line up, [count the frames](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md#export-the-whole-song)

## Transposing

The steps for the key are in the [skill](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/key.md).

- **Global Transpose:** from −12 to +12 semitones, for tracks with notes and tracks with sound, as far as "Follow Global Transpose" is on ([S013](sources.md#s013), vendor documentation)
- That setting is off at first on tracks from a MIDI file. An exported MIDI file keeps the written pitches, so check the key in the sound (tried)

## Separation and assistants

What to expect from separated sound is in [B17](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b17) to [B20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/en/sound.md#b20).

- **Separate Stems:** needs an extension that is installed separately. The stems arrive in a folder below the track, and the last settings are kept ([S014](sources.md#s014), vendor documentation)
- **What stays on the computer:** taking out notes and drums, separating stems, and finding chords run locally, and no sound is sent (section 9.1 of the licence agreement, [S001](sources.md#s001))
- **What is sent:** the functions of Moises work on servers in the United States and get the sound (section 9.3, [S001](sources.md#s001))
- **What is sent, too:** Studio Assistant works in the cloud and gets data of the session (section 9.5, [S001](sources.md#s001))
- **The sum of the stems** is not exactly the original, so keep the original (tried)
- **Notes taken out of sound:** the pitch can be right and the start late, and one hit of a drum can become two notes. Check both before you use them (tried)

## Supplied sounds

- The agreement allows the audio and music files that are supplied with Studio Pro only for purposes that are not commercial. A video or a sound on a social platform counts as allowed, also when it earns money. A release on a streaming service is not allowed (section 5.9, [S001](sources.md#s001))
- The section does not say whether the sounds of a supplied instrument, played from your own notes, count as such files. Ask the maker before you release a song with them outside of social platforms (inference)

## Listening markers

The following labels come from the [English manual](sources.md#s015) and the [Japanese manual](https://fenderstudiopromanual.fender.com/ja/Content/Mixing_Topics/Using_the_Marker_Track.htm). They are not verified on screen.

| English manual | Japanese manual |
|---|---|
| `Marker Track` | `マーカートラック` |
| `Add Marker Track` | `マーカートラックを追加` |

- Extra marker tracks can use beats or absolute time. The plus button in the Inspector skips an occupied position. The session boundaries can define the export range ([S015](sources.md#s015)).
- Keep the review markers on their own track and share a jump for simultaneous issues (inference). [Saving and checking the jumps](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md#mark-passages-for-listening) is not verified on screen.

## What could not be confirmed

- No page on the web with the text of this licence agreement was found. It was read in the file that comes with the app.
- The sources reviewed for this guide did not describe how Studio Pro separates audio or report measurements of separation accuracy.
- The English names were checked in the manual, not on an English screen. The Japanese names in the two tables were read on the screen.
