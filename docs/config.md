**中文** · [English](config.en.md) · [日本語](config.ja.md) · [首页](../README.md)

# 当前配置

截至 2027-01-01。

## 硬件

Mac Studio，Apple M5 Max（18 核 CPU、40 核 GPU），128 GB 统一内存，macOS 27。模型放在外置 SSD 上。

## 架构

```
客户端 ──► 鉴权代理 ──► 推理引擎（只监听本机）
           校验用户密钥      Splash 1.9.3
           换成内部密钥      主模型 + DFlash2 草稿
```

- 接口兼容 OpenAI API。用户密钥可以随时增删，不用重启引擎。
- 代理有路径白名单，引擎的管理接口不对外。
- 代理和主模型都由 launchd 守护，进程退出会自动拉起。代理发现自己读不到密钥文件时会主动退出，再由 launchd 重启。

## 主模型

| 参数 | 值 |
|---|---|
| 权重 | [mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp](https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp) |
| 大小 | 48.7 GB，其中 n-gram 表 17.9、语言模型 29.2、视觉 0.9、MTP 0.7 |
| 草稿模型 | [incoai/Qwen4-35B-A3B-DFlash2](https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2) 加 [EnvDraft](https://github.com/mizorewww/envdraft) v1.0.0 的微调增量，见 [报告](../reports/2027-01-01-envdraft-dflash2-drafts.md)；原版保留 |
| 上下文 | 131,072 token |
| 并发 | 最多 4 个请求 |
| 内存上限 | 44 GB（`--max-memory`）；加载后 wired 只多约 32 GB，小于权重大小 |
| SSD 提示词缓存 | 开，放在 FileVault 加密的内置盘，最多 32 GB，每天最多写 100 GB，重启后保留 |
| 常驻 | 是，默认模型 |

这是去除了安全对齐（abliterated）的版本，会回答原版拒绝的请求，不适合直接开放给不受信任的用户。

做工具调用时要打开思考：关闭思考时它常常不调用工具，直接编造结果，见 [报告](../reports/2026-12-24-omlx-089-dflash2.md)。

### 换到 Splash 后的接口差别

- `n>1`、`logprobs` 和 `top_p=0` 会被拒绝。
- Splash 只接受本机的 Host 头，局域网访问会得到 403，所以代理转发时把 Host 改成本机地址。
- oMLX 0.8.9 停用但保留，可以回退。

## 备用模型

平时关闭，需要时再开，开之前先查内存。

| 模型 | 引擎 | 额外内存 | 什么时候用 |
|---|---|---|---|
| NemoChonk-Nano 95B GSQ-RCO IQ3_S | Splash 1.9.3 | 约 44 GB | 要更高的代码正确率 |
| Muse Glimmer 1.5 30B NVFP4 | Splash 1.9.1 | 约 21 GB | 代码任务，内存不宽裕时 |
| Qwen3.8-Flash-Next UD-Q4_K_XL | Strata（旧版） | wired 约 86 GB | 不能与主模型同开，仅保留 |

## 内存账

| 状态 | wired | 系统空闲内存 |
|---|---|---|
| 只开主模型（Splash，刚启动到跑满缓存） | 约 34–46 GB | 刚启动时约 70% |
| 主模型（oMLX 时期）+ Muse Glimmer NVFP4 | 约 57 GB | 58–59% |
| 主模型（oMLX 时期）+ NemoChonk IQ3_S | 约 85 GB | 34% |

## 版本沿革

| 日期 | 变化 |
|---|---|
| 2026-10-11 | llama.cpp + Qwen3.8-Flash-Next IQ4_XS |
| 2026-10-16 | 改用 Strata + UD-Q4_K_XL |
| 2026-12-11 | 改用 llama.cpp + Qwen4 35B Q8_K_XL |
| 2026-12-15 | 改用 oMLX 0.8.5 + Qwen4 35B oQ6e，开 MTP |
| 2026-12-20 | n-gram 表移到 SSD |
| 2026-12-24 | 升级到 oMLX 0.8.9，MTP 换成 DFlash2 |
| 2026-12-26 | 鉴权代理和主模型交给 launchd 守护 |
| 2026-12-28 | 引擎换成 Splash 1.9.2，权重和草稿不变；开启 SSD 提示词缓存 |
| 2026-12-29 | SSD 提示词缓存从未加密的外置盘移到加密的内置盘，并清掉外置盘上的旧缓存（约 102 GB） |
| 2026-12-29 | 主模型引擎升级到 Splash 1.9.3，权重和草稿不变；曾短暂打开 `--activations bf16`，因预填充慢约 15% 且没测出好处，当天改回默认精度；备用的 NemoChonk 从 Strata 换到 Splash 1.9.3。旧版都保留 |
| 2027-01-01 | 草稿模型换成 EnvDraft 微调版，编辑和工具调用快约 9–23%；引擎和主模型权重不变，旧草稿保留 |
