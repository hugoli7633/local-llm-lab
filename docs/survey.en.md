[中文](survey.md) · **English** · [日本語](survey.ja.md) · [Home](../README.en.md)

# Survey list

Models and engines reviewed but **not tested on this machine**. Numbers come from publishers or the community, not from here. Items marked "estimate" are derived from bandwidth and earlier measurements.

## Worth trying

| Date | Model | External data | Assessment |
|---|---|---|---|
| 2027-01-01 | Agnes-3.1-Flash | 42B-A4.4B (48-layer Qwen4-family architecture) plus 20B PLE, vision and MTP; claims 73.45 on DeepSWE 1.1 (61.8 for Qwen4-35B), 27.87 on Terminal-Bench 4.1 (21.7) and 23.80 on HLE-Diamond (11.1); no M5 Max data, uncensored oQ4e (39.4 GB) runs at 57.3–70.3 tok/s on M3 Max without MTP, oQ6e is 55.3 GB | Clearly higher claimed coding and reasoning scores than the main model, but no Splash or DFlash2 support yet; estimate from active parameters and local oMLX+MTP runs is about 100–125 tok/s (oQ6e) or 130–160 (oQ4e) on M5 Max — slower than the current main setup, still worth testing on oMLX |
| 2026-12-30 | FlashCUA-Qwen3.5-4B MLX 4-bit | 3.2 GB; author reports about 320 ms per step on M5 Max, 24/24 on button grounding, 21/24 on desktop actions (9/24 before fine-tuning), 5/7 on a live website | Small model built for computer use that turns a screenshot straight into a click; its action format is its own and needs an adapter |
| 2026-12-30 | NemoChonk-Nano 95B Unbound GSQ-RCO | IQ3_XXS 37.0 GB, IQ3_S 40.0 GB; claims 2/50 refusals on XSTest; IQ3_XXS on Splash 1.9.3 runs at 92 tok/s on M4 Max and 85 on M3 Max (about 12K input) | Uncensored alternative to the standby model on the same engine; no M5 Max data |
| 2026-12-28 | Agent-Venus-35BA3B MLX 6-bit | 48.7 GB; claims 83.1 on OSWorld-Verified against 61.2 for the base Qwen4-35B | Suits computer use and agent work, not uncensored; no speed data, estimate: same speed as the main model |
| 2026-12-26 | Swift-Qwen4-35B-A3B | Claims 21–54% fewer thinking tokens; uncensored oQ6e build is 48.7 GB, 84.9–93.3 tok/s on M3 Max | Drop-in replacement for the main weights; forum users say the score gain comes mostly from capping the baseline's tokens |

## Waiting

| Date | Model | External data | Assessment |
|---|---|---|---|
| 2027-01-01 | LLaDA3.0-Live MLX 8-bit | 12.0 GB (9.1 GB Thinker plus 2.9 GB Talker), full-duplex English and Chinese speech-to-speech and TTS | Needs the separate llada3-live-mlx runtime; not a text main model, revisit when voice is needed |
| 2026-12-31 | oMLX 0.8.10.dev2 | M5 Max, Qwen4-35B oQ4e: decode at 4K context 168 → 186 tok/s, at 1M context 85 → 111, prefill at 1M 3,238 → 3,987 (release notes) | Development build; waiting for the stable release |
| 2026-12-31 | LLaDA3.0-Air-Preview | 124B-A5.5B with vision and built-in block-diffusion drafting; claims 73.03 on Terminal-Bench 2.1 | Original weights and SGLang only; waiting for quantized builds and a Mac engine |
| 2026-12-30 | MiniCPM-o 5.5 | 35B-A3B that sees, listens, speaks and calls tools at the same time; Q4_K_M 21.2 GB, Q8_0 36.9 GB | Released on 2026-12-28; needs the separate llama.cpp-omni, and there is no Mac speed data |
| 2026-12-27 | Tess-4.5-Qwen4-35B-A3B | Coding-agent fine-tune; claims 128/150 on BenchLocal against 123 for the base, with 30% fewer tokens; 110 tok/s on code with M4 Max | Not uncensored, and no MLX 6-bit build yet |
| 2026-12-24 | NemoChonk-Nano 95B Uncensored oQ4e Vision | 58.5 GB; 131–154 tok/s on M5 Ultra | Uncensored standby alternative with vision; no M5 Max data |
| 2026-12-20 | Nemotron-Labs-Cascade-3-30B-A3B | M5 Max: oQ6e 128, oQ4e 140, 4bit 184 tok/s; 16.6–24.4 GB | A memory-saving alternative; no faster than the main model, no vision |

## Too large or too slow

| Date | Model | External data | Assessment |
|---|---|---|---|
| 2027-01-01 | Agnes-3.1-Pro | 147B-A8.3B plus 51B PLE, 396 GB original weights; community text-only oQ4e is 185 GB (about 37 tok/s on M5 Ultra 256 GB) | Exceeds memory, and under a custom non-open-source license |
| 2026-12-30 | Hy4.1-flash GSQ-RCO | Supported since Strata 0.2.45. M5 Max 128 GB: IQ2_XXS (44.4 GB) at 8K context reads 1,367 and writes 73.2 tok/s, 98.9 when sampling; Q3_K_S (68.7 GB) 1,251 / 62.2; also needs a 126.7 GB Engram on SSD | Much faster than earlier builds but still clearly slower than the main model; claims 64.6 on DeepSWE and 76.4 on Terminal-Bench 2.1, no clear coding advantage |
| 2026-12-27 | Agent-Venus-125BA6B | Claims first place in 17 of 20 capability tests; oQ4e is 109.8 GB, 201–215 tok/s on M5 Ultra | Requires stopping the main model; no M5 Max data |
| 2026-12-26 | Hy4.1-flash 220B | Strata 0.2.43 on M5 Max: IQ2_CH averages 40.4 tok/s, prefill about 340; 126–135 GB download | Requires stopping the main model, and slow |
| 2026-12-23 | DeepSeek-V4.1-Flash-1214 GSQ-RCO | Smallest public build, IQ1_S, is 103.84 GB plus a 110.6 GB Engram on SSD; the unreleased 1.25 bpw build runs at 29–32 tok/s on M5 Max | Requires stopping the main model and downloading about 223 GB |
| 2026-12-20 | INTELLECT-4 284B | MXFP8, 296 GB | Exceeds memory |

## Not switching

| Date | Model | External data | Assessment |
|---|---|---|---|
| 2027-01-01 | Uraion-2.0-35B | English coding fine-tune of Qwen4-35B, GGUF only (Q4_K_M 33.5 GB); claims 85.2% vs 80.8% across 500 tasks with 39.5% fewer thinking tokens | English-only, not uncensored, no MLX or Mac speed data; most claimed SWE wins came from the baseline hitting a 4K turn cap |
| 2026-12-31 | Qwen4-35B-A3B Uncensored Lockstep MLX 8-bit | 61.7 GB; claims 175.4 tok/s on code and 145 in chat with oMLX on M5 Max; about 35% fewer thinking tokens | 13 GB larger than the current build, and its claimed speed is lower |
| 2026-12-30 | Strata 0.2.45 + NemoChonk-Nano 95B | M5 Max: IQ2_S at 8K reads 1,829 and writes 136 tok/s (release notes); adds image input on Mac | Splash 1.9.3 runs the larger IQ3_S here at 163–166 tok/s on code with 5,132 prefill, so there is no reason to go back |
| 2026-12-30 | Unsloth Dynamic v3.5 Qwen4-35B-A3B UD-Q4_K_XL | 36.6 GB; claims 10–20% less reasoning; 387 tok/s on code and 9,526 prefill at 32K with Splash 1.9.3 on a 64 GB M5 Max | Slightly faster than the main model, but lower precision and not uncensored; the 6-bit UD-Q6_K_XL was not updated |
| 2026-12-28 | HKV (HorizonKV) 0.5.4 | Keeps long-context cache on SSD. Author's M5 Max data: Qwen4-35B 4bit prefill at 64K is 880.9 tok/s against 2,254.9 for stock; saves about 25 GB at 1M context | Works only with mlx-lm, one request at a time for Qwen4, and cannot attach to the current engine; estimate: saves at most about 3.2 GB within 128K |
| 2026-12-26 | Qwen4-35B-A3B abliterated GSQ-RCO IQ3_XXS | 29.2 GB; 226 tok/s on code with M4 Pro | Needs the author's self-built engine, and precision is lower than the current build |
| 2026-12-25 | Loyal-Puli-30B | Ternary Muse, 6.9 GB; 45 tok/s on M5 Max, 66 with a draft | Large drop in coding and instruction following |
| 2026-12-24 | Qwen4-35B-A3B OptiQ-4bit | 33.4 GB; HumanEval 93.9 | No M5 Max speed data, and precision is lower than the current build |
| 2026-12-22 | Qwen4-35B-A3B Uncensored HauhauCS | Q6_K_P 54.6 GB, MLX oQ6e 71.8 GB; claims 0/465 refusals | Estimate: same speed as the main model or slower |
| 2026-12-21 | Muse-Glimmer-1.5-30B Uncensored | Several forum users report it still refuses | Not recommended |
| 2026-12-19 | Huihui-Qwen4-35B-A3B ZhStyle | Q4_K_M 39 GB; estimate 70–80 tok/s on llama.cpp | Chinese style fix; GGUF only at the time |
