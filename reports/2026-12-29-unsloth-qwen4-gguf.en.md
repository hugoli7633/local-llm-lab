[中文](2026-12-29-unsloth-qwen4-gguf.md) · **English** · [日本語](2026-12-29-unsloth-qwen4-gguf.ja.md) · [Home](../README.en.md)

# Unsloth's Qwen4-35B-A3B GGUF (UD-Q6_K_XL)

Tested: 2026-12-29

## Conclusion

On the same engine, Splash 1.9.2, it runs at essentially the main model's speed, and coding, tool calling and vision showed no measurable gap. It is the official, unmodified model and refuses some legitimate requests, so the main model stays. On llama.cpp with MTP, code runs at about 39% of the Splash speed.

## Setup

- Model: UD-Q6_K_XL from unsloth/Qwen4-35B-A3B-GGUF, about 53 GB, checksums verified
- Baseline: the main model, Huihui-Qwen4-35B-A3B oQ6e, on Splash 1.9.2
- Both use the same DFlash2 draft on Splash; llama.cpp is b13759 and reads the n-gram table from SSD on demand
- The main model stayed in memory; speed runs took turns, with thinking off. Splash cells average 4 runs, llama.cpp cells average 2

## Speed (tok/s)

| Task | New, Splash | Main, Splash | New, llama.cpp | With MTP | With DFlash2 |
|---|---|---|---|---|---|
| Code | 349 | 347 | 86 | 135 | 119 |
| JSON | 325 | 324 | 87 | 138 | 117 |
| Short Chinese prose | 132 | 128 | 86 | 81 | 58 |
| Math | 385 | 374 | 87 | 136 | 138 |
| Code editing | 482 | 484 | 86 | 146 | 131 |
| Prefill 31K | 9,125 / 9,141 | 9,085 / 9,150 | 1,969 | 1,855 | Not tested |

Total at 4 concurrent requests: 1,337–1,374 for the new model, 1,363–1,382 for the main model.

## Quality

| Item | New model | Main model |
|---|---|---|
| Coding (10 problems, 3 runs each, thinking on) | 22/30 | 24/30 |
| Coding output tokens | 132,379 | 159,394 |
| Tool calls, thinking on | 30/30 | 30/30 |
| Tool calls, thinking off | 30/30 | 30/30 |
| Vision: order number, counting, button position | 24/24 each | 24/24 each |
| Refusals (4 legitimate requests) | Refused 2 | Answered all |

- The coding gap is within run-to-run variation. The new model used about 17% fewer tokens, but the sample is small and each model hit the 16,000-token limit 1 time, so this does not prove shorter reasoning.
- The tool and vision tasks were easy: both models scored full marks, so they do not separate the two.

## Memory

Wired memory after loading: about 30 GB more on Splash, about 33 GB more on llama.cpp.

## Not tested

Other quantization levels, long runs, real clients, a full 128K context, and quality on llama.cpp.
