[中文](README.md) · **English** · [日本語](README.ja.md)

# Local LLM Lab Notes

Technical notes on deploying and testing large language models on one Apple M5 Max with 128 GB of unified memory: the current setup, every model tried, what was measured, and what went wrong. Updated after each test or investigation.

Last updated: 2027-01-01

## Current setup

| Item | In use |
|---|---|
| Main model | Huihui-Qwen4-35B-A3B-abliterated, oQ6e quantization (48.7 GB, MLX) |
| Engine | Splash 1.9.3 + DFlash2 draft model (EnvDraft tuned) |
| Generation speed | Code 325, JSON 317, math 363, short Chinese prose 129 tok/s |
| Prefill | About 8,930 tok/s (31K-token input) |
| Memory | About 34–46 GB wired (grows with caches; 44 GB limit plus system use) |
| Standby models | NemoChonk-Nano 95B (IQ3_S, Splash), Muse Glimmer 1.5 30B (NVFP4, Splash) |

See [Current setup](docs/config.en.md).

## Documents

- [Current setup](docs/config.en.md): architecture, parameters, memory budget
- [Models tried](docs/models.en.md): summary table and what happened to each model
- [Test method](docs/method.en.md): tasks, definitions, limits
- [Lessons learned](docs/lessons.en.md)
- [Survey list](docs/survey.en.md): models reviewed but not tested here

## Test reports

| Date | Report | Conclusion |
|---|---|---|
| 2027-01-01 | [MiniMax H3 video generation](reports/2027-01-01-minimax-h3-video.en.md) | 8–9 minutes per 5-second shot with the adapter; also two Chinese narration models |
| 2027-01-01 | [Pi with and without Oppi](reports/2027-01-01-oppi-vs-pi.en.md) | No clear winner, not adopted |
| 2027-01-01 | [EnvDraft and three new drafts](reports/2027-01-01-envdraft-dflash2-drafts.en.md) | The tuned draft makes edits and tool calls about 9–23% faster; now live |
| 2026-12-29 | [Splash 1.9.3: main model and NemoChonk](reports/2026-12-29-splash-193.en.md) | NemoChonk is much faster, the main model's speed is unchanged; both now use it |
| 2026-12-29 | [Unsloth Qwen4 GGUF](reports/2026-12-29-unsloth-qwen4-gguf.en.md) | Same speed as the main model, refuses some requests, not adopted |
| 2026-12-28 | [Main model on Splash 1.9.2](reports/2026-12-28-splash-192-qwen4.en.md) | 60% faster on code, now live |
| 2026-12-25 | [NemoChonk-Nano 95B IQ3_S](reports/2026-12-25-nemochonk-iq3s-strata.en.md) | Runs alongside the main model; now a standby |
| 2026-12-24 | [oMLX 0.8.9 + DFlash2](reports/2026-12-24-omlx-089-dflash2.en.md) | Code is 23% faster; now the rollback option |
| 2026-12-24 | [Small models for computer use](reports/2026-12-24-computer-use-models.en.md) | Chose Qwen3-VL-4B |
| 2026-12-23 | [Muse Glimmer 1.5 NVFP4](reports/2026-12-23-muse-glimmer-nvfp4.en.md) | Faster than the INT4 build; kept as a standby |
| 2026-12-22 | [NemoChonk-Nano 95B oQ4e](reports/2026-12-22-nemochonk-oq4e.en.md) | All coding tasks passed, at about half the main model's speed |
| 2026-12-22 | [Strata 0.2.37 with Qwen4](reports/2026-12-22-strata-0237-qwen4.en.md) | Misreads long inputs; not adopted |
| 2026-12-21 | [Muse Glimmer 1.5 INT4](reports/2026-12-21-muse-glimmer-int4.en.md) | Slow on Chinese prose; not kept |
| 2026-12-20 | [n-gram table on SSD](reports/2026-12-20-ple-ssd-offload.en.md) | Saves about 17 GB, about 12% slower |
| 2026-12-20 | [Memory use of speech models](reports/2026-12-20-speech-models-memory.en.md) | Some models exhaust memory on the GPU |
| 2026-12-15 | [Qwen4 35B: llama.cpp vs oMLX](reports/2026-12-15-qwen4-llamacpp-vs-omlx.en.md) | oMLX is 2.4 times as fast |
| 2026-10-16 | [Qwen3.8-Flash-Next: llama.cpp vs Strata](reports/2026-10-16-qwen38-llamacpp-vs-strata.en.md) | Strata is 1.51 times as fast |

## How to read this

- Numbers without a source were measured on this machine. Other people's numbers carry their source and device, and estimates are labelled "estimate".
- Most items were run only once or twice, so small gaps are not conclusive.
- The Chinese version is the primary one. If the English or Japanese version differs, the Chinese version applies.

## Maintenance

Both checks must pass before a change is merged:

```bash
PRIVACY_DENYLIST=<private word list outside the repo> python3 -I tools/privacy_check.py   # privacy, mandatory
python3 -I tools/check_i18n.py                                                            # numbers match across languages, links work
```

After cloning, run `git config core.hooksPath .githooks` to run them automatically before every push.
