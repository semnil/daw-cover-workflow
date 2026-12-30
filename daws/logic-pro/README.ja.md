# Logic Pro のための DAW cover workflow

[English](README.md)

[DAW cover workflow](https://github.com/semnil/daw-cover-workflow/blob/main/README.ja.md) の、Logic Pro の部分。共通の側は、既にある曲のオケとガイドメロディーを、好きな DAW (音楽制作ソフト) で作り直すための物で、どの操作も、DAW に頼らない名前で呼ぶ。ここには、その操作が Logic Pro のどこにあり、何に気を付けるかを書いた。中身は 2 つ。

- **Claude Code と Codex 用のスキル。** [`skills/daw-cover-workflow-for-logic-pro/`](skills/daw-cover-workflow-for-logic-pro/SKILL.md) (英語) に、[操作](skills/daw-cover-workflow-for-logic-pro/references/operations.md)、[音源とエフェクト](skills/daw-cover-workflow-for-logic-pro/references/instruments.md)、[画面](skills/daw-cover-workflow-for-logic-pro/references/screen.md) がある。見出しは [共通の側の一覧](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md) と同じ名前、同じ順。プロジェクトのファイルを扱うスクリプトが 2 本付く。
- **名前と限界。** [`docs/ja/`](docs/ja/names-and-limits.md) は、[基礎知識](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/README.md) が DAW 全体の話として書いている機能を、Logic Pro に当てはめて説明する。[出典](docs/ja/sources.md) も付けた。

## 必要な物

| 使う所 | ソフト |
|---|---|
| 全部 | Logic Pro の入った Mac と、共通の側 |
| スキル | Claude Code 2.1.275 以降、または Codex CLI (ターミナル版。インストールとスキルの認識を 0.177.3 で確認) |
| スクリプト | Python 3 (標準の機能だけ)。`take_bounce.py` は [FFmpeg](https://ffmpeg.org/) も使う |
| 画面の操作を AI に任せる | Claude Code またはデスクトップアプリ版の Codex で画面操作の道具 (Computer Use) が使えること。使えないときは自分で操作する。[確認した範囲](skills/daw-cover-workflow-for-logic-pro/references/screen.md#codex-on-a-mac) (英語) |

どのソフトも、このフォルダーには入っていない。ライセンスは、それぞれ別にある。

## Claude Code に 2 つのスキルを入れる

ターミナルで次を実行する。共通のスキルも一緒に入る。

```bash
claude plugin install daw-cover-workflow-for-logic-pro --marketplace semnil/daw-cover-workflow
```

Claude Code のセッションの中では、`claude plugin` の代わりに `/plugin` と打つ。共通のスキルを Logic Pro で使うときに、Claude Code がこのスキルも読む。後で両方を新しくするときは、`claude plugin marketplace update daw-cover-workflow`、`claude plugin update daw-cover-workflow@daw-cover-workflow`、`claude plugin update daw-cover-workflow-for-logic-pro@daw-cover-workflow` の順に実行し、Claude Code を起動し直す。

## Codex に 2 つのスキルを入れる

ターミナルで次を実行する。Codex では、Logic Pro 版だけを入れても共通版は入らない。両方を順に入れる。

```bash
codex plugin marketplace add semnil/daw-cover-workflow
codex plugin add daw-cover-workflow@daw-cover-workflow
codex plugin add daw-cover-workflow-for-logic-pro@daw-cover-workflow
codex plugin list --marketplace daw-cover-workflow
```

最後のコマンドで両方に `installed, enabled` と出ることを確かめる。曲の作業フォルダーで Codex CLI を開き、`/skills` で `daw-cover-workflow-for-logic-pro:daw-cover-workflow-for-logic-pro` を選ぶ。最初に「画面を操作せず、共通版と Logic Pro 版の両方を読んで、それぞれの場所を教えて」と頼む。後で両方を新しくするときは、`codex plugin marketplace upgrade daw-cover-workflow` を実行する。画面を操作するときは、デスクトップアプリ版の Codex で両方のスキルと画面操作の道具が使えることを確認する。

## 限界

- 名前は、Logic Pro 13 の英語の画面の物。Apple の案内とは見比べたが、英語の画面で押すことは確かめていない。ほかの言葉や版では違う
- スクリプトは、プロジェクトのフォルダーの中の、音のファイルと、その名前が並ぶ一覧 (property list) を見る。Logic Pro を新しくすると、このフォルダーの形が変わることがある。プロジェクトの中の音符、音源、設定を、読んだり書いたりするスクリプトは無い。それらは画面で見比べる

## 試験

```bash
python3 -m unittest discover -s daws/logic-pro/tests
```

試験は、使うファイルを自分で作る。録音された曲と、Logic Pro に付いてくる素材は使わない。

## ライセンス

文書もスクリプトも [MIT](LICENSE)。文書は、AI を使って調べ、自分たちの言葉で書いた。リンク先の出典は、それぞれの持ち主の物。

Logic Pro と Mac は Apple Inc. の商標。このプロジェクトは独立した物で、Apple の許可、後援、承認を受けていない。
