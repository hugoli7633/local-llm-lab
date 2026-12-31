**中文** · [English](models.en.md) · [日本語](models.ja.md) · [首页](../README.md)

# 试过的模型

只列在本机真正跑过的。速度是生成 tok/s，范围来自不同任务；测试脚本和条件有差别，精确对比请看各报告。

## 对话与代码

| 模型 | 量化与引擎 | 生成 tok/s | 预填充 tok/s | 内存 | 代码题 | 现状 |
|---|---|---|---|---|---|---|
| Qwen4 35B-A3B（Huihui 去审查） | oQ6e，oMLX 0.8.9 + DFlash2 | 115–248 | 5,815–6,098 | wired 32–37 GB | 15/20 | 可回退 |
| 同上 | oQ6e，Splash 1.9.2 + DFlash2 | 132–486 | 8,981–9,147 | 多约 32–41 GB | 16/20 | 可回退 |
| 同上 | oQ6e，Splash 1.9.3 + DFlash2 | 123–475 | 8,933–8,943 | 多约 30 GB | 46/60 | 可回退 |
| 同上 | oQ6e，Splash 1.9.3 + EnvDraft 微调草稿 | 130–620 | 8,459 | 同级 | 未测 | **主模型** |
| 同上 | oQ6e，oMLX 0.8.5 + MTP | 111–193 | 5,388–5,403 | 同级 | 16/20 | 可回退 |
| 同上 | Q8_K_XL，llama.cpp | 45–70 | 1,984–2,034 | wired 44 GB | 未测 | 已删除 |
| Qwen4 35B-A3B（官方） | GSQ-RCO Q4_K_S，Strata 0.2.37 加补丁 | 104–231 | 3,063–3,147 | 多约 33 GB | 8/10 | 已删除 |
| Qwen4-35B-A3B 官方版 | Unsloth UD-Q6_K_XL，Splash 1.9.2 + DFlash2 | 132–482 | 9,125–9,141 | 多约 30 GB | 22/30 | 已测，不替换 |
| NemoChonk-Nano 95B-A7B | GSQ-RCO IQ3_S，Strata 0.2.42 | 102–184 | 1,504–1,840 | 多约 50 GB | 10/10 | 可回退 |
| 同上 | GSQ-RCO IQ3_S，Splash 1.9.3 + DFlash2 | 133–491 | 5,027–5,132 | 多约 44 GB | 28/30 | **备用** |
| 同上 | oQ4e，oMLX 0.8.8 | 72–112 | 3,323–3,419 | wired 约 63 GB | 10/10 | 已删除 |
| Muse Glimmer 1.5 30B | NVFP4，Splash 1.9.1 | 45–225 | 1,136–1,352 | 多约 21 GB | 10/10 | **备用** |
| 同上 | QAD-INT4，oMLX 0.8.5 + DFlash | 34–130 | 989 | 约 18–19.5 GB | 8/8 | 已删除 |
| Qwen3.8-Flash-Next | UD-Q4_K_XL，Strata | 68–94 | 1,646–1,664 | wired 约 86 GB | 未测 | 保留，不用 |
| 同上 | IQ4_XS，llama.cpp | 48–55 | 930–962 | wired 97 GB | 未测 | 已删除 |

代码题的题数不同：8 题是早期题集，10 题是现行题集，20 是 10 题各跑 2 次。

## 电脑操控

| 模型 | 用途 | 结果 | 现状 |
|---|---|---|---|
| Qwen3-VL-4B 4bit | 看截图、选控件 | 控件 30/30，截图定位 34/37 | 选用 |
| Holo-3.1-4B 4bit | 同上 | 控件 23/30，截图定位 32/37 | 对照 |
| Qwen3-ASR-0.6B 8bit | 语音识别 | 可用，个别短语会听错 | 选用 |
| FSMN-VAD | 判断有没有人说话 | 可用 | 选用 |

见 [报告](../reports/2026-12-24-computer-use-models.md)。

## 视频翻译与配音

| 模型 | 用途 | 内存实测 |
|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 8bit | 翻译 | 约 32 GB |
| FunASR | 中文语音识别 | 峰值约 4.4 GB |
| IndexTTS-2.5 | 配音 | CPU 峰值 10–13 GB；GPU 不可用 |
| Fun-CosyVoice3 0.5B | 配音 | CPU 峰值 9.2 GB |
| Demucs（htdemucs） | 人声分离 | 未测 |

见 [报告](../reports/2026-12-20-speech-models-memory.md)。

## 视频生成与旁白

| 模型 | 用途 | 内存实测 | 现状 |
|---|---|---|---|
| MiniMax H3 8bit | 视频加声音 | Turbo 6 步，5 秒 1536×640：约 40 GB | 按需启动 |
| Qwen3-TTS 1.7B VoiceDesign | 中文旁白 | 约 7.7 GB | 按需启动 |
| Kokoro-82M v1.1-zh | 中文旁白 | 约 2.6 GB | 按需启动 |

见 [报告](../reports/2027-01-01-minimax-h3-video.md)。
