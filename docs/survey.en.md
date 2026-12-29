[中文](survey.md) · **English** · [日本語](survey.ja.md) · [Home](../README.en.md)

# Survey list

Models and engines reviewed but **not tested on this machine**. Numbers come from publishers or the community, not from here. Items marked "estimate" are derived from bandwidth and earlier measurements.

## Worth trying

| Date | Model | External data | Assessment |
|---|---|---|---|
| 2026-12-29 | Splash 1.9.3 + NemoChonk-Nano 95B GSQ-RCO | Community M5 Max 64 GB test of IQ3_XXS: 269 tok/s on code, 32K prefill 5,055; the SSD cache is now encrypted (release notes) | Could benefit both the main and standby models; suits a side-by-side test. Whether the local IQ3_S file loads is unverified |
| 2026-12-28 | Agent-Venus-35BA3B MLX 6-bit | 48.7 GB; claims 83.1 on OSWorld-Verified against 61.2 for the base Qwen4-35B | Suits computer use and agent work, not uncensored; no speed data, estimate: same speed as the main model |
| 2026-12-26 | Strata 0.2.44 + NemoChonk-Nano 95B IQ3_S | M5 Max sampled 91–115.9 tok/s, 110.3 at 60K context; prefill about 1,615 (release notes) | Engine upgrade for the standby model; suits a side-by-side retest |
| 2026-12-26 | Swift-Qwen4-35B-A3B | Claims 21–54% fewer thinking tokens; uncensored oQ6e build is 48.7 GB, 84.9–93.3 tok/s on M3 Max | Drop-in replacement for the main weights; forum users say the score gain comes mostly from capping the baseline's tokens |

## Waiting

| Date | Model | External data | Assessment |
|---|---|---|---|
| 2026-12-28 | Hy4.1-flash GSQ-RCO | IQ2_S is 54.1 GB plus a 126.7 GB Engram on SSD; claims scores close to the original on five tests | Strata 0.2.44 does not support these files yet; no Mac speed data |
| 2026-12-28 | oMLX 0.8.10.dev1 | M5 Max: Qwen4-35B with 4 concurrent requests 226 → 279 tok/s, 32K prefill 5,297 → 5,519 (release notes) | Development build; waiting for the stable release |
| 2026-12-27 | Tess-4.5-Qwen4-35B-A3B | Coding-agent fine-tune; claims 128/150 on BenchLocal against 123 for the base, with 30% fewer tokens; 110 tok/s on code with M4 Max | Not uncensored, and no MLX 6-bit build yet |
| 2026-12-24 | NemoChonk-Nano 95B Uncensored oQ4e Vision | 58.5 GB; 131–154 tok/s on M5 Ultra | Uncensored standby alternative with vision; no M5 Max data |
| 2026-12-20 | Nemotron-Labs-Cascade-3-30B-A3B | M5 Max: oQ6e 128, oQ4e 140, 4bit 184 tok/s; 16.6–24.4 GB | A memory-saving alternative; no faster than the main model, no vision |

## Too large or too slow

| Date | Model | External data | Assessment |
|---|---|---|---|
| 2026-12-27 | Agent-Venus-125BA6B | Claims first place in 17 of 20 capability tests; oQ4e is 109.8 GB, 201–215 tok/s on M5 Ultra | Requires stopping the main model; no M5 Max data |
| 2026-12-26 | Hy4.1-flash 220B | Strata 0.2.43 on M5 Max: IQ2_CH averages 40.4 tok/s, prefill about 340; 126–135 GB download | Requires stopping the main model, and slow |
| 2026-12-23 | DeepSeek-V4.1-Flash-1214 GSQ-RCO | Smallest public build, IQ1_S, is 103.84 GB plus a 110.6 GB Engram on SSD; the unreleased 1.25 bpw build runs at 29–32 tok/s on M5 Max | Requires stopping the main model and downloading about 223 GB |
| 2026-12-20 | INTELLECT-4 284B | MXFP8, 296 GB | Exceeds memory |

## Not switching

| Date | Model | External data | Assessment |
|---|---|---|---|
| 2026-12-28 | HKV (HorizonKV) 0.5.4 | Keeps long-context cache on SSD. Author's M5 Max data: Qwen4-35B 4bit prefill at 64K is 880.9 tok/s against 2,254.9 for stock; saves about 25 GB at 1M context | Works only with mlx-lm, one request at a time for Qwen4, and cannot attach to the current engine; estimate: saves at most about 3.2 GB within 128K |
| 2026-12-26 | Qwen4-35B-A3B abliterated GSQ-RCO IQ3_XXS | 29.2 GB; 226 tok/s on code with M4 Pro | Needs the author's self-built engine, and precision is lower than the current build |
| 2026-12-25 | Loyal-Puli-30B | Ternary Muse, 6.9 GB; 45 tok/s on M5 Max, 66 with a draft | Large drop in coding and instruction following |
| 2026-12-24 | Qwen4-35B-A3B OptiQ-4bit | 33.4 GB; HumanEval 93.9 | No M5 Max speed data, and precision is lower than the current build |
| 2026-12-22 | Qwen4-35B-A3B Uncensored HauhauCS | Q6_K_P 54.6 GB, MLX oQ6e 71.8 GB; claims 0/465 refusals | Estimate: same speed as the main model or slower |
| 2026-12-21 | Muse-Glimmer-1.5-30B Uncensored | Several forum users report it still refuses | Not recommended |
| 2026-12-19 | Huihui-Qwen4-35B-A3B ZhStyle | Q4_K_M 39 GB; estimate 70–80 tok/s on llama.cpp | Chinese style fix; GGUF only at the time |
