# Studio Pro での名前と限界

[English](../en/names-and-limits.md)

[共通版の基礎知識](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/README.md) で取り上げた機能について、Studio Pro での名称と制約をまとめた。具体的な手順は英語のスキルにある。[操作](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md)、[音源とエフェクト](../../skills/daw-cover-workflow-for-studio-pro/references/instruments.md)、[画面](../../skills/daw-cover-workflow-for-studio-pro/references/screen.md)。

「作った会社の説明」は、作った会社が自分の製品について書いた物。「試した」は、8.2.2 の画面で見たか、ファイルを測ったこと。小さなセッションで、多くは 1 回だけ試した。

## 日本語の画面での名前

スキルは、英語の説明書の名前で書いてある。右側は、8.2.2 の画面で読んだ。

| 英語の名前 | 日本語の画面 |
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

次の項目は、英語の説明書に名前が出てこない。スキルでは、場所で説明してある。

| すること | 日本語の画面 |
|---|---|
| ファイルを取り込む | `セッション` → `ファイルをインポート...` |
| 打った時間へ移る | `トランスポート` → `時間へ移動...` |
| 選んだ所をくり返しの範囲にする、くり返しを入れる | `トランスポート` → `選択をループ`、`ループ有効` |
| イベントの頭を、再生位置で切る | `イベント` → `スタートからカーソルまでトリム` |
| イベントの消音を外す | `イベント` → `イベントのミュートを解除` |
| 選んだ物を、再生位置へ動かす | `編集` → `カーソルへ移動` |
| トラックの名前を、そのチャンネルに付ける | `トラック` → `トラック名をチャンネルに適用` |
| 音量の変化の線を描く | フェーダーを右クリック → `オートメーション "ボリューム" を編集` |

## Mac での Codex

手順はスキルの [Codex on a Mac](../../skills/daw-cover-workflow-for-studio-pro/references/screen.md#codex-on-a-mac) (英語) にある。デスクトップアプリ版で、日本語の画面と、計算で作った音と MIDI を使って試した。1 曲を通したときの正確さと、できた音の聞こえ方は、確かめていない。

- トラックのボタンが画像でしか見えないときも、メニューは操作できる。`AXError.failure` が出たら、押し直す前に画面を見る。フルスクリーンにすると、押せるようになるボタンがある。ダイアログでは、それでも断られることがある。
- 新しいセッションを作るたびに、保存先を確かめる。選び直しをキャンセルすると、前の保存先のままになることがある。Return で作れないときは、テンキーの Enter で作れることがある。
- 音源とエフェクトは、コンソールの ＋ から足す。ブラウザーから引きずる方法は、確かめていない。
- 書き出した後は、Finder が手前に出ることがある。続ける前に、セッションの名前を確かめる。終了した後は、起動中のアプリの一覧を見る。確かめるために Studio Pro を開き直さない。

## 戻る仕組み

選び方の決まりは [B32](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b32)。

- **新規バージョンを保存:** 同じフォルダーに、セッションのファイルをもう 1 つ作る。音は写さないので、音の写しの代わりにはならない ([A20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/process.md#a20)、[C10](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/vocal-mix-listening.md#c10))。「増分バージョン」を入れると新しい方で、入れないと元の方で作業が続く ([S002](sources.md#s002)、作った会社の説明)
- **新規フォルダーに保存:** セッションと、使っている音を写す。使っていない音は写さない。作業は写しの方で続く ([S002](sources.md#s002)、作った会社の説明)。写しを開くと、トラックとエフェクトが残っている (試した)。元のフォルダーのファイルが要るかは確かめていないので、元のフォルダーを残す
- **別名で保存:** セッションのファイルだけが新しい場所へ行く。音は、元のフォルダーの物を指したまま ([S002](sources.md#s002)、作った会社の説明)
- **自動保存:** 再生している間は行われない ([S002](sources.md#s002)、作った会社の説明)
- **履歴:** 開いてからの操作の一覧。閉じると消え、保存しただけなら残る ([S003](sources.md#s003)、作った会社の説明)

## 写し方、まとめ方、パン

決まりは [B33](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b33)、[B7](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b7)、[B8](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b8)。

- **複製:** 音源トラックの音符はコピーされない (試した)。説明書によると、複製先で入力した音符は元のトラックの音源で鳴る (画面では未確認)。**複製（完全）:** 音符もコピーされ (試した)、複製先には独立した音源が割り当てられる ([S004](sources.md#s004)、作った会社の説明)
- **フォルダートラック:** 消音とソロは、中のトラックに効く。バスを選んだときだけ、中のトラックがそのバスを通る。後で外へ出したトラックは、出口がそのバスのまま残る ([S005](sources.md#s005)、作った会社の説明)
- 左右のつまみは、はじめは「バランス」。「デュアル」は左と右を別々に置き、「バイノーラル」は広がりを変える。ステレオのチャンネルでは、「バランス」は左右の割合だけを変える ([S006](sources.md#s006)、作った会社の説明)
- **ソロセーフ:** これが入ったチャンネルは、どのソロの間も一緒に鳴る。効果用のチャンネルは、はじめから入っている ([S006](sources.md#s006) と [S007](sources.md#s007)、作った会社の説明)

### 左右の揺れとステレオの広がり

表では英語の説明書と、日本語の説明書の [Presence](https://fenderstudiopromanual.fender.com/ja/Content/Built-In_Instruments_Topics/Presence.htm) と[コンソール](https://fenderstudiopromanual.fender.com/ja/Content/Mixing_Topics/The_Console.htm)の項目名を対応させた。一連の手順は画面では未確認。

| 英語の説明書 | 日本語の説明書 |
|---|---|
| `FX B` / `Pan` | `FX B` / `Pan` |
| `Speed` / `Sync` / `Depth` | `Speed` / `Sync` / `Depth` |
| `Binaural` | `バイノーラル` |

- Presence の `Pan` は音を左右に動かす。`Sync` で動く速さをテンポに合わせ、`Depth` で動く大きさを決める。コーラスの幅のつまみは、音を遅らせる時間の揺れを変える（[S016](sources.md#s016)）。
- 「バイノーラル」はステレオのチャンネルの広がりを変える（[S006](sources.md#s006)）。[揺れの深さを先に試し](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md#trace-left-right-movement)、必要なときだけそのチャンネルの広がりを調整する（推論）。

## 取り込みと書き出し

決まりは [B34](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b34)、[C15](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/vocal-mix-listening.md#c15)、[D6](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/basics.md#d6)。

- トラックには、テンポへの付いていき方が 3 つある。「追従しない」はイベントをそのままにし、「追従」は始まりをテンポに合わせて動かし、「タイムストレッチ」は伸び縮みもさせる。テンポの情報が無いファイルは、伸び縮みしない ([S008](sources.md#s008)、作った会社の説明)
- 新しいセッションのサンプルレートは、オーディオ機器に合う。窓の中で変えると、機器の方も変わる ([S009](sources.md#s009)、作った会社の説明)
- MP3 など別の形式のファイルを取り込むと、セッションのフォルダーの中に WAV が作られる ([S010](sources.md#s010)、作った会社の説明)
- **トラックがいくつもある MIDI ファイル:** 「ファイル」から開くと、全部のトラックが入った新しいセッションになる。「セッション」から取り込むと、最初のトラックしか入らない (試した)
- **変換先:** 書き出した MIDI には、隠したトラックと消音したトラックも入る (試した)
- **ステムをエクスポート:** できるファイルは、そのトラックやチャンネルをソロにして聞いた音と同じで、効果も入る ([S011](sources.md#s011)、作った会社の説明)。「チャンネル」の一覧から作ったファイルには、メインの出口の音量が入らない (試した。説明書には書かれていない)。音源の無い音符のトラックは、チェックを入れてもファイルができない (試した)
- **セッションコンテンツ:** トラックの上のイベントだけを数え、マーカーや変化の線は数えない。**自動テイル:** この範囲のときだけ使える ([S011](sources.md#s011)、作った会社の説明)
- **選択をバウンス:** 音符のパートでは、効果、音量、左右が音に入る。新しいトラックの音量と左右は、はじめの値になる ([S012](sources.md#s012)、作った会社の説明)
- **新規トラックにバウンス:** 音のイベントでも、エフェクトが音に入る。「選択をバウンス」では入らない (試した)
- **ファイルの長さ:** 書き出す範囲より、数フレーム短いことがある (試した)。ファイルどうしの長さをそろえるときは、[フレームを数える](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md#export-the-whole-song) (英語)

## 高さを変える

キーの手順は [スキル](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/key.md) (英語) にある。

- **グローバルトランスポーズ:** −12 から +12 半音まで。音符のトラックにも音のトラックにも、「グローバルトランスポーズに従う」が入っていれば効く ([S013](sources.md#s013)、作った会社の説明)
- MIDI ファイルから作ったトラックでは、この設定がはじめは切れている。書き出した MIDI の音の高さは、書いたときのまま変わらない。キーは音で確かめる (試した)

## 音の分割と、AI の機能

分けた音に何を期待できるかは [B17](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b17) から [B20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b20) まで。

- **ステムを分割:** 別に入れる拡張機能が要る。分けた音はトラックの下のフォルダーに入り、前に選んだ設定が残る ([S014](sources.md#s014)、作った会社の説明)
- **コンピューターの中で終わる物:** 音符とドラムの抽出、ステムの分割、コードの検出は手元で動き、音は送られない (使用許諾契約の 9.1、[S001](sources.md#s001))
- **送られる物:** Moises の機能は、アメリカにあるサーバーで動き、音がそこへ送られる (9.3、[S001](sources.md#s001))
- **ほかに送られる物:** Studio Assistant はクラウドで動き、セッションの情報が送られる (9.5、[S001](sources.md#s001))
- **分けた音の合計:** 元の音と完全には同じにならない。元の音を残しておく (試した)
- **音から取り出した音符:** 高さが合っていても、始まりが遅れることがある。ドラムの 1 打が、2 つの音符になることもある。使う前に両方を確かめる (試した)

## 付属の音

- 契約では、Studio Pro に付いてくる音声と音楽のファイルは、商売でない目的にだけ使える。SNS に出す動画や音は、収入があっても許される。配信サービスで曲として出すことは、許されない (5.9、[S001](sources.md#s001))
- 付属の音源を自分の音符で鳴らした音が、このファイルに当たるかは、書かれていない。SNS の外で曲を出す前に、作った会社へ聞く (推論)

## 試聴用のマーカー

次の名前は[英語の説明書](sources.md#s015)と[日本語の説明書](https://fenderstudiopromanual.fender.com/ja/Content/Mixing_Topics/Using_the_Marker_Track.htm)で確認した。画面では未確認。

| 英語の説明書 | 日本語の説明書 |
|---|---|
| `Marker Track` | `マーカートラック` |
| `Add Marker Track` | `マーカートラックを追加` |

- 追加したマーカートラックの位置は拍と実時間のどちらでも指定できる。インスペクターのプラスボタンでは、すでにマーカーがある位置には追加できない。セッションの両端は書き出す範囲の指定に使える（[S015](sources.md#s015)）。
- 試聴専用のトラックを用意し、同じ位置の疑問点はまとめて移動できるようにする（推論）。[保存と移動先を確かめる手順](../../skills/daw-cover-workflow-for-studio-pro/references/operations.md#mark-passages-for-listening)（英語）は画面で未確認。

## 確かめられなかったこと

- この使用許諾契約の文章が載った Web ページは、見つからなかった。アプリに付いてくるファイルで読んだ。
- 今回確認した資料では、Studio Pro の音源分離の仕組みや分離精度を示す数値は確認できなかった。
- 英語の名前は説明書で確かめ、英語の画面では確かめていない。2 つの表の日本語の名前は、画面で読んだ。
