# Logic Pro のための DAW cover workflow

[English](README.md)

[DAW cover workflow](https://github.com/semnil/daw-cover-workflow/blob/main/README.ja.md) の Logic Pro 版。共通版では、音楽制作ソフト (DAW) で既存曲の伴奏とガイドメロディーを作り直す手順を、製品に依存しない操作名で示す。Logic Pro 版では、各操作に対応するメニューと注意点を説明する。

- **Claude Code と Codex と Grok 用のスキル。** [`skills/daw-cover-workflow-for-logic-pro/`](skills/daw-cover-workflow-for-logic-pro/SKILL.md) (英語) に、[操作](skills/daw-cover-workflow-for-logic-pro/references/operations.md)、[音源とエフェクト](skills/daw-cover-workflow-for-logic-pro/references/instruments.md)、[画面](skills/daw-cover-workflow-for-logic-pro/references/screen.md) がある。「操作」と「音源とエフェクト」の見出しは [共通版の操作一覧](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md) と同じ名称と順序で並ぶ。「画面」では画面操作の注意点を説明する。プロジェクトのファイルを扱うスクリプトが 2 本付く。
- **名前と限界。** [`docs/ja/`](docs/ja/names-and-limits.md) は、[共通版の基礎知識](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/README.md) で取り上げた機能を、Logic Pro に当てはめて説明する。[出典](docs/ja/sources.md) も付けた。

## 必要な物

| 使う所 | ソフト |
|---|---|
| 共通の要件 | Logic Pro の入った Mac と共通プラグイン `daw-cover-workflow` |
| スキル | Claude Code 2.1.275 以降、Codex CLI (ターミナル版。インストールとスキルの認識を 0.177.3 で確認)、または Grok (プラグインの導入とスキルの認識を 2.0.31 で確認) |
| スクリプト | Python 3 (標準の機能だけ)。`take_bounce.py` は [FFmpeg](https://ffmpeg.org/) も使う |
| 画面の操作を AI に任せる | Claude Code、デスクトップアプリ版の Codex、または Grok で、そのセッションの画面操作の道具が使えること。使えないときは自分で操作する。[確認した範囲](skills/daw-cover-workflow-for-logic-pro/references/screen.md#codex-on-a-mac) (英語)。Grok での画面操作はまだ難しい段階にある。[Mac での Grok](skills/daw-cover-workflow-for-logic-pro/references/screen.md#grok-on-a-mac) (英語) |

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

## Grok に 2 つのスキルを入れる

ターミナルで次を実行する。Grok では、Logic Pro 版だけを入れても共通版は入らない。両方を順に入れる。

```bash
grok plugin marketplace add semnil/daw-cover-workflow
grok plugin install daw-cover-workflow --trust
grok plugin install daw-cover-workflow-for-logic-pro --trust
grok plugin list
```

最後のコマンドで両方のプラグインが出ることを確かめる。曲の作業フォルダーで Grok を開き直し、`/daw-cover-workflow-for-logic-pro` を使う。最初に「画面を操作せず、共通版と Logic Pro 版の両方を読んで、それぞれの場所を教えて」と頼む。後で両方を新しくするときは、`grok plugin marketplace update daw-cover-workflow`、`grok plugin update daw-cover-workflow`、`grok plugin update daw-cover-workflow-for-logic-pro` の順に実行する。Grok での画面操作はまだ難しい段階にある。[Mac での Grok](skills/daw-cover-workflow-for-logic-pro/references/screen.md#grok-on-a-mac) (英語) を見る。

## 限界

- 英語の項目名は Logic Pro 13 の英語版ガイドで確認した。英語表示の画面では、項目名も操作も未確認。言語やバージョンによって表示が異なる場合がある
- スクリプトは、プロジェクトのフォルダーの中の、音のファイルと、その名前が並ぶ一覧 (property list) を見る。Logic Pro を新しくすると、このフォルダーの形が変わることがある。プロジェクトの中の音符、音源、設定を、読んだり書いたりするスクリプトは無い。それらは画面で見比べる

## 試験

```bash
python3 -m unittest discover -s daws/logic-pro/tests
```

テストコードが検査用のファイルを生成する。既存曲の録音や Logic Pro の付属素材は使わない。

## ライセンス

文書とスクリプトには [MIT ライセンス](LICENSE) を適用する。文書の調査と執筆には AI を使用した。出典の内容は要約し、原文の転載や翻訳はしていない。リンク先の資料に関する権利は各権利者に帰属する。

Logic Pro と Mac は Apple Inc. の商標。このプロジェクトは独立しており、Apple の許可、後援、承認を受けていない。
