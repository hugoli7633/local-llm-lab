[中文](models.md) · **English** · [日本語](models.ja.md) · [Home](../README.en.md)

# Models tried

Only models that actually ran on this machine. Speed is generation tok/s, with ranges across tasks. Scripts and conditions differ, so use the individual reports for precise comparisons.

## Chat and code

| Model | Quantization and engine | Generation tok/s | Prefill tok/s | Memory | Coding tasks | Status |
|---|---|---|---|---|---|---|
| Qwen4 35B-A3B (Huihui, uncensored) | oQ6e, oMLX 0.8.9 + DFlash2 | 115–248 | 5,815–6,098 | 32–37 GB wired | 15/20 | Kept for rollback |
| Same | oQ6e, Splash 1.9.2 + DFlash2 | 132–486 | 8,981–9,147 | about 32–41 GB more | 16/20 | Kept for rollback |
| Same | oQ6e, Splash 1.9.3 + DFlash2 | 123–475 | 8,933–8,943 | about 30 GB more | 46/60 | Kept for rollback |
| Same | oQ6e, Splash 1.9.3 + EnvDraft tuned draft | 130–620 | 8,459 | Similar | Not tested | **Main model** |
| Same | oQ6e, oMLX 0.8.5 + MTP | 111–193 | 5,388–5,403 | Similar | 16/20 | Kept for rollback |
| Same | Q8_K_XL, llama.cpp | 45–70 | 1,984–2,034 | 44 GB wired | Not tested | Deleted |
| Qwen4 35B-A3B (official) | GSQ-RCO Q4_K_S, patched Strata 0.2.37 | 104–231 | 3,063–3,147 | About 33 GB extra | 8/10 | Deleted |
| Qwen4-35B-A3B official | Unsloth UD-Q6_K_XL, Splash 1.9.2 + DFlash2 | 132–482 | 9,125–9,141 | about 30 GB more | 22/30 | Tested, not adopted |
| NemoChonk-Nano 95B-A7B | GSQ-RCO IQ3_S, Strata 0.2.42 | 102–184 | 1,504–1,840 | About 50 GB extra | 10/10 | Kept for rollback |
| Same | GSQ-RCO IQ3_S, Splash 1.9.3 + DFlash2 | 133–491 | 5,027–5,132 | About 44 GB extra | 28/30 | **Standby** |
| Same | oQ4e, oMLX 0.8.8 | 72–112 | 3,323–3,419 | About 63 GB wired | 10/10 | Deleted |
| Muse Glimmer 1.5 30B | NVFP4, Splash 1.9.1 | 45–225 | 1,136–1,352 | About 21 GB extra | 10/10 | **Standby** |
| Same | QAD-INT4, oMLX 0.8.5 + DFlash | 34–130 | 989 | About 18–19.5 GB | 8/8 | Deleted |
| Qwen3.8-Flash-Next | UD-Q4_K_XL, Strata | 68–94 | 1,646–1,664 | About 86 GB wired | Not tested | Kept, unused |
| Same | IQ4_XS, llama.cpp | 48–55 | 930–962 | 97 GB wired | Not tested | Deleted |

The number of coding tasks varies: 8 is an early set, 10 is the current set, and 20 is the set of 10 run 2 times.

## Computer use

| Model | Purpose | Result | Status |
|---|---|---|---|
| Qwen3-VL-4B 4bit | Reads screenshots, picks controls | Controls 30/30, screenshot targets 34/37 | Chosen |
| Holo-3.1-4B 4bit | Same | Controls 23/30, screenshot targets 32/37 | Comparison |
| Qwen3-ASR-0.6B 8bit | Speech recognition | Usable; mishears a few short phrases | Chosen |
| FSMN-VAD | Detects whether someone is speaking | Usable | Chosen |

See the [report](../reports/2026-12-24-computer-use-models.en.md).

## Video translation and dubbing

| Model | Purpose | Measured memory |
|---|---|---|
| Qwen3-30B-A3B-Instruct-2507 8bit | Translation | About 32 GB |
| FunASR | Chinese speech recognition | Peak about 4.4 GB |
| IndexTTS-2.5 | Dubbing | CPU peak 10–13 GB; unusable on GPU |
| Fun-CosyVoice3 0.5B | Dubbing | CPU peak 9.2 GB |
| Demucs (htdemucs) | Vocal separation | Not measured |

See the [report](../reports/2026-12-20-speech-models-memory.en.md).

## Video generation and narration

| Model | Use | Measured memory | Status |
|---|---|---|---|
| MiniMax H3 8bit | Video with sound | Turbo 6 steps, 5 s at 1536×640: about 40 GB | On demand |
| Qwen3-TTS 1.7B VoiceDesign | Chinese narration | about 7.7 GB | On demand |
| Kokoro-82M v1.1-zh | Chinese narration | about 2.6 GB | On demand |

See the [report](../reports/2027-01-01-minimax-h3-video.en.md).
