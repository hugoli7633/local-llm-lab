**中文** · [English](2026-12-15-qwen4-llamacpp-vs-omlx.en.md) · [日本語](2026-12-15-qwen4-llamacpp-vs-omlx.ja.md) · [首页](../README.md)

# Qwen4 35B-A3B：llama.cpp 与 oMLX

测试日期：2026-12-15

## 结论

同一个模型，oMLX 平均 147.3 tok/s，llama.cpp 61.9 tok/s，快 2.4 倍，于是改用 oMLX。wired 内存多约 10 GB。

## 测试条件

- 模型：Huihui-Qwen4-35B-A3B-abliterated；llama.cpp 用 Q8_K_XL（2026-12-13 测），oMLX 0.8.5 用 oQ6e，开 MTP
- 早期脚本，各 1 轮

## 结果

| 指标 | llama.cpp + Q8_K_XL | oMLX + oQ6e + MTP |
|---|---|---|
| 平均 tok/s | 61.9 | 147.3 |
| 短问答 tok/s | 61.8 / 69.9 | 130.3 / 141.4 |
| 代码 tok/s | 67.6 / 44.7 | 161.8 / 202.4 |
| 长文 tok/s | 58.6 / 68.9 | 125.2 / 122.8 |
| 预填充 5.3K tok/s | 2,034 | 1,862 |
| 预填充 23.6K tok/s | 1,984 | 4,720 |
| 长文找暗号（23.6K） | 正确 | 正确 |
| wired 峰值 | 44.0 GB | 53.9 GB |
| 系统空闲内存 | 63% | 59% |

## 局限

量化精度不同（8 bit 对 6 bit），没有做质量对比。

## 后续

llama.cpp 的权重已删除。内存问题在 [下一篇](2026-12-20-ple-ssd-offload.md) 解决。
