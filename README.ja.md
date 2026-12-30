# DAW cover workflow

[English](README.md)

今ある曲のオケ (歌の入っていない伴奏) とガイドメロディー (歌う人のお手本の旋律) を、DAW (音楽制作ソフト) で作り直し、その上で歌えるようにする進め方。中身は 2 つ。

- **Claude Code と Codex 用のスキル。** [`skills/daw-cover-workflow/`](skills/daw-cover-workflow/SKILL.md) (英語) は、最初に音を分ける所から、完成したファイルを渡す所まで、AI が何をして、何を測り、何を人に聞くかを書いた手順。付いているスクリプトは、自分のパソコンの中で音と MIDI のファイルを測る。音符の抜けと余り、高さの間違い、大きさ、左右の広がり、音の始まりと終わり、キーとのぶつかりが分かる
- **基礎知識。** [`docs/ja/`](docs/ja/README.md) は、言葉の意味、作業の順番、音作り、歌、ミックス、聞き比べを、ゼロから始める人に向けて説明する。どの項目にも、出典と、裏付けの強さが付いている

聞いて決めるのは人。用意、測定、操作をするのが AI。

## 必要な物

| 使う所 | ソフト |
|---|---|
| 曲を作る | 好きな DAW |
| スキル | Claude Code 2.1.275 以降、または Codex CLI (ターミナル版。インストールとスキルの認識を 0.177.3 で確認) |
| 全部のスクリプト | Python 3 (標準の機能だけ) と [FFmpeg](https://ffmpeg.org/) |
| `check_original.py`、`rebuild_blind.py`、`check_space.py` | macOS |
| 画面の操作を AI に任せる | Claude Code またはデスクトップアプリ版の Codex で画面操作の道具 (Computer Use) が使えること。使えないときは自分で操作する。[確認した範囲](skills/daw-cover-workflow/references/screen.md#codex-on-a-mac) (英語) |
| 声が何を話しているかを調べる | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) の `whisper-cli` と、そのモデル |

スクリプトを動かして確かめたのは macOS だけ。`run_checks.py` は Windows では動かない。

どのソフトも、このリポジトリには入っていない。ライセンスは、それぞれ別にある。FFmpeg は、作り方によって LGPL か GPL になる。

## Claude Code にスキルを入れる

このリポジトリは、Claude Code と Codex のプラグイン (機能を足す物) の配布元 (マーケットプレイス) になっている。ターミナルで次を実行する。[自分の DAW](#自分の-daw-で使う) の Claude Code のコマンドがあれば、代わりにそちらを実行する。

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

文書とスクリプトは、AI が無くても使える。リポジトリを clone し、スクリプトに `--help` を付けると使い方が出る。

## 自分の DAW で使う

スキルは、DAW に求める操作 (1 本のトラックを音にする、など) の名前だけを書き、どのメニューにあるかは書かない。その一覧が [`references/daw.md`](skills/daw-cover-workflow/references/daw.md) にある。初めの曲の前に、自分の DAW の説明書で 1 つずつ探し、その名前をプロジェクトのメモに書く。

この部分は、1 つの DAW 専用のスキルに任せられる。同じ操作の一覧に、その DAW のメニューと癖が書いてある。使う AI のコマンドだけを実行する。

- **Logic Pro:** [`daws/logic-pro/`](daws/logic-pro/README.ja.md)

  Claude Code (両方が入る)

  ```bash
  claude plugin install daw-cover-workflow-for-logic-pro --marketplace semnil/daw-cover-workflow
  ```

  Codex (先に共通版を入れる)

  ```bash
  codex plugin add daw-cover-workflow-for-logic-pro@daw-cover-workflow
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

ほかの DAW の分も、`daws/` の下にフォルダーを作って足せる。書き方は [Skills for single DAWs](skills/daw-cover-workflow/references/daw.md#skills-for-single-daws) (英語) にある。

## 限界

- 1 曲を最後まで作ったのは、1 つの DAW だけ。ほかの DAW でどの手順を試したかは、その DAW のページに書いてある。それ以外は確かめていない
- 手順は、4 分の 4 拍子で、テンポが変わらない曲に向けて書いてある。どのスクリプトがこれに頼るかは、スキルに書いてある
- スクリプトの中の線の値は、ほとんどを、1 つの曲の合格した音から決めた。音で確かめずに決めた物も少しあり、そのスクリプトの説明に書いてある。新しい曲では、耳で合格にしたパートに先に掛け、合格が出ることを確かめてから使う
- DAW のプロジェクトの中の音符、音源、設定を、読んだり書いたりするスクリプトは無い。それらは画面で見比べる
- 曲には権利がある。カバーを公開する前に、住んでいる国で曲の権利を管理している所を調べる。原曲の録音と、そこから分けた音は、完成品に入れない

## 試験

```bash
python3 -m unittest discover -s tests
python3 -m unittest discover -s daws/logic-pro/tests
python3 -m unittest discover -s daws/studio-pro/tests
```

試験は、使う音と MIDI を自分で作る。録音された曲と、DAW に付いてくる素材は使わない。

## ライセンス

文書もスクリプトも [MIT](LICENSE)。文書は、AI を使って調べ、自分たちの言葉で書いた。リンク先の出典は、それぞれの持ち主の物。

製品名は、それぞれの持ち主の物。このプロジェクトは、どの会社とも関係が無い。
