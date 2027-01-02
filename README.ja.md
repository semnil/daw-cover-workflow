# DAW cover workflow

[English](README.md)

この手順では、音楽制作ソフト (DAW) で既存曲のオケ (歌の入っていない伴奏) と、歌の練習に使うガイドメロディー (お手本の旋律) を作る。

- **Claude Code と Codex と Grok 用のスキル。** [`skills/daw-cover-workflow/`](skills/daw-cover-workflow/SKILL.md) (英語) は、音源分離から完成ファイルの受け渡しまで、AI が行う作業と利用者に確認することを示す。付属のスクリプトは手元のパソコンで音声と MIDI を調べ、音符の過不足、音の高さ、音量、左右の広がり、音の始まりと終わり、キーに合わない音を確認する。
- **基礎知識。** [`docs/ja/`](docs/ja/README.md) では、初心者向けに用語、制作の流れ、音作り、歌の録音、ミックス、聞き比べを解説する。各項目に出典を示し、資料の見解がどの程度一致するかと、何を根拠にしたかを区別している。

AI は準備と測定を補助し、画面操作の機能が使える環境では操作も代行する。音を聴いて採用を決めるのは利用者である。

## 曲ができるまで

作業を始める前に、利用者が [プロジェクトを保管するフォルダーを選ぶ](skills/daw-cover-workflow/references/start.md#choose-the-project-folder)（英語）。AI は選択を待ち、一時フォルダーに当たらないかを調べてから分析を始める。ファイルを読み込む前に、DAW が実際に保存した場所も確認する。

まず、何に使うか、何を変えずに残すかを確認する。図は標準の順序を示す。曲の記録には、決めたことと仮に置いたことを分けて書き、回答を待つ間に何ができるかも残す。再開するときは作業をやり直す前に、現在のファイルと版を確認する。[確認済みの作業](skills/daw-cover-workflow/SKILL.md#avoid-repeating-work)（英語）は、条件が変わっていなければ活用する。修正中は変更した箇所とその影響が及ぶ範囲を調べ、完成版では必要な検査をすべて行う。

プロジェクトを作る前、音源を分離する前に [原曲のサンプリングレート](skills/daw-cover-workflow/references/start.md#choose-the-project-sample-rate)（音を毎秒何回記録するか）を調べる。既定は 48 kHz。原曲と異なる場合は、48 kHz に変換したコピーを使うか、原曲と同じレートで制作するかを利用者が選ぶ。原曲のファイルはそのまま残す。DAW の標準機能で変換できるときはそれを使う。分析や分離の前に、作業用ファイルの実際のレートを確認する。

```mermaid
flowchart TD
    location["プロジェクトの保存先を選ぶ"] --> first
    subgraph first["オケを作る前"]
        direction LR
        rights["1. 権利"] --> rate["サンプリング<br>レートを確認"] --> tempo["2. テンポと<br>曲の構成"] --> chooseDaw["2a. 制作に使う<br>DAW を選ぶ"] --> guide["3. ガイド<br>メロディー"]
    end
    first --> backing["4. DAW に付属の<br>音源だけで<br>オケを作る"]
    backing --> try{{"今、ほかの音と<br>比べるパートがある?"}}
    try -- はい --> sounds["5. そのパートを<br>ほかの音と<br>比べる"]
    try -- いいえ --> package["6. 渡す物を<br>まとめる"]
    sounds --> package
    package --> singer["7. 歌い手と<br>条件、キーを<br>決める"]
    singer --> settled
    subgraph settled["それぞれ、要るときだけ行う"]
        direction LR
        change["キーを<br>変える"] --> waiting["5. 待たせた<br>パートを<br>比べる"] --> again["渡し直す"]
    end
    settled --> ready{"この版で本番録音を<br>してよい?"}
    ready -->|はい| later
    ready -->|いいえ| review["残る確認や判断を<br>済ませる"]
    review --> ready
    subgraph later["8 と 10 はまだ試していない。9 は伴奏だけで試した"]
        direction LR
        record["8. 歌を録り、<br>雑音と音程を<br>直す"] --> mix["9. ミックスと<br>マスタリング"] --> publish["10. 公開"]
    end
    classDef optional stroke-dasharray: 5 5
    class sounds,change,waiting,again optional
```

分析が終わったら、短く試作する前に [制作に使う DAW を選ぶ](skills/daw-cover-workflow/references/start.md#choose-the-production-daw)（英語）。AI が、使える道具のうち、どれが曲の条件に合うかを調べ、利用者が選ぶ。すでに選んだ DAW が記録にあり、今も使える場合は聞き直さない。分析だけなら制作に使う DAW は決めなくてよい。

制作を依頼すると、AI は [分離した音源から音を鳴らせる下書きを作る](skills/daw-cover-workflow/SKILL.md#from-stems-to-a-playable-draft)（英語）。対象の各パートを MIDI（音符や演奏のデータ）にして楽器を割り当てる。音の出るタイミングや音の重なりを原曲と比べ、誤りを直して再確認する。利用者が許可した範囲で、指定の中断点を守り、工程ごとに指示を待たずに進める。

全曲・全楽器を対象に、AI は [鳴るはずの MIDI の音符と楽器が実際に出した音を一つずつ照合する](skills/daw-cover-workflow/references/export.md#check-every-midi-note-against-audio)（英語）。抜けた音を直して再度書き出し、復旧を確かめてから、突出する音の音量や音色を合わせる。未確認の音があれば下書きは未完とする。

不協和音や打音の過不足、単音だけが大きく聞こえる箇所が残ったら、AI は [試聴時にすぐ移動できる目印を付ける](skills/daw-cover-workflow/references/daw.md#mark-passages-for-listening)（英語）。確認できた事実と原因の推定を分け、既存のマーカーや範囲を保ち、保存後に各位置へ移動できるか確かめる。

AI は [試聴前の暫定版を保存して作業を止める](skills/daw-cover-workflow/SKILL.md#set-up-the-draft-for-listening)（英語）。制作した伴奏とガイドメロディーは一緒に鳴る状態にする。原曲のフルミックスは独立したトラックに表示し、ミュート（消音）しておく。分離した音源は消音し、非表示にするか、グループを折りたたむ。分離した歌だけは、ガイドの隣に表示したままでもよい。歌とガイドを切り替えて比べるため。試聴前に原曲と演奏版の同じ区間で再生音量をそろえ、ピーク（音の最大値）を確認する。原音ファイルと楽器同士の音量バランスは変えない。原曲と演奏版を同じ位置で音が混ざらないように切り替える方法と、伴奏を鳴らしたままガイドだけを消したり戻したりする方法を伝える。各パートの合否は利用者が聴いて決める。

段階 4 の終わりに、利用者が段階 5 で比べるパートを選ぶ。何も選ばなくても、一部を段階 7 まで待たせてもよい。点線の枠はそれぞれ必要なときだけ行う。キーが決まったら、変更が必要な場合だけキーを変える。キーが同じでも、選んで待たせたパートは比べる。渡し直すのは、渡した音が変わり、利用者が渡し直すと決めたときだけ。

歌を録らずに伴奏だけを配るときは、段階 4 か 5 から段階 9 の [DAW でのミックスとマスタリング](skills/daw-cover-workflow/references/master.md)（英語）へ進める。1 つの DAW で試した。録った歌を入れた形では未確認。

2 つの版を聴き比べるとき、AI は [どちらが変更前で、どちらが変更後かだけを伝える](skills/daw-cover-workflow/SKILL.md#the-request-and-the-answer)（英語）。何をなぜ変えたかは、先入観を与えないように、答えを聞いたすぐ後に伝える。その後に、[原曲と違うと分かっている所を直すかを尋ねる](skills/daw-cover-workflow/SKILL.md#ask-whether-to-correct-known-differences)（英語）。

練習用の音を渡したことや比較を見送ったことだけでは、本番録音に進めない。[段階の表](skills/daw-cover-workflow/SKILL.md#stages-of-a-song) と [録音前の確認](skills/daw-cover-workflow/SKILL.md#before-recording)（英語）に沿って進める。公開してよいかは別に確認する。

## 必要な物

| 使う所 | ソフト |
|---|---|
| 曲を作る | 好きな DAW |
| スキル | Claude Code 2.1.275 以降、Codex CLI (ターミナル版。インストールとスキルの認識を 0.177.3 で確認)、または Grok (プラグインの導入とスキルの認識を 2.0.31 で確認) |
| 全部のスクリプト | Python 3 (標準の機能だけ) と [FFmpeg](https://ffmpeg.org/) |
| `check_original.py`、`rebuild_blind.py`、`check_space.py` | macOS |
| 画面の操作を AI に任せる | Claude Code、デスクトップアプリ版の Codex、または Grok で、そのセッションの画面操作の道具が使えること。使えないときは自分で操作する。[確認した範囲](skills/daw-cover-workflow/references/screen.md#codex-on-a-mac) (英語)。Grok での画面操作はまだ難しい段階にある。[Mac での Grok](skills/daw-cover-workflow/references/screen.md#grok-on-a-mac) (英語) |
| 声が何を話しているかを調べる | macOS、[whisper.cpp](https://github.com/ggml-org/whisper.cpp) の `whisper-cli` と、そのモデル |

スクリプトの試験は macOS と Linux で走らせている。Windows では試していない。`run_checks.py` は Windows では動かない。

どのソフトも、このリポジトリには入っていない。ライセンスは、それぞれ別にある。FFmpeg は、作り方によって LGPL か GPL になる。

## Claude Code にスキルを入れる

このリポジトリは、Claude Code と Codex と Grok のプラグイン (機能を足す物) の配布元 (マーケットプレイス) になっている。ターミナルで次を実行する。[自分の DAW](#自分の-daw-で使う) の Claude Code のコマンドがあれば、代わりにそちらを実行する。

```bash
claude plugin install daw-cover-workflow --marketplace semnil/daw-cover-workflow
```

Claude Code のセッションの中では、`claude plugin` の代わりに `/plugin` と打つ。入れると、どのプロジェクトでもスキルが使える。後で新しくするときは、`claude plugin marketplace update daw-cover-workflow`、`claude plugin update daw-cover-workflow@daw-cover-workflow` の順に実行し、Claude Code を起動し直す。DAW ごとのプラグインには、別に更新のコマンドが要る。

## Codex にスキルを入れる

ターミナルで次を実行する。[自分の DAW](#自分の-daw-で使う) の専用版があれば、続けてその Codex の行も実行する。

```bash
codex plugin marketplace add semnil/daw-cover-workflow
codex plugin add daw-cover-workflow@daw-cover-workflow
codex plugin list --marketplace daw-cover-workflow
```

最後のコマンドで共通版に `installed, enabled` と出ることを確かめる。曲の作業フォルダーで Codex CLI を開き、`/skills` で `daw-cover-workflow:daw-cover-workflow` を選ぶ。後で新しくするときは、`codex plugin marketplace upgrade daw-cover-workflow` を実行する。画面を操作するときは、デスクトップアプリ版の Codex でプロジェクトを開き、スキルと画面操作の道具が使えることを確認する。

## Grok にスキルを入れる

ターミナルで次を実行する。[自分の DAW](#自分の-daw-で使う) の専用版があれば、続けてその Grok の行も実行する。

```bash
grok plugin marketplace add semnil/daw-cover-workflow
grok plugin install daw-cover-workflow --trust
grok plugin list
```

最後のコマンドで共通版が出ることを確かめる。曲の作業フォルダーで Grok を開き直し、`/daw-cover-workflow` を使う。後で新しくするときは、`grok plugin marketplace update daw-cover-workflow`、`grok plugin update daw-cover-workflow` の順に実行する。Grok での画面操作はまだ難しい段階にある。[Mac での Grok](skills/daw-cover-workflow/references/screen.md#grok-on-a-mac) (英語) を見る。クリックしても操作部品が変わらないときは、画面は自分で操作する。Agents Window でこのリポジトリを取り込む操作は試していない。

文書とスクリプトは、AI が無くても使える。リポジトリを clone し、スクリプトに `--help` を付けると使い方が出る。

## 自分の DAW で使う

[`references/daw.md`](skills/daw-cover-workflow/references/daw.md)（英語）に、目的別の操作の一覧がある。自分の DAW の専用スキルがなければ、必要な操作を使う前に説明書で調べ、結果を曲の記録に残す。

専用スキルがある場合は、そこに各操作のメニューと注意点が載っている。使う AI のコマンドだけを実行する。

- **Logic Pro:** [`daws/logic-pro/`](daws/logic-pro/README.ja.md)

  Claude Code (両方が入る)

  ```bash
  claude plugin install daw-cover-workflow-for-logic-pro --marketplace semnil/daw-cover-workflow
  ```

  Codex (先に共通版を入れる)

  ```bash
  codex plugin add daw-cover-workflow-for-logic-pro@daw-cover-workflow
  ```

  Grok (先に共通版を入れる)

  ```bash
  grok plugin install daw-cover-workflow-for-logic-pro --trust
  ```

- **Studio Pro:** [`daws/studio-pro/`](daws/studio-pro/README.ja.md)

  Claude Code (両方が入る)

  ```bash
  claude plugin install daw-cover-workflow-for-studio-pro --marketplace semnil/daw-cover-workflow
  ```

  Codex (先に共通版を入れる)

  ```bash
  codex plugin add daw-cover-workflow-for-studio-pro@daw-cover-workflow
  ```

  Grok (先に共通版を入れる)

  ```bash
  grok plugin install daw-cover-workflow-for-studio-pro --trust
  ```

ほかの DAW の分も、`daws/` の下にフォルダーを作って足せる。書き方は [Skills for single DAWs](skills/daw-cover-workflow/references/daw.md#skills-for-single-daws) (英語) にある。

## 限界

- 伴奏を最後まで作って仕上げたのは、1 つの DAW だけ。録った歌は入れていない。ほかの DAW でどの手順を試したかは、その DAW のページに書いてある。それ以外は確かめていない
- 拍を使う検査は、4 分の 4 拍子でテンポが一定の曲を前提とする。同じ演奏の繰り返しが足りない所は個別に確認する。測れなかった所を合格にしない
- 判定値の大半は、ある 1 曲で聴き手が採用した音をもとに設定した。条件が近い採用済みの音と、用意できれば誤りが分かっている例で確かめる。注意を促す目安と、必ず満たす技術上の条件を分ける
- `known`（確認済みの差）は[今回の検査結果を確認](skills/daw-cover-workflow/references/export.md#write-a-check-list)（英語）し、表示された ID を使って `--accept NAME --review ID` で登録する。検査は再実行しない。以前の承認は改めて確認する
- `finish_exports.py` は内容が一致する MIDI のガイドを残し、不足分だけを補う。複数のガイドを同時に聴く練習用の音源は、`--together` で[左右の配置を指定](skills/daw-cover-workflow/references/finish.md#two-guides-at-once)（英語）した場合だけ作る
- DAW のプロジェクトの中の音符、音源、設定を、読んだり書いたりするスクリプトは無い。それらは画面で見比べる
- 曲には権利がある。カバーを公開する前に、住んでいる国で曲の権利を管理している所を調べる。原曲の録音と、そこから分けた音は、完成品に入れない

## 試験

```bash
python3 -m unittest discover -s tests
python3 -m unittest discover -s daws/logic-pro/tests
python3 -m unittest discover -s daws/studio-pro/tests
```

テストコードが検査用の音声と MIDI を生成する。既存曲の録音や DAW の付属素材は使わない。

## ライセンス

文書とスクリプトには [MIT ライセンス](LICENSE) を適用する。文書の調査と執筆には AI を使用した。出典の内容は要約し、原文の転載や翻訳はしていない。リンク先の資料に関する権利は各権利者に帰属する。

製品名に関する権利は各権利者に帰属する。このプロジェクトは、記載した製品の提供元から独立している。
