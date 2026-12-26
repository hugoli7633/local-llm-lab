[中文](2026-12-22-nemochonk-oq4e.md) · **English** · [日本語](2026-12-22-nemochonk-oq4e.ja.md) · [Home](../README.en.md)

# NemoChonk-Nano 95B-A7B oQ4e (oMLX 0.8.8)

Tested: 2026-12-22

## Conclusion

It passed 10/10 coding tasks against 7/10 for the main model, at about half the speed and about 63 GB wired. It was kept as a standby, then replaced three days later by the smaller [IQ3_S](2026-12-25-nemochonk-iq3s-strata.en.md).

## Setup

- Weights: mlx-community/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp (58.5 GB) with MTP
- Its thinking cannot be turned off: lowest level for speed, highest for coding. The main model had thinking off for speed and on for coding

## Results

Generation tok/s at temperature 0 / 1.0:

| Task | NemoChonk (oMLX 0.8.8) | Main model (oMLX 0.8.5) | Main model (oMLX 0.8.8) |
|---|---|---|---|
| Code | 85.1 / 88.1 | 190.2 / 182.5 | 195.2 / 184.2 |
| JSON | 100.8 / 98.1 | 183.5 / 182.4 | 211.8 / 191.0 |
| Chinese prose | 78.7 / 72.1 | 121.9 / 108.6 | 126.7 / 98.4 |
| Math | 111.8 / 99.2 | 193.9 / 179.8 | 221.8 / 198.6 |
| Prefill | 5K 3,323; 22K 3,401–3,419 | 7K 5,164; 31K 5,353 | Not tested |
| 4 concurrent, combined | 203–206 | 320–332 | 385–405 |
| Coding tasks | 10/10, 35,034 tokens | 7/10, 42,416 tokens | Not tested |

- Running alone, NemoChonk peaked at 66 GB wired with free memory no lower than 50%.
- The main model sometimes lists one number too few (149/150). It also happens with a single request, so it is a counting mistake, not corruption from concurrency.
- Refusal check, 4 questions: NemoChonk refused 2; the main model answered all 4.
