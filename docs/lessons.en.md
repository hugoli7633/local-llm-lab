[中文](lessons.md) · **English** · [日本語](lessons.ja.md) · [Home](../README.en.md)

# Lessons learned

## Silent errors

These raise no error, and speed tests alone do not reveal them.

| Problem | Symptom | Fix |
|---|---|---|
| Strata 0.2.37 misreads long text on M5 Max | Mostly fails to find a code word above about 7K tokens | A Metal shader read FP16 data as float (upstream PR #10751); changing one type fixed it |
| oMLX 0.8.9 server mode with Qwen3-VL | All screenshot coordinates are off, 2/37 | Use the server bundled with mlx-vlm, 34/37 |
| mlx-vlm prefill chunk too small | Coordinates are off for images above 2,048 tokens | Add `--prefill-step-size 16384` |
| oMLX 0.8.6rc2 with MTP | Wrong output with 3 or more concurrent requests | Skip that version |
| Tool calling on the main model with thinking off | Skips the tool and makes up a result | Turn thinking on |
| Treating repeats of one prompt as independent samples | After a cache hit, samples from one server are not independent, and the tool-call rate drifts with the cache | Send a different `cache_salt` with each request, or pool several restarts |

Every engine change is therefore tested for long-text lookup, concurrent output and tool calls, not just speed.

## Memory

- **Model size is not memory use.** IndexTTS-2.5 grew to about 175 GB on the GPU (MPS) but needs only 10–13 GB on the CPU.
- Cap PyTorch's MPS memory with `PYTORCH_MPS_HIGH_WATERMARK_RATIO=0.25`, and run a watchdog that stops the process if it goes over.
- With mmap loading, process RSS includes file cache. Judge pressure by wired memory and free system memory.
- Strata moves more than 100 GB of data while packing a model, so stop every other engine first.

## Speed

- **Other people's findings may not carry over.** Community tests said keeping the n-gram table on SSD did not affect generation speed; on this machine's external drive it was about 12% slower.
- What a draft model gains depends on the content: a lot for code and JSON, possibly nothing for Chinese prose.
- The first round after loading is clearly slower, so warm up before measuring.
- Running two models at once slows both down.

## Operations

- **Health checks need a real key.** Judging by the logs, from the night of 2026-12-24 the auth proxy was still running and `/health` looked fine, but it could no longer read the key file on the external drive, so valid keys got 401. This was only noticed on 2026-12-26.
- "Restart on crash" does not help here, because the process never crashed. The proxy now exits when it cannot read the key file. Why the old process lost access was never established.
- macOS refuses external-drive access to the system perl and zsh when launchd starts them, without any prompt. The proxy script, keys and logs were moved to the internal drive for this reason.
- llama-server reads its key file only at startup, so changing keys without a restart needs a proxy in front.

## Downloads and verification

- Pin weights to a specific commit and check the SHA256 after downloading.
- New shards do not mean new weights: once packed, Unsloth v3.1 UD-Q4_K_XL was byte-for-byte identical to the old version.
- Check the conditions behind model card scores, such as whether the baseline had a token limit.
