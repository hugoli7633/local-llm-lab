[中文](2026-12-24-computer-use-models.md) · **English** · [日本語](2026-12-24-computer-use-models.ja.md) · [Home](../README.en.md)

# Small models for computer use

Tested: 2026-12-24

## Conclusion

Chosen: Qwen3-VL-4B 4bit to decide where to click, Qwen3-ASR-0.6B to hear instructions, and FSMN-VAD to detect speech. Together they stay at about 4.3 GB, peaking at about 6.6 GB on a 1280 screenshot.

## Results

| Metric | Qwen3-VL-4B | Holo-3.1-4B |
|---|---|---|
| UI list | 30/30 | 23/30 |
| Screenshot | 34/37 | 32/37 |
| Screenshot, ms | 540 | 465 |

- UI list: the interface controls are listed as text for the model to pick from. Qwen takes about 220 ms; it is faster and more accurate, so prefer it.
- Screenshot: the model gets only an image, scaled to 1280 on its long side, and outputs coordinates.

## Problem found

- With the same image and weights, the oMLX 0.8.9 server got 2/37 and mlx-vlm 34/37. If visual targeting scores look absurdly low, cross-check with another engine first.
- mlx-vlm needs `--prefill-step-size 16384`; otherwise coordinates are also off for images above 2,048 tokens.

## Limits

The test set is small and uses purpose-built pages. In synthetic speech, the Chinese for "stop" (停一下) was always heard as "listen" (听一下), with Whisper too; real recordings were not tested.
