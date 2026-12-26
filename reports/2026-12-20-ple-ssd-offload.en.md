[中文](2026-12-20-ple-ssd-offload.md) · **English** · [日本語](2026-12-20-ple-ssd-offload.ja.md) · [Home](../README.en.md)

# Saving memory by moving the n-gram table to SSD

Tested: 2026-12-20

## Conclusion

Turning on oMLX's `qwen4_ple_ssd_offload` cuts peak wired memory by about 17 GB and slows generation by about 12%, with the weights unchanged. It was kept on to leave room for other models.

## Setup

- oMLX 0.8.5 + Qwen4 35B oQ6e with MTP; compared back to back; model on an external SSD
- The n-gram table is 17.9 GB, more than a third of the 48.7 GB model

## Results

| Metric | RAM | SSD Run 1 | SSD Run 2 |
|---|---|---|---|
| Average tok/s | 154.6 | 136.7 | 135.0 |
| Short Q&A tok/s | 140.7 / 148.6 | 110.5 / 128.3 | 116.0 / 130.0 |
| Code tok/s | 184.9 / 192.5 | 161.5 / 183.4 | 160.9 / 167.6 |
| Long-form tok/s | 129.2 / 131.5 | 115.5 / 120.8 | 114.6 / 120.7 |
| Prefill 23.6K tok/s | 5,461 | 5,366 | 5,388 |
| Long-text lookup | Correct | Correct | Correct |
| Peak wired | 53.1 GB | 36.1 GB | 36.7 GB |
| Free system memory | 61% | 73% | 74% |

A community test found no effect on generation speed; that did not hold on this machine's external SSD.
