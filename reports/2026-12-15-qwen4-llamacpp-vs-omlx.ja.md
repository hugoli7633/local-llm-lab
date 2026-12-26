[中文](2026-12-15-qwen4-llamacpp-vs-omlx.md) · [English](2026-12-15-qwen4-llamacpp-vs-omlx.en.md) · **日本語** · [ホーム](../README.ja.md)

# Qwen4 35B-A3B：llama.cpp と oMLX

測定日：2026-12-15

## 結論

同じモデルで oMLX は平均 147.3 tok/s、llama.cpp は 61.9 tok/s と 2.4 倍の差があり、oMLX に切り替えました。wired メモリは約 10 GB 増えます。

## 条件

- モデル：Huihui-Qwen4-35B-A3B-abliterated。llama.cpp は Q8_K_XL（2026-12-13 測定）、oMLX 0.8.5 は oQ6e で MTP オン
- 初期スクリプト、各 1 回

## 結果

| 指標 | llama.cpp + Q8_K_XL | oMLX + oQ6e + MTP |
|---|---|---|
| 平均 tok/s | 61.9 | 147.3 |
| 短い質問 tok/s | 61.8 / 69.9 | 130.3 / 141.4 |
| コード tok/s | 67.6 / 44.7 | 161.8 / 202.4 |
| 長文 tok/s | 58.6 / 68.9 | 125.2 / 122.8 |
| プリフィル 5.3K tok/s | 2,034 | 1,862 |
| プリフィル 23.6K tok/s | 1,984 | 4,720 |
| 長文検索（23.6K） | 正解 | 正解 |
| wired ピーク | 44.0 GB | 53.9 GB |
| システム空きメモリ | 63% | 59% |

## 限界

量子化精度が異なり（8 bit と 6 bit）、品質の比較はしていません。

## その後

llama.cpp 用の重みは削除しました。メモリの問題は[次のレポート](2026-12-20-ple-ssd-offload.ja.md)で解決しています。
