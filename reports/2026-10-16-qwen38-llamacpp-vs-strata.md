**中文** · [English](2026-10-16-qwen38-llamacpp-vs-strata.en.md) · [日本語](2026-10-16-qwen38-llamacpp-vs-strata.ja.md) · [首页](../README.md)

# Qwen3.8-Flash-Next：llama.cpp 与 Strata

测试日期：2026-10-16

## 结论

Strata 的生成速度是 llama.cpp 的 1.51 倍，预填充 1.75 倍，wired 内存少约 11 GB，因此改用 Strata。代价是磁盘占用翻倍，而且一次只能处理一个请求。

## 测试条件

- llama.cpp b11541 + bartowski IQ4_XS；Strata v0.1.44.1 + Unsloth UD-Q4_K_XL，开 MTP
- 早期脚本：非流式、温度 0、关思考；取预热后的第 2 轮
- 两边的量化文件不同，比的是「引擎 + 推荐量化」的组合

## 结果

| 指标 | llama.cpp + IQ4_XS | Strata + UD-Q4_K_XL |
|---|---|---|
| 平均 tok/s | 52.8 | 79.6 |
| 短问答 tok/s | 48.3 / 53.9 | 67.6 / 81.6 |
| 代码 tok/s | 52.9 / 53.6 | 91.4 / 94.2 |
| 长文 tok/s | 53.5 / 54.5 | 68.3 / 74.8 |
| 预填充 tok/s | 930–962 | 1,646–1,664 |
| 长文找暗号（23.6K） | 正确、25.5 s | 正确、14.3 s |
| wired 峰值 | 97.2 GB | 85.8–86.7 GB |
| 系统空闲内存 | 20% | 28–31% |
| 启动到就绪 | 6–34 s | 8–28 s |
| 磁盘占用 | 98 GB | 195 GB |

Strata 稳定性：6 轮 23.6K token 长上下文加 6 篇长文，连续 139 秒，12/12 成功，没有因内存不足被结束的进程。

## 后续

2026-12-11 起主力换成 Qwen4 35B。IQ4_XS 权重已删除，Strata 版本保留。
