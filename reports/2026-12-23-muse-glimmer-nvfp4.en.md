[中文](2026-12-23-muse-glimmer-nvfp4.md) · **English** · [日本語](2026-12-23-muse-glimmer-nvfp4.ja.md) · [Home](../README.en.md)

# Muse Glimmer 1.5 30B, official NVFP4 (Splash 1.9.1)

Tested: 2026-12-23

## Conclusion

Clearly faster than the INT4 build from two days earlier, 10/10 on coding tasks, and only about 21 GB extra, so it can run alongside the main model. Kept as a standby; the main model is still faster overall.

## Setup

- Weights: meta-models/Muse-Glimmer-1.5-30B-NVFP4 (17.4 GB); draft: meta-models/Muse-Glimmer-1.5-30B-assistant (BF16, 5.5 GB)
- 128K context, int8 KV cache; NVFP4 is only the weight format, activations use BF16
- The INT4 column used a different engine and script and is for reference only

## Results

Generation tok/s at temperature 0 / 1.0:

| Task | NVFP4 + Splash | INT4 + oMLX | Main model |
|---|---|---|---|
| Code | 143.5 / 133.7 | 99.7 / 112.5 | 190.2 / 182.5 |
| JSON | 145.4 / 151.4 | 124.5 / 130.2 | 183.5 / 182.4 |
| Chinese prose | 74.4 / 45.5 | 33.8 / 33.6 | 121.9 / 108.6 |
| Math | 152.4 / 140.7 | 82.7 / 83.1 | 193.9 / 179.8 |
| Code editing | 225.3 / 223.8 | Not tested | 197.1 / 190.8 |
| Prefill | 5K 1,352; 22K 1,306; 82K 1,136 | 24K 989 | 7K 5,164; 31K 5,353 |
| 4 concurrent, combined | 483 / 584 | Not tested | 320–332 |
| Coding tasks | 10/10, 36,732 tokens | 8/8 | 7/10, 42,416 tokens |

- Found all 3 code words in an 82K-token input, after waiting 72 s for the first token.
- Tool calls: 4/4 correct.
- Stricter than the main model: refused 3 of 4 questions.
- Wired memory rose from about 35 GB to 57 GB with 58–59% free, returning to 73% after stopping.

## Limits

Splash 1.9.1 supports neither vision with these weights nor the NVFP4 draft.
