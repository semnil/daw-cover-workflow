# Logic Pro での名前と限界

[English](../en/names-and-limits.md)

[共通版の基礎知識](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/README.md) で取り上げた機能について、Logic Pro での名称と制約をまとめた。具体的な手順は英語のスキルにある。[操作](../../skills/daw-cover-workflow-for-logic-pro/references/operations.md)、[音源とエフェクト](../../skills/daw-cover-workflow-for-logic-pro/references/instruments.md)、[画面](../../skills/daw-cover-workflow-for-logic-pro/references/screen.md)。

「作った会社の説明」は、作った会社が自分の製品について書いた物。「本人の話」は、1 人の経験で、ほかの人に当てはまるとは限らない。

## 戻る仕組み

選び方の決まりは [B32](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b32)。

- **代替トラック:** 同じトラックで、別の音符や並びを試す。チャンネルストリップとプラグインは共有する ([S009](sources.md#s009)、作った会社の説明)
- **代替プロジェクト:** ミックスや設定の違う、プロジェクトの版。同じ音のファイルを共有するので、音の写しの代わりにはならない ([A20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/process.md#a20)、[C10](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/vocal-mix-listening.md#c10))。保存のたびに、版ごとに 10 個まで控えが残る ([S002](sources.md#s002) と [S010](sources.md#s010)、作った会社の説明)
- **フリーズ:** 一時的な音声化。フリーズしたトラックは編集できず、複数の出口を持つ音源には使えない。「ソースのみ」と「プリフェーダー」は、効果まで含むかが違う ([S011](sources.md#s011)、作った会社の説明)
- **所定の場所にバウンス:** 音声ファイルを作る。元の音符と設定は失われ、取り消すと戻る ([S012](sources.md#s012) と [S013](sources.md#s013)、作った会社の説明)
- **フラット化** と **フラット化して結合:** テイクを 1 本にまとめ、今選んでいない部分を消す ([S030](sources.md#s030)、作った会社の説明)

## まとめ方、送り方、パン

決まりは [B33](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b33)、[B7](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b7)、[B8](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b8)。

- **フォルダスタック:** 音の通り道を変えない。**サミングスタック:** トラックをバスに集め、親の効果が全部に効く ([S014](sources.md#s014)、作った会社の説明)
- サミングスタックから外したトラックは、出口がステレオ出力に変わる ([S015](sources.md#s015)、作った会社の説明)
- センドには「ポストパン」「ポストフェーダー」「プリフェーダー」がある。「プリフェーダー」は、音量を下げても送り続ける ([S016](sources.md#s016)、作った会社の説明)
- ステレオのトラックのつまみは、はじめは「バランス」。広がりごと動かす時と、左と右を別々に置く時は、「ステレオパン」に替える ([S004](sources.md#s004) と [S017](sources.md#s017)、作った会社の説明)
- **Stereo Delay** には、こだまを拍からずらす「Deviation」という値がある ([S005](sources.md#s005)、作った会社の説明)

## 取り込み、メーター、書き出し

決まりは [B34](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b34)、[C2](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/vocal-mix-listening.md#c2)、[C15](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/vocal-mix-listening.md#c15)、[D6](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/basics.md#d6)。

- **Flex** は音を伸び縮みさせ、**スマートテンポ** はテンポに合わせる。Flex がオンだと、取り込んだファイルがプロジェクトのテンポに合わせて変わる。「新規リージョンの先頭までトリム」は、始まりを最初の拍に合わせて切る ([S018](sources.md#s018)、作った会社の説明)
- サンプルレートがプロジェクトと違うファイルは、別の高さで鳴ることがある ([S029](sources.md#s029)、作った会社の説明)
- 出口で音割れしていなければ、途中のトラックが赤くなっても問題ない ([S008](sources.md#s008)、作った会社の説明)
- **ノーマライズ** には 3 つの選び方がある。オフは何もしない。オンは、一番大きい瞬間が上限に届くまで上げる。間の設定は、上限を超えた時だけ下げる ([S019](sources.md#s019) と [S031](sources.md#s031)、作った会社の説明)
- **オーディオテールを含める** は、響きの終わりまで含める。仕上げ用のプラグインがあると長くなりすぎることがあるので、その時は終わりを手で決める ([S019](sources.md#s019)、作った会社の説明)

## 自動で合わせる機能

決まりは [B35](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b35) と [A18](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/process.md#a18)。

- **Match EQ:** 平均の音の成分を合わせる。強弱は合わせない ([S007](sources.md#s007)、作った会社の説明)
- **Flex Pitch:** 1 音ずつの旋律を音符にする。和音では間違うことがある ([S022](sources.md#s022)、作った会社の説明)
- **ドラムトラックを置き換え/ダブリング:** 1 種類のドラムだけのトラックに使う。「相対しきい値」で、どの音を音符にするかが決まる ([S023](sources.md#s023)、作った会社の説明)
- **Mastering Assistant:** ミックスが終わってから、出口に入れる。大きさのつまみの中央は約 -14 LUFS で、必ず守る値ではないと Apple は書いている。書き出す前に「Bypass」と「Loudness Compensation」を切る ([S001](sources.md#s001)、[S024](sources.md#s024)、[S025](sources.md#s025)、作った会社の説明)
- **ヒューマナイズ:** 位置、強さ、長さに、でたらめな値を足す ([S027](sources.md#s027)、作った会社の説明)
- **グルーブテンプレート:** 元のリージョンを消すと効かなくなる ([S028](sources.md#s028)、作った会社の説明)
- MIDI のリージョンは、キーの変化に合わせて動かせる。はじめはオフ。コードトラックに合わせられるのは、Session Player とパターンのリージョンだけ ([S026](sources.md#s026)、作った会社の説明)

## Stem Splitter

分けた音に何を期待できるかは [B17](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b17) から [B20](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/sound.md#b20) まで。

- M1 以降の Mac が要る。ドラムは、1 つずつの打楽器にも分けられる ([S021](sources.md#s021)、作った会社の説明)
- 13.0 からは、リージョンの音量の調整が結果に反映される。48 kHz のプロジェクトでドラムの分割がずれる不具合は、13.0.1 で直った ([S020](sources.md#s020)、作った会社の説明)
- 2025 年の感想では、響きやこだまは元の楽器のステムに残った ([S006](sources.md#s006)、本人の話)。前の版への 2024 年の感想では、こだまの質が落ちた ([S003](sources.md#s003)、本人の話)

## 試聴用のマーカー

- 選択中のセットで、表示するマーカーと追加先が決まる（[S032](sources.md#s032)）。一覧で位置と長さを確認でき、名前からその位置に移動できる（[S033](sources.md#s033)）。長い名前は画面に収まらないことがある（[S034](sources.md#s034)）。
- マーカーリストの「オプション」→「作成」では、位置が次の小節の頭にずれることがある。小節の途中では「正確に作成」を使う（[S035](sources.md#s035)）。
- 暫定版では試聴用のセットを分け、利用者が切り替えて戻れるよう元のセット名を記録する（推論）。[保存と移動先を確かめる手順](../../skills/daw-cover-workflow-for-logic-pro/references/operations.md#mark-passages-for-listening)（英語）は画面で未確認。

## 確かめられなかったこと

- 今回確認した資料では、Stem Splitter の音源分離の仕組みや分離精度を示す数値は確認できなかった。
- 名前は、日本語版では Apple の日本語の案内、英語版では英語の案内で確かめた。実際の画面で同じ表示かは確かめていない。
