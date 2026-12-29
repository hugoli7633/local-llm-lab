**中文** · [English](survey.en.md) · [日本語](survey.ja.md) · [首页](../README.md)

# 调研清单

看过但**没有在本机实测**的模型和引擎。数字来自发布方或社区，不是本机数据；标「估算」的是按带宽和已有实测推算的。

## 值得一试

| 日期 | 模型 | 外部数据 | 判断 |
|---|---|---|---|
| 2026-12-29 | Splash 1.9.3 + NemoChonk-Nano 95B GSQ-RCO | 社区 M5 Max 64 GB 实测 IQ3_XXS：代码 269 tok/s，32K 预填充 5,055；SSD 缓存改为加密（发布说明） | 主模型和备用模型都能受益，适合并行安装后测试；本机的 IQ3_S 能否加载还没验证 |
| 2026-12-28 | Agent-Venus-35BA3B MLX 6 位 | 48.7 GB；自报 OSWorld-Verified 83.1，原版 Qwen4-35B 61.2 | 适合电脑操控和代理任务，非去审查；没有测速，估算与主模型同速 |
| 2026-12-26 | Strata 0.2.44 + NemoChonk-Nano 95B IQ3_S | M5 Max 采样 91–115.9 tok/s，60K 上下文 110.3；预填充约 1,615（发布说明） | 备用模型的引擎升级，适合并行安装后复测 |
| 2026-12-26 | Swift-Qwen4-35B-A3B | 自报思考 token 少 21–54%；去审查 oQ6e 版 48.7 GB，M3 Max 84.9–93.3 tok/s | 能直接替换主模型权重；讨论区指出跑分优势主要来自给原版设了 token 上限 |

## 再等等

| 日期 | 模型 | 外部数据 | 判断 |
|---|---|---|---|
| 2026-12-28 | Hy4.1-flash GSQ-RCO | IQ2_S 54.1 GB，另需 Engram 126.7 GB 放 SSD；自报五项测试与原版接近 | Strata 0.2.44 还不支持这些文件，没有 Mac 测速 |
| 2026-12-28 | oMLX 0.8.10.dev1 | M5 Max：Qwen4-35B 4 并发 226 → 279 tok/s，32K 预填充 5,297 → 5,519（发布说明） | 开发版，等正式版 |
| 2026-12-27 | Tess-4.5-Qwen4-35B-A3B | 编程代理微调；自报 BenchLocal 128/150，原版 123，token 少 30%；M4 Max 代码 110 tok/s | 非去审查，还没有 MLX 6 位版本 |
| 2026-12-24 | NemoChonk-Nano 95B Uncensored oQ4e Vision | 58.5 GB；M5 Ultra 131–154 tok/s | 备用模型的去审查加看图版本，没有 M5 Max 数据 |
| 2026-12-20 | Nemotron-Labs-Cascade-3-30B-A3B | M5 Max：oQ6e 128、oQ4e 140、4bit 184 tok/s；大小 16.6–24.4 GB | 省内存的备选，速度不超过主模型，无视觉 |

## 放不下或太慢

| 日期 | 模型 | 外部数据 | 判断 |
|---|---|---|---|
| 2026-12-27 | Agent-Venus-125BA6B | 自报 20 项能力测试中 17 项第一；oQ4e 109.8 GB，M5 Ultra 201–215 tok/s | 要停主模型，没有 M5 Max 数据 |
| 2026-12-26 | Hy4.1-flash 220B | Strata 0.2.43，M5 Max：IQ2_CH 平均 40.4 tok/s，预填充约 340；下载 126–135 GB | 要停主模型，速度也慢 |
| 2026-12-23 | DeepSeek-V4.1-Flash-1214 GSQ-RCO | 公开的最小档 IQ1_S 为 103.84 GB，另需 Engram 110.6 GB 放 SSD；未公开的 1.25 bpw 档在 M5 Max 上 29–32 tok/s | 要停主模型，下载约 223 GB |
| 2026-12-20 | INTELLECT-4 284B | MXFP8 296 GB | 超出内存 |

## 不换

| 日期 | 模型 | 外部数据 | 判断 |
|---|---|---|---|
| 2026-12-28 | HKV（HorizonKV）0.5.4 | 把长上下文缓存放 SSD。作者的 M5 Max 数据：Qwen4-35B 4bit 在 64K 预填充 880.9 tok/s，原版 2,254.9；1M 上下文省约 25 GB | 只接 mlx-lm，Qwen4 只支持单请求，不能接现用引擎；128K 以内估算最多省约 3.2 GB |
| 2026-12-26 | Qwen4-35B-A3B abliterated GSQ-RCO IQ3_XXS | 29.2 GB；M4 Pro 代码 226 tok/s | 需要运行作者自编译的引擎，精度也低于现用版本 |
| 2026-12-25 | Loyal-Puli-30B | 三值化 Muse，6.9 GB；M5 Max 45 tok/s，带草稿 66 | 代码和指令遵循掉分多 |
| 2026-12-24 | Qwen4-35B-A3B OptiQ-4bit | 33.4 GB；HumanEval 93.9 | 没有 M5 Max 测速，精度低于现用版本 |
| 2026-12-22 | Qwen4-35B-A3B Uncensored HauhauCS | Q6_K_P 54.6 GB，MLX oQ6e 71.8 GB；自报拒答 0/465 | 估算与现用主模型同速或更慢 |
| 2026-12-21 | Muse-Glimmer-1.5-30B Uncensored | 讨论区多人反馈仍会拒答 | 不推荐 |
| 2026-12-19 | Huihui-Qwen4-35B-A3B ZhStyle | Q4_K_M 39 GB；估算 llama.cpp 70–80 tok/s | 中文风格修正版，当时只有 GGUF |
