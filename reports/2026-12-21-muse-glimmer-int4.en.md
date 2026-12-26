[中文](2026-12-21-muse-glimmer-int4.md) · **English** · [日本語](2026-12-21-muse-glimmer-int4.ja.md) · [Home](../README.en.md)

# Muse Glimmer 1.5 30B INT4 (oMLX + DFlash)

Tested: 2026-12-21

## Conclusion

It passed all coding tasks, 8/8, but runs at roughly half the main model's speed, and Chinese prose gets no draft speed-up at about 34 tok/s. It was deleted afterwards; the [NVFP4 build](2026-12-23-muse-glimmer-nvfp4.en.md) was tested two days later.

## Setup

- Weights: seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit (17.4 GB), draft 1.87 GB
- oMLX 0.8.5, loaded together with the main model. Speed tests: low thinking for Muse, thinking off for the main model. Coding tasks: high thinking for Muse, thinking on for the main model

## Results

Generation tok/s at temperature 0 / 1.0:

| Task | Muse No draft | Muse + DFlash | Main model |
|---|---|---|---|
| Code | 33.1 / 32.9 | 99.7 / 112.5 | 193.1 / 193.5 |
| JSON | 33.0 / 32.8 | 124.5 / 130.2 | 204.9 / 224.9 |
| Chinese prose | 32.9 / 32.8 | 33.8 / 33.6 | 122.6 / 126.0 |
| Math | 32.9 / 32.8 | 82.7 / 83.1 | 183.4 / 192.8 |
| Prefill 24K | – | 989 | 4,970 |
| Coding tasks | – | 8/8, 18,047 tokens, 221 s | 7/8, 8,140 tokens, 48 s |

- Muse alone takes about 18–19.5 GB; both models together use 51.3 GB wired.
- Muse did not save tokens even on easy tasks.
- Refusal spot check, 8 questions: answered 6, gave an annotated example instead for 1, refused 1.
