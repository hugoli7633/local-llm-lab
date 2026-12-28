[中文](config.md) · [English](config.en.md) · **日本語** · [ホーム](../README.ja.md)

# 現在の構成

2026-12-28 時点。

## ハードウェア

Mac Studio、Apple M5 Max（18 コア CPU、40 コア GPU）、ユニファイドメモリ 128 GB、macOS 27。モデルは外付け SSD に置いています。

## アーキテクチャ

```
クライアント ──► 認証プロキシ ──► 推論エンジン（ローカルのみ）
                 ユーザーキーを検証    Splash 1.9.2
                 内部キーに差し替え    メインモデル + DFlash2 ドラフト
```

- API は OpenAI 互換です。ユーザーキーはエンジンを再起動せずにいつでも追加・削除できます。
- プロキシにはパスの許可リストがあり、エンジンの管理 API は外部に公開しません。
- プロキシとメインモデルは launchd が監視し、終了すれば自動で再起動します。プロキシはキーファイルを読めないと検知した場合も自ら終了し、再起動されます。

## メインモデル

| パラメータ | 値 |
|---|---|
| 重み | [mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp](https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp) |
| サイズ | 48.7 GB（n-gram テーブル 17.9、言語モデル 29.2、視覚 0.9、MTP 0.7） |
| ドラフトモデル | [incoai/Qwen4-35B-A3B-DFlash2](https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2)、oMLX のときと同じ |
| コンテキスト | 131,072 トークン |
| 同時処理 | 最大 4 リクエスト |
| メモリ上限 | 44 GB（`--max-memory`）。読み込み後の wired の増加は約 32 GB で、重みのサイズより小さい |
| SSD プロンプトキャッシュ | オン、外付け SSD、最大 32 GB、書き込みは毎日 100 GB まで、再起動後も保持 |
| 常駐 | あり、既定モデル |

安全性アラインメントを除去した版（abliterated）です。元のモデルが拒否する要求にも答えるため、信頼できない利用者に直接公開するのには向きません。

ツール呼び出しでは思考をオンにします。オフだとツールを呼ばずに結果を捏造することが多いためです（[レポート](../reports/2026-12-24-omlx-089-dflash2.ja.md)）。

### Splash 移行後の API の違い

- `n>1`、`logprobs`、`top_p=0` は拒否されます。
- Splash はローカルの Host ヘッダーしか受け付けず、LAN からは 403 になるため、プロキシが Host をローカルアドレスに書き換えます。
- oMLX 0.8.9 は停止していますが、切り戻し用に残しています。

## 予備モデル

普段は停止しています。起動前に空きメモリを確認します。

| モデル | エンジン | 追加メモリ | 用途 |
|---|---|---|---|
| NemoChonk-Nano 95B GSQ-RCO IQ3_S | Strata 0.2.42 | 約 50 GB | コードの正確さを優先するとき |
| Muse Glimmer 1.5 30B NVFP4 | Splash 1.9.1 | 約 21 GB | メモリに余裕がないときのコード作業 |
| Qwen3.8-Flash-Next UD-Q4_K_XL | Strata（旧版） | wired 約 86 GB | メインと同時起動は不可、保管のみ |

## メモリの内訳

| 状態 | wired | システム空きメモリ |
|---|---|---|
| メインモデルのみ（Splash、起動直後からキャッシュ満杯まで） | 約 34–46 GB | 起動直後で約 70% |
| メイン（oMLX 時）+ Muse Glimmer NVFP4 | 約 57 GB | 58–59% |
| メイン（oMLX 時）+ NemoChonk IQ3_S | 約 85 GB | 34% |

## 変更履歴

| 日付 | 変更 |
|---|---|
| 2026-10-11 | llama.cpp + Qwen3.8-Flash-Next IQ4_XS |
| 2026-10-16 | Strata + UD-Q4_K_XL に変更 |
| 2026-12-11 | llama.cpp + Qwen4 35B Q8_K_XL に変更 |
| 2026-12-15 | oMLX 0.8.5 + Qwen4 35B oQ6e（MTP オン）に変更 |
| 2026-12-20 | n-gram テーブルを SSD に移動 |
| 2026-12-24 | oMLX 0.8.9 に更新、MTP を DFlash2 に置き換え |
| 2026-12-26 | 認証プロキシとメインモデルを launchd の管理下に移行 |
| 2026-12-28 | エンジンを Splash 1.9.2 に変更、重みとドラフトは同じ。SSD プロンプトキャッシュを有効化 |
