[中文](2026-10-16-qwen38-llamacpp-vs-strata.md) · **English** · [日本語](2026-10-16-qwen38-llamacpp-vs-strata.ja.md) · [Home](../README.en.md)

# Qwen3.8-Flash-Next: llama.cpp vs Strata

Tested: 2026-10-16

## Conclusion

Strata generates 1.51 times as fast as llama.cpp, prefills 1.75 times as fast, and uses about 11 GB less wired memory, so it became the default. The cost is twice the disk space and only one request at a time.

## Setup

- llama.cpp b11541 + bartowski IQ4_XS; Strata v0.1.44.1 + Unsloth UD-Q4_K_XL with MTP
- Earlier script: non-streaming, temperature 0, thinking off; results from run 2, after warm-up
- The quantizations differ, so this compares engine-plus-recommended-quantization pairs

## Results

| Metric | llama.cpp + IQ4_XS | Strata + UD-Q4_K_XL |
|---|---|---|
| Average tok/s | 52.8 | 79.6 |
| Short Q&A tok/s | 48.3 / 53.9 | 67.6 / 81.6 |
| Code tok/s | 52.9 / 53.6 | 91.4 / 94.2 |
| Long-form tok/s | 53.5 / 54.5 | 68.3 / 74.8 |
| Prefill tok/s | 930–962 | 1,646–1,664 |
| Long-text lookup (23.6K) | Correct, 25.5 s | Correct, 14.3 s |
| Peak wired | 97.2 GB | 85.8–86.7 GB |
| Free system memory | 20% | 28–31% |
| Startup time | 6–34 s | 8–28 s |
| Disk use | 98 GB | 195 GB |

Strata stability: 6 rounds of 23.6K-token context plus 6 long pieces, 139 seconds in a row, 12/12 succeeded and no process was killed for lack of memory.

## Outcome

The main model moved to Qwen4 35B on 2026-12-11. The IQ4_XS weights were deleted; the Strata build is kept.
