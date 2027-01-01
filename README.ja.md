# DAW cover workflow

[English](README.md)

この手順では、音楽制作ソフト (DAW) で既存曲のオケ (歌の入っていない伴奏) と、歌の練習に使うガイドメロディー (お手本の旋律) を作る。

- **Claude Code と Codex と Grok 用のスキル。** [`skills/daw-cover-workflow/`](skills/daw-cover-workflow/SKILL.md) (英語) は、音源分離から完成ファイルの受け渡しまで、AI が行う作業と利用者に確認することを示す。付属のスクリプトは手元のパソコンで音声と MIDI を調べ、音符の過不足、音の高さ、音量、左右の広がり、音の始まりと終わり、キーに合わない音を確認する。
- **基礎知識。** [`docs/ja/`](docs/ja/README.md) では、初心者向けに用語、制作の流れ、音作り、歌の録音、ミックス、聞き比べを解説する。各項目に出典を示し、資料の見解がどの程度一致するかと、何を根拠にしたかを区別している。

AI は準備と測定を補助し、画面操作の機能が使える環境では操作も代行する。音を聴いて採用を決めるのは利用者である。

## 曲ができるまで

```mermaid
flowchart TD
    subgraph first["オケを作る前"]
        direction LR
        rights["1. 権利"] --> tempo["2. テンポと<br>曲の構成"] --> guide["3. ガイド<br>メロディー"]
    end
    first --> backing["4. DAW に付属の<br>音源だけで<br>オケを作る"]
    backing --> try{{"ほかの音を<br>試すパートが<br>ある?"}}
    try -- はい --> sounds["5. そのパートを<br>ほかの音と<br>比べる"]
    try -- いいえ --> package["6. 渡す物を<br>まとめる"]
    sounds --> package
    package --> singer["7. 歌い手と<br>条件、キーを<br>決める"]
    singer --> settled
    subgraph settled["それぞれ、要るときだけ行う"]
        direction LR
        change["キーを<br>変える"] --> waiting["5. 待たせた<br>パートを<br>比べる"] --> again["渡し直す"]
    end
    settled --> later
    subgraph later["このスキルでは、まだ試していない"]
        direction LR
        record["8. 歌を録り、<br>雑音と音程を<br>直す"] --> mix["9. ミックスと<br>マスタリング"] --> publish["10. 公開"]
    end
    classDef optional stroke-dasharray: 5 5
    class sounds,change,waiting,again optional
```

点線の枠は、要るときだけ行う。キーを変えるのは、歌い手に別のキーが要るときだけ。渡し直すのは、渡した物の音が変わり、利用者が渡し直すと決めたときだけ。ほかの音を試すかは、段階 4 の終わりに利用者が決める。直したいパートが残っているか、持っている音源があるか、キーが決まっているかで変わる。段階 7 でキーが決まるまで待たせ、そのキーで比べることもできる。番号は[スキルの表](skills/daw-cover-workflow/SKILL.md#stages-of-a-song) (英語) と同じで、それぞれの段階の終わりの条件と、前に戻る条件もそこにある。

## 必要な物

| 使う所 | ソフト |
|---|---|
| 曲を作る | 好きな DAW |
| スキル | Claude Code 2.1.275 以降、Codex CLI (ターミナル版。インストールとスキルの認識を 0.177.3 で確認)、または Grok (プラグインの導入とスキルの認識を 2.0.31 で確認) |
| 全部のスクリプト | Python 3 (標準の機能だけ) と [FFmpeg](https://ffmpeg.org/) |
| `check_original.py`、`rebuild_blind.py`、`check_space.py` | macOS |
| 画面の操作を AI に任せる | Claude Code、デスクトップアプリ版の Codex、または Grok で、そのセッションの画面操作の道具が使えること。使えないときは自分で操作する。[確認した範囲](skills/daw-cover-workflow/references/screen.md#codex-on-a-mac) (英語)。Grok での画面操作はまだ難しい段階にある。[Mac での Grok](skills/daw-cover-workflow/references/screen.md#grok-on-a-mac) (英語) |
| 声が何を話しているかを調べる | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) の `whisper-cli` と、そのモデル |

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

スキルは、DAW に求める操作 (1 本のトラックを音にする、など) の名前だけを書き、どのメニューにあるかは書かない。その一覧が [`references/daw.md`](skills/daw-cover-workflow/references/daw.md) にある。初めの曲の前に、自分の DAW の説明書で 1 つずつ探し、その名前をプロジェクトのメモに書く。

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

- 1 曲を最後まで作ったのは、1 つの DAW だけ。ほかの DAW でどの手順を試したかは、その DAW のページに書いてある。それ以外は確かめていない
- 手順は、4 分の 4 拍子で、テンポが変わらない曲に向けて書いてある。どのスクリプトがこれに頼るかは、スキルに書いてある
- スクリプトの判定基準の大半は、ある 1 曲で聴き手が採用した音をもとに設定した。音で確かめずに決めた値は、各スクリプトの説明に示した。別の曲では、まず耳で確認して採用したパートにスクリプトを実行し、合格と判定されるかを確かめる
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
