[中文](2026-12-15-qwen4-llamacpp-vs-omlx.md) · **English** · [日本語](2026-12-15-qwen4-llamacpp-vs-omlx.ja.md) · [Home](../README.en.md)

# Qwen4 35B-A3B: llama.cpp vs oMLX

Tested: 2026-12-15

## Conclusion

On the same model, oMLX averages 147.3 tok/s against 61.9 for llama.cpp, 2.4 times as fast, so oMLX was adopted. It uses about 10 GB more wired memory.

## Setup

- Model: Huihui-Qwen4-35B-A3B-abliterated; Q8_K_XL on llama.cpp (tested 2026-12-13), oQ6e with MTP on oMLX 0.8.5
- Earlier script, 1 run each

## Results

| Metric | llama.cpp + Q8_K_XL | oMLX + oQ6e + MTP |
|---|---|---|
| Average tok/s | 61.9 | 147.3 |
| Short Q&A tok/s | 61.8 / 69.9 | 130.3 / 141.4 |
| Code tok/s | 67.6 / 44.7 | 161.8 / 202.4 |
| Long-form tok/s | 58.6 / 68.9 | 125.2 / 122.8 |
| Prefill 5.3K tok/s | 2,034 | 1,862 |
| Prefill 23.6K tok/s | 1,984 | 4,720 |
| Long-text lookup (23.6K) | Correct | Correct |
| Peak wired | 44.0 GB | 53.9 GB |
| Free system memory | 63% | 59% |

## Limits

Precision differs (8 bit vs 6 bit), and quality was not compared.

## Outcome

The llama.cpp weights were deleted. Memory use was addressed in the [next report](2026-12-20-ple-ssd-offload.en.md).
