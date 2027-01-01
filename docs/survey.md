**中文** · [English](survey.en.md) · [日本語](survey.ja.md) · [首页](../README.md)

# 调研清单

看过但**没有在本机实测**的模型和引擎。数字来自发布方或社区，不是本机数据；标「估算」的是按带宽和已有实测推算的。

## 值得一试

| 日期 | 模型 | 外部数据 | 判断 |
|---|---|---|---|
| 2027-01-01 | Agnes-3.1-Flash | 42B-A4.4B（48 层 Qwen4 同架构）加 20B PLE、视觉和 MTP；自报 DeepSWE 1.1 73.45（Qwen4-35B 61.8）、Terminal-Bench 4.1 27.87（21.7）、HLE-Diamond 23.80（11.1）；无 M5 Max 实测，去审查 oQ4e（39.4 GB）在 M3 Max 关 MTP 为 57.3–70.3 tok/s，oQ6e 55.3 GB | 代码与推理跑分明显高于主模型，但暂无 Splash 和 DFlash2 支持；按激活参数与本机 oMLX+MTP 实测估算，M5 Max 约 100–125 tok/s（oQ6e）或 130–160（oQ4e），速度弱于现用主模型，值得先用 oMLX 试测 |
| 2026-12-30 | FlashCUA-Qwen3.5-4B MLX 4 位 | 3.2 GB；M5 Max 自报每步约 320 ms，按钮定位 24/24，桌面操作 21/24（微调前 9/24），网页实测 5/7 | 电脑操控专用小模型，看截图直接输出点击；动作格式是自有的，需要适配 |
| 2026-12-30 | NemoChonk-Nano 95B Unbound GSQ-RCO | IQ3_XXS 37.0 GB、IQ3_S 40.0 GB；自报 XSTest 拒答 2/50；IQ3_XXS 在 Splash 1.9.3 上 M4 Max 92、M3 Max 85 tok/s（约 12K 输入） | 备用模型的去审查替代，引擎不用换；没有 M5 Max 数据 |
| 2026-12-28 | Agent-Venus-35BA3B MLX 6 位 | 48.7 GB；自报 OSWorld-Verified 83.1，原版 Qwen4-35B 61.2 | 适合电脑操控和代理任务，非去审查；没有测速，估算与主模型同速 |
| 2026-12-26 | Swift-Qwen4-35B-A3B | 自报思考 token 少 21–54%；去审查 oQ6e 版 48.7 GB，M3 Max 84.9–93.3 tok/s | 能直接替换主模型权重；讨论区指出跑分优势主要来自给原版设了 token 上限 |

## 再等等

| 日期 | 模型 | 外部数据 | 判断 |
|---|---|---|---|
| 2027-01-01 | LLaDA3.0-Live MLX 8 位 | 12.0 GB（Thinker 9.1 加 Talker 2.9 GB），全双工中英文语音对话与语音合成 | 需要独立运行库 llada3-live-mlx，非文本主模型，有语音需求时再看 |
| 2026-12-31 | oMLX 0.8.10.dev2 | M5 Max，Qwen4-35B oQ4e：4K 上下文生成 168 → 186 tok/s，1M 上下文 85 → 111，1M 预填充 3,238 → 3,987（发布说明） | 开发版，等正式版 |
| 2026-12-31 | LLaDA3.0-Air-Preview | 124B-A5.5B，支持看图，自带块扩散草稿；自报 Terminal-Bench 2.1 73.03 | 只有原权重和 SGLang 支持，等量化和 Mac 引擎 |
| 2026-12-30 | MiniCPM-o 5.5 | 35B-A3B，能同时看、听、说并调用工具；Q4_K_M 21.2 GB，Q8_0 36.9 GB | 2026-12-28 发布，要用专门的 llama.cpp-omni，没有 Mac 测速 |
| 2026-12-27 | Tess-4.5-Qwen4-35B-A3B | 编程代理微调；自报 BenchLocal 128/150，原版 123，token 少 30%；M4 Max 代码 110 tok/s | 非去审查，还没有 MLX 6 位版本 |
| 2026-12-24 | NemoChonk-Nano 95B Uncensored oQ4e Vision | 58.5 GB；M5 Ultra 131–154 tok/s | 备用模型的去审查加看图版本，没有 M5 Max 数据 |
| 2026-12-20 | Nemotron-Labs-Cascade-3-30B-A3B | M5 Max：oQ6e 128、oQ4e 140、4bit 184 tok/s；大小 16.6–24.4 GB | 省内存的备选，速度不超过主模型，无视觉 |

## 放不下或太慢

| 日期 | 模型 | 外部数据 | 判断 |
|---|---|---|---|
| 2027-01-01 | Agnes-3.1-Pro | 147B-A8.3B 加 51B PLE，原权重 396 GB；社区 oQ4e 纯文字 185 GB（M5 Ultra 256 GB 实测约 37 tok/s） | 超出内存，且非开源许可 |
| 2026-12-30 | Hy4.1-flash GSQ-RCO | Strata 0.2.45 起支持，M5 Max 128 GB：IQ2_XXS（44.4 GB）8K 上下文预填充 1,367、生成 73.2 tok/s，采样 98.9；Q3_K_S（68.7 GB）1,251 / 62.2；另需 Engram 126.7 GB 放 SSD | 比之前的版本快很多，但仍明显慢于主模型；自报 DeepSWE 64.6，Terminal-Bench 2.1 76.4，代码能力没有明显优势 |
| 2026-12-27 | Agent-Venus-125BA6B | 自报 20 项能力测试中 17 项第一；oQ4e 109.8 GB，M5 Ultra 201–215 tok/s | 要停主模型，没有 M5 Max 数据 |
| 2026-12-26 | Hy4.1-flash 220B | Strata 0.2.43，M5 Max：IQ2_CH 平均 40.4 tok/s，预填充约 340；下载 126–135 GB | 要停主模型，速度也慢 |
| 2026-12-23 | DeepSeek-V4.1-Flash-1214 GSQ-RCO | 公开的最小档 IQ1_S 为 103.84 GB，另需 Engram 110.6 GB 放 SSD；未公开的 1.25 bpw 档在 M5 Max 上 29–32 tok/s | 要停主模型，下载约 223 GB |
| 2026-12-20 | INTELLECT-4 284B | MXFP8 296 GB | 超出内存 |

## 不换

| 日期 | 模型 | 外部数据 | 判断 |
|---|---|---|---|
| 2027-01-01 | Uraion-2.0-35B | Qwen4-35B 英文编程微调，仅 GGUF（Q4_K_M 33.5 GB）；自报 500 题综合 85.2% 对原版 80.8%，思考少 39.5% | 仅英文、非去审查、无 MLX 和 Mac 测速；自报 SWE 胜出多因原版触发 4K 上限 |
| 2026-12-31 | Qwen4-35B-A3B Uncensored Lockstep MLX 8 位 | 61.7 GB；M5 Max 用 oMLX 自报代码 175.4、聊天 145 tok/s；思考 token 少约 35% | 比现用版本大 13 GB，自报速度也更低 |
| 2026-12-30 | Strata 0.2.45 + NemoChonk-Nano 95B | M5 Max：IQ2_S 8K 预填充 1,829、生成 136 tok/s（发布说明）；新增 Mac 看图 | 本机用 Splash 1.9.3 跑更大的 IQ3_S，代码 163–166 tok/s、预填充 5,132，不必换回 |
| 2026-12-30 | Unsloth Dynamic v3.5 Qwen4-35B-A3B UD-Q4_K_XL | 36.6 GB；自报思考少 10–20%；M5 Max 64 GB 用 Splash 1.9.3 代码 387 tok/s，32K 预填充 9,526 | 比主模型略快，但精度较低，也不是去审查版；6 位的 UD-Q6_K_XL 没有更新 |
| 2026-12-28 | HKV（HorizonKV）0.5.4 | 把长上下文缓存放 SSD。作者的 M5 Max 数据：Qwen4-35B 4bit 在 64K 预填充 880.9 tok/s，原版 2,254.9；1M 上下文省约 25 GB | 只接 mlx-lm，Qwen4 只支持单请求，不能接现用引擎；128K 以内估算最多省约 3.2 GB |
| 2026-12-26 | Qwen4-35B-A3B abliterated GSQ-RCO IQ3_XXS | 29.2 GB；M4 Pro 代码 226 tok/s | 需要运行作者自编译的引擎，精度也低于现用版本 |
| 2026-12-25 | Loyal-Puli-30B | 三值化 Muse，6.9 GB；M5 Max 45 tok/s，带草稿 66 | 代码和指令遵循掉分多 |
| 2026-12-24 | Qwen4-35B-A3B OptiQ-4bit | 33.4 GB；HumanEval 93.9 | 没有 M5 Max 测速，精度低于现用版本 |
| 2026-12-22 | Qwen4-35B-A3B Uncensored HauhauCS | Q6_K_P 54.6 GB，MLX oQ6e 71.8 GB；自报拒答 0/465 | 估算与现用主模型同速或更慢 |
| 2026-12-21 | Muse-Glimmer-1.5-30B Uncensored | 讨论区多人反馈仍会拒答 | 不推荐 |
| 2026-12-19 | Huihui-Qwen4-35B-A3B ZhStyle | Q4_K_M 39 GB；估算 llama.cpp 70–80 tok/s | 中文风格修正版，当时只有 GGUF |
