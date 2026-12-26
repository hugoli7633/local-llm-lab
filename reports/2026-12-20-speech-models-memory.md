**中文** · [English](2026-12-20-speech-models-memory.en.md) · [日本語](2026-12-20-speech-models-memory.ja.md) · [首页](../README.md)

# 语音模型的内存占用

测试日期：2026-12-20

## 结论

为视频翻译配音选模型时测了内存。IndexTTS-2.5 在 GPU 上会吃满内存，只能用 CPU；配音模型都改用 CPU 跑正式结果。

## 结果

| 模型 | CPU | GPU（MPS） |
|---|---|---|
| IndexTTS-2.5 | 10–13 GB | 175 GB |
| Fun-CosyVoice3 0.5B | 9.2 GB | 6.9 GB |

- IndexTTS-2.5 的 175 GB 是约数，已超过物理内存。
- Fun-CosyVoice3 第一次在 GPU 上跑长文本时进程涨到 26.6 GB，被 25 GB 的看门狗停掉；修改两处调用后 GPU 峰值为 6.9 GB，进程共 15.6 GB。
- FunASR 识别中文的峰值约 4.4 GB。

## 局限

只测了内存能不能承受，没有评比音质。
