**中文** · [English](README.en.md) · [日本語](README.ja.md)

# 本地大模型实测记录

在一台 Apple M5 Max（128 GB 统一内存）上部署和测试本地大模型的技术记录：现在用什么配置、试过哪些模型、测了什么、踩过哪些坑。每次测试或调查后更新。

最近更新：2027-01-01

## 目前的配置

| 项目 | 现用 |
|---|---|
| 主模型 | Huihui-Qwen4-35B-A3B-abliterated，oQ6e 量化（48.7 GB，MLX） |
| 引擎 | Splash 1.9.3 + DFlash2 草稿模型（EnvDraft 微调版） |
| 生成速度 | 代码 325、JSON 317、数学 363、中文短文 129 tok/s |
| 预填充 | 约 8,930 tok/s（31K token 输入） |
| 内存 | wired 约 34–46 GB（随缓存增长，上限 44 GB 加系统占用） |
| 备用模型 | NemoChonk-Nano 95B（IQ3_S，Splash）、Muse Glimmer 1.5 30B（NVFP4，Splash） |

详见 [当前配置](docs/config.md)。

## 文档

- [当前配置](docs/config.md)：架构、参数、内存账
- [试过的模型](docs/models.md)：总表和每个模型的去留
- [测试方法](docs/method.md)：题目、口径、局限
- [踩坑记录](docs/lessons.md)
- [调研清单](docs/survey.md)：看过但没有实测的模型

## 测试报告

| 日期 | 报告 | 一句话结论 |
|---|---|---|
| 2027-01-01 | [MiniMax H3 视频生成](reports/2027-01-01-minimax-h3-video.md) | 加速后 5 秒镜头 8–9 分钟；另测两个中文旁白模型 |
| 2027-01-01 | [Pi 装不装 Oppi](reports/2027-01-01-oppi-vs-pi.md) | 分不出高下，不采用 |
| 2027-01-01 | [EnvDraft 和三个新草稿](reports/2027-01-01-envdraft-dflash2-drafts.md) | 微调草稿让编辑和工具调用快约 9–23%，已上线 |
| 2026-12-29 | [Splash 1.9.3：主模型和 NemoChonk](reports/2026-12-29-splash-193.md) | NemoChonk 明显更快，主模型速度不变；都已换用 |
| 2026-12-29 | [Unsloth Qwen4 GGUF](reports/2026-12-29-unsloth-qwen4-gguf.md) | 与主模型速度相同，会拒答，不替换 |
| 2026-12-28 | [Splash 1.9.2 跑主模型](reports/2026-12-28-splash-192-qwen4.md) | 代码快 60%，已上线 |
| 2026-12-25 | [NemoChonk-Nano 95B IQ3_S](reports/2026-12-25-nemochonk-iq3s-strata.md) | 能和主模型同开，成为备用 |
| 2026-12-24 | [oMLX 0.8.9 + DFlash2](reports/2026-12-24-omlx-089-dflash2.md) | 代码快 23%，现为回退方案 |
| 2026-12-24 | [电脑操控用的小模型](reports/2026-12-24-computer-use-models.md) | 选 Qwen3-VL-4B |
| 2026-12-23 | [Muse Glimmer 1.5 NVFP4](reports/2026-12-23-muse-glimmer-nvfp4.md) | 比 INT4 版快，留作备用 |
| 2026-12-22 | [NemoChonk-Nano 95B oQ4e](reports/2026-12-22-nemochonk-oq4e.md) | 代码题全对，速度约为主模型一半 |
| 2026-12-22 | [Strata 0.2.37 跑 Qwen4](reports/2026-12-22-strata-0237-qwen4.md) | 长文本会读错，不采用 |
| 2026-12-21 | [Muse Glimmer 1.5 INT4](reports/2026-12-21-muse-glimmer-int4.md) | 中文行文慢，未保留 |
| 2026-12-20 | [n-gram 表放 SSD](reports/2026-12-20-ple-ssd-offload.md) | 省约 17 GB，慢约 12% |
| 2026-12-20 | [语音模型的内存占用](reports/2026-12-20-speech-models-memory.md) | 有的模型在 GPU 上会吃满内存 |
| 2026-12-15 | [Qwen4 35B：llama.cpp 与 oMLX](reports/2026-12-15-qwen4-llamacpp-vs-omlx.md) | oMLX 快 2.4 倍 |
| 2026-10-16 | [Qwen3.8-Flash-Next：llama.cpp 与 Strata](reports/2026-10-16-qwen38-llamacpp-vs-strata.md) | Strata 快 1.51 倍 |

## 阅读说明

- 没注明来源的数字都是本机实测；别人的数据会写明来源和设备，估算会标「估算」。
- 多数项目只跑一到两次，小差距不要当成定论。
- 中文版是主版本；英文版和日文版如有出入，以中文为准。

## 维护

新增或修改内容后，两项检查都通过才能合并：

```bash
PRIVACY_DENYLIST=<仓库外的私有词表> python3 -I tools/privacy_check.py   # 脱敏，强制
python3 -I tools/check_i18n.py                                          # 三语数字一致、链接有效
```

克隆后执行 `git config core.hooksPath .githooks`，推送前会自动检查。
