[中文](config.md) · **English** · [日本語](config.ja.md) · [Home](../README.en.md)

# Current setup

As of 2027-01-01.

## Hardware

Mac Studio, Apple M5 Max (18-core CPU, 40-core GPU), 128 GB unified memory, macOS 27. Models are stored on an external SSD.

## Architecture

```
Client ──► Auth proxy ──► Inference engine (local only)
           checks user key     Splash 1.9.3
           swaps in            main model +
           internal key        DFlash2 draft
```

- The API is OpenAI-compatible. User keys can be added or removed at any time without restarting the engine.
- The proxy has a path allowlist, so the engine's admin endpoints are not exposed.
- launchd supervises both the proxy and the main model and restarts them if they exit. The proxy also exits by itself, to be restarted, when it finds it cannot read the key file.

## Main model

| Parameter | Value |
|---|---|
| Weights | [mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp](https://huggingface.co/mlx-community/Huihui-Qwen4-35B-A3B-abliterated-oQ6e-mtp) |
| Size | 48.7 GB: n-gram table 17.9, language model 29.2, vision 0.9, MTP 0.7 |
| Draft model | [incoai/Qwen4-35B-A3B-DFlash2](https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2) with the tuning delta from [EnvDraft](https://github.com/mizorewww/envdraft) v1.0.0, see the [report](../reports/2027-01-01-envdraft-dflash2-drafts.en.md); the original is kept |
| Context | 131,072 tokens |
| Concurrency | Up to 4 requests |
| Memory limit | 44 GB (`--max-memory`); wired memory rises only about 32 GB on load, less than the weight size |
| SSD prompt cache | On, on the internal disk encrypted with FileVault, up to 32 GB, at most 100 GB written per day, kept across restarts |
| Pinned in memory | Yes, and the default model |

This build has its safety alignment removed (abliterated). It answers requests the original refuses, so it should not be opened directly to untrusted users.

Turn thinking on for tool calling. With thinking off, the model often skips the tool and makes up a result; see the [report](../reports/2026-12-24-omlx-089-dflash2.en.md).

### API differences after moving to Splash

- `n>1`, `logprobs` and `top_p=0` are rejected.
- Splash accepts only local Host headers and returned 403 to LAN clients, so the proxy rewrites Host to the local address.
- oMLX 0.8.9 is stopped but kept for rollback.

## Standby models

Normally off. Check free memory before starting one.

| Model | Engine | Extra memory | When to use |
|---|---|---|---|
| NemoChonk-Nano 95B GSQ-RCO IQ3_S | Splash 1.9.3 | About 44 GB | When code correctness matters more |
| Muse Glimmer 1.5 30B NVFP4 | Splash 1.9.1 | About 21 GB | Coding when memory is tighter |
| Qwen3.8-Flash-Next UD-Q4_K_XL | Strata (older build) | About 86 GB wired | Cannot run with the main model; kept only |

## Memory budget

| State | Wired | Free system memory |
|---|---|---|
| Main model only (Splash, from fresh start to full caches) | About 34–46 GB | About 70% after a fresh start |
| Main model (on oMLX) + Muse Glimmer NVFP4 | About 57 GB | 58–59% |
| Main model (on oMLX) + NemoChonk IQ3_S | About 85 GB | 34% |

## History

| Date | Change |
|---|---|
| 2026-10-11 | llama.cpp + Qwen3.8-Flash-Next IQ4_XS |
| 2026-10-16 | Moved to Strata + UD-Q4_K_XL |
| 2026-12-11 | Moved to llama.cpp + Qwen4 35B Q8_K_XL |
| 2026-12-15 | Moved to oMLX 0.8.5 + Qwen4 35B oQ6e with MTP |
| 2026-12-20 | Moved the n-gram table to SSD |
| 2026-12-24 | Upgraded to oMLX 0.8.9 and replaced MTP with DFlash2 |
| 2026-12-26 | Put the auth proxy and the main model under launchd |
| 2026-12-28 | Changed the engine to Splash 1.9.2; same weights and draft; turned on the SSD prompt cache |
| 2026-12-29 | Moved the SSD prompt cache from the unencrypted external disk to the encrypted internal disk, and removed the old caches from the external disk (about 102 GB) |
| 2026-12-29 | Upgraded the main model's engine to Splash 1.9.3; same weights and draft; `--activations bf16` was on briefly and reverted the same day, as prefill was about 15% slower with no measured benefit; moved the standby NemoChonk from Strata to Splash 1.9.3. Both old versions are kept |
| 2027-01-01 | Replaced the draft model with the EnvDraft tuned version; edits and tool calls are about 9–23% faster; same engine and main weights, old draft kept |
