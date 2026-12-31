[中文](README.md) · [English](README.en.md) · **日本語**

# ローカル LLM 実測ノート

Apple M5 Max（ユニファイドメモリ 128 GB）一台でローカル LLM を動かし、測定した技術記録です。現在の構成、試したモデル、測定内容、つまずいた点をまとめ、テストや調査のたびに更新します。

最終更新：2027-01-01

## 現在の構成

| 項目 | 使用中 |
|---|---|
| メインモデル | Huihui-Qwen4-35B-A3B-abliterated、oQ6e 量子化（48.7 GB、MLX） |
| エンジン | Splash 1.9.3 + DFlash2 ドラフトモデル（EnvDraft 調整版） |
| 生成速度 | コード 325、JSON 317、数学 363、中国語の短文 129 tok/s |
| プリフィル | 約 8,930 tok/s（31K トークン入力） |
| メモリ | wired 約 34–46 GB（キャッシュで増加、上限 44 GB とシステム使用分） |
| 予備モデル | NemoChonk-Nano 95B（IQ3_S、Splash）、Muse Glimmer 1.5 30B（NVFP4、Splash） |

詳細は[現在の構成](docs/config.ja.md)を参照してください。

## ドキュメント

- [現在の構成](docs/config.ja.md)：アーキテクチャ、パラメータ、メモリの内訳
- [試したモデル](docs/models.ja.md)：一覧表と各モデルの採否
- [測定方法](docs/method.ja.md)：課題、定義、限界
- [つまずいた点](docs/lessons.ja.md)
- [調査リスト](docs/survey.ja.md)：調べたが実測していないモデル

## テストレポート

| 日付 | レポート | 結論 |
|---|---|---|
| 2027-01-01 | [MiniMax H3 の動画生成](reports/2027-01-01-minimax-h3-video.ja.md) | アダプター使用で 5 秒カットが 8–9 分。中国語ナレーションモデル二種も測定 |
| 2027-01-01 | [Pi に Oppi を入れるべきか](reports/2027-01-01-oppi-vs-pi.ja.md) | 優劣つかず、不採用 |
| 2027-01-01 | [EnvDraft と新しいドラフト三種](reports/2027-01-01-envdraft-dflash2-drafts.ja.md) | 調整済みドラフトで編集とツール呼び出しが約 9–23% 高速。本番に採用済み |
| 2026-12-29 | [Splash 1.9.3：メインモデルと NemoChonk](reports/2026-12-29-splash-193.ja.md) | NemoChonk は大幅に高速、メインモデルの速度は同じ。どちらも移行済み |
| 2026-12-29 | [Unsloth Qwen4 GGUF](reports/2026-12-29-unsloth-qwen4-gguf.ja.md) | 速度はメインと同等、一部を拒否、不採用 |
| 2026-12-28 | [Splash 1.9.2 でメインモデルを動かす](reports/2026-12-28-splash-192-qwen4.ja.md) | コードが 60% 高速、本番採用 |
| 2026-12-25 | [NemoChonk-Nano 95B IQ3_S](reports/2026-12-25-nemochonk-iq3s-strata.ja.md) | メインモデルと同時に動かせるため予備に採用 |
| 2026-12-24 | [oMLX 0.8.9 + DFlash2](reports/2026-12-24-omlx-089-dflash2.ja.md) | コード生成が 23% 高速化、現在は切り戻し用 |
| 2026-12-24 | [コンピュータ操作用の小型モデル](reports/2026-12-24-computer-use-models.ja.md) | Qwen3-VL-4B を選択 |
| 2026-12-23 | [Muse Glimmer 1.5 NVFP4](reports/2026-12-23-muse-glimmer-nvfp4.ja.md) | INT4 版より速く、予備として保持 |
| 2026-12-22 | [NemoChonk-Nano 95B oQ4e](reports/2026-12-22-nemochonk-oq4e.ja.md) | コード課題は全問正解、速度はメインの約半分 |
| 2026-12-22 | [Strata 0.2.37 で Qwen4](reports/2026-12-22-strata-0237-qwen4.ja.md) | 長文を読み違えるため不採用 |
| 2026-12-21 | [Muse Glimmer 1.5 INT4](reports/2026-12-21-muse-glimmer-int4.ja.md) | 中国語の文章が遅く、保持せず |
| 2026-12-20 | [n-gram テーブルを SSD へ](reports/2026-12-20-ple-ssd-offload.ja.md) | 約 17 GB 節約、約 12% 低速化 |
| 2026-12-20 | [音声モデルのメモリ使用量](reports/2026-12-20-speech-models-memory.ja.md) | GPU 上でメモリを使い切るモデルがある |
| 2026-12-15 | [Qwen4 35B：llama.cpp と oMLX](reports/2026-12-15-qwen4-llamacpp-vs-omlx.ja.md) | oMLX が 2.4 倍速い |
| 2026-10-16 | [Qwen3.8-Flash-Next：llama.cpp と Strata](reports/2026-10-16-qwen38-llamacpp-vs-strata.ja.md) | Strata が 1.51 倍速い |

## 読み方

- 出典のない数値はすべて本機での実測です。他者のデータには出典と機種を、推定値には「推定」と記します。
- 多くの項目は一、二回しか測っていないため、小さな差は結論になりません。
- 中国語版が正本です。英語版・日本語版と食い違う場合は中国語版を優先します。

## メンテナンス

変更は、次の両方のチェックに合格してからマージします。

```bash
PRIVACY_DENYLIST=<リポジトリ外の非公開単語リスト> python3 -I tools/privacy_check.py   # 個人情報、必須
python3 -I tools/check_i18n.py                                                         # 三言語の数値一致とリンク
```

クローン後に `git config core.hooksPath .githooks` を実行すると、プッシュ前に自動でチェックします。
