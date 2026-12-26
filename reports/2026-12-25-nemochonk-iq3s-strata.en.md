[中文](2026-12-25-nemochonk-iq3s-strata.md) · **English** · [日本語](2026-12-25-nemochonk-iq3s-strata.ja.md) · [Home](../README.en.md)

# NemoChonk-Nano 95B GSQ-RCO IQ3_S (Strata 0.2.42)

Tested: 2026-12-25

## Conclusion

Nearly a third smaller than oQ4e and faster at generation, with the same 10/10 on coding tasks, and it runs alongside the main model. It replaced oQ4e as the standby. The downsides are slower prefill, queued concurrent requests, and no vision on Mac.

## Setup

- Weights: ISTA-DASLab GSQ-RCO IQ3_S (40.0 GB), draft 1.08 GB, context 131,072
- The main model was loaded but idle; oQ4e figures are from [running alone on 2026-12-22](2026-12-22-nemochonk-oq4e.en.md)

## Results

Generation tok/s at temperature 0 / 1.0:

| Task | IQ3_S + Strata 0.2.42 | oQ4e + oMLX 0.8.8 |
|---|---|---|
| Code | 112.8 / 102.3 | 85.1 / 88.1 |
| JSON | 114.6 / 102.0 | 100.8 / 98.1 |
| Chinese prose | 111.9 / 101.6 | 78.7 / 72.1 |
| Math | 145.7 / 102.2 | 111.8 / 99.2 |
| Code editing | 184.3 / 102.0 | Not tested |
| Prefill | 5K 1,504; 22K 1,840 | 5K 3,323; 22K 3,401–3,419 |
| 4 concurrent, combined | 116–124 | 203–206 |
| Coding tasks | 10/10, 55,193 tokens | 10/10, 35,034 tokens |

- The draft only helps at temperature 0. At 33K context it runs at 100.9 / 93.0 tok/s.
- Across 7 text lengths from 2.6K to 60K, all 3 code words were found every time.
- Tool calls: 10/10 with low thinking, 10/10 with high thinking.
- When both generate at once, the main model drops from 220 to 137 tok/s and this one from 102 to 80.
- With both running, wired memory rises from 35 GB to 85 GB and free memory falls from 73% to 34%.

## Limits

Long continuous runs and inputs above 60K were not tested.
