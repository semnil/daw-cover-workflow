# Studio Pro のための DAW cover workflow

[English](README.md)

[DAW cover workflow](https://github.com/semnil/daw-cover-workflow/blob/main/README.ja.md) の Studio Pro 版。共通版では、音楽制作ソフト (DAW) で既存曲の伴奏とガイドメロディーを作り直す手順を、製品に依存しない操作名で示す。Studio Pro 版では、各操作に対応するメニューと注意点を説明する。

- **Claude Code と Codex と Grok 用のスキル。** [`skills/daw-cover-workflow-for-studio-pro/`](skills/daw-cover-workflow-for-studio-pro/SKILL.md) (英語) に、[操作](skills/daw-cover-workflow-for-studio-pro/references/operations.md)、[音源とエフェクト](skills/daw-cover-workflow-for-studio-pro/references/instruments.md)、[画面](skills/daw-cover-workflow-for-studio-pro/references/screen.md) がある。「操作」と「音源とエフェクト」の見出しは [共通版の操作一覧](https://github.com/semnil/daw-cover-workflow/blob/main/skills/daw-cover-workflow/references/daw.md) と同じ名称と順序で並ぶ。「画面」では画面操作の注意点を説明する。スクリプトは付かない。
- **名前と限界。** [`docs/ja/`](docs/ja/names-and-limits.md) には、日本語の画面での名前がある。[共通版の基礎知識](https://github.com/semnil/daw-cover-workflow/blob/main/docs/ja/README.md) で取り上げた機能も、Studio Pro に当てはめて説明する。[出典](docs/ja/sources.md) も付けた。

## 必要な物

| 使う所 | ソフト |
|---|---|
| 共通の要件 | Studio Pro 8 と共通プラグイン `daw-cover-workflow`。手順は Mac で確認した |
| スキル | Claude Code 2.1.275 以降、Codex CLI (ターミナル版。インストールとスキルの認識を 0.177.3 で確認)、または Grok (プラグインの導入とスキルの認識を 2.0.31 で確認) |
| 共通版のスクリプト | Python 3 (標準の機能だけ) と [FFmpeg](https://ffmpeg.org/) |
| 画面の操作を AI に任せる | Claude Code またはデスクトップアプリ版の Codex で画面操作の道具 (Computer Use) が使えること。使えないときは自分で操作する。[試した範囲](skills/daw-cover-workflow-for-studio-pro/SKILL.md#what-was-tried) (英語)。Grok での画面操作は確かめていない |

どのソフトも、このフォルダーには入っていない。ライセンスは、それぞれ別にある。

## Claude Code に 2 つのスキルを入れる

ターミナルで次を実行する。共通のスキルも一緒に入る。

```bash
claude plugin install daw-cover-workflow-for-studio-pro --marketplace semnil/daw-cover-workflow
```

Claude Code のセッションの中では、`claude plugin` の代わりに `/plugin` と打つ。共通のスキルを Studio Pro で使うときに、Claude Code がこのスキルも読む。後で両方を新しくするときは、`claude plugin marketplace update daw-cover-workflow`、`claude plugin update daw-cover-workflow@daw-cover-workflow`、`claude plugin update daw-cover-workflow-for-studio-pro@daw-cover-workflow` の順に実行し、Claude Code を起動し直す。

## Codex に 2 つのスキルを入れる

ターミナルで次を実行する。Codex では、Studio Pro 版だけを入れても共通版は入らない。両方を順に入れる。

```bash
codex plugin marketplace add semnil/daw-cover-workflow
codex plugin add daw-cover-workflow@daw-cover-workflow
codex plugin add daw-cover-workflow-for-studio-pro@daw-cover-workflow
codex plugin list --marketplace daw-cover-workflow
```

最後のコマンドで両方に `installed, enabled` と出ることを確かめる。曲の作業フォルダーで Codex CLI を開き、`/skills` で `daw-cover-workflow-for-studio-pro:daw-cover-workflow-for-studio-pro` を選ぶ。最初に「画面を操作せず、共通版と Studio Pro 版の両方を読んで、それぞれの場所を教えて」と頼む。後で両方を新しくするときは、`codex plugin marketplace upgrade daw-cover-workflow` を実行する。

ここで確かめられるのは、インストールとスキルの認識まで。Codex に Studio Pro の画面を操作させるときは、デスクトップアプリ版を使い、Computer Use が使えるかを確かめる。気を付けることは [Mac での Codex](docs/ja/names-and-limits.md#mac-での-codex) にある。

## Grok に 2 つのスキルを入れる

ターミナルで次を実行する。Grok では、Studio Pro 版だけを入れても共通版は入らない。両方を順に入れる。

```bash
grok plugin marketplace add semnil/daw-cover-workflow
grok plugin install daw-cover-workflow --trust
grok plugin install daw-cover-workflow-for-studio-pro --trust
grok plugin list
```

最後のコマンドで両方のプラグインが出ることを確かめる。曲の作業フォルダーで Grok を開き直し、`/daw-cover-workflow-for-studio-pro` を使う。最初に「画面を操作せず、共通版と Studio Pro 版の両方を読んで、それぞれの場所を教えて」と頼む。後で両方を新しくするときは、`grok plugin marketplace update daw-cover-workflow`、`grok plugin update daw-cover-workflow`、`grok plugin update daw-cover-workflow-for-studio-pro` の順に実行する。

ここで確かめられるのは、インストールとスキルの認識まで。Grok での画面操作は確かめていない。

## 限界

- Mac の Studio Pro 8.2.2 で小規模なセッションを使い、個々の操作を試した。大半の操作は 1 回だけ確認した。このスキルで 1 曲を通して制作した実績はない。このプロジェクトで画面上の操作を確認していない手順には「not verified」と記した
- 英語の項目名は英語版の説明書で確認した。操作を試したのは日本語表示の画面で、英語表示での項目名と操作は未確認。言語やバージョンによって表示が異なる場合がある
- セッションの中の音符、音源、設定は、画面で見比べる。それらを読んだり書いたりするスクリプトは無い

## 試験

```bash
python3 -m unittest discover -s daws/studio-pro/tests
```

自動テストではスキルの記述を検査する。既存曲の録音や Studio Pro の付属素材は使わない。

## ライセンス

文書とテストコードには [MIT ライセンス](LICENSE) を適用する。文書の調査と執筆には AI を使用した。出典の内容は要約し、原文の転載や翻訳はしていない。リンク先の資料に関する権利は各権利者に帰属する。

Studio Pro と Fender は Fender Musical Instruments Corporation の商標。このプロジェクトは独立しており、Fender の許可、後援、承認を受けていない。
