[中文](2027-01-01-envdraft-dflash2-drafts.md) · **English** · [日本語](2027-01-01-envdraft-dflash2-drafts.ja.md) · [Home](../README.en.md)

# EnvDraft and three new DFlash2 drafts

Tested: 2027-01-01

## Conclusion

The speedup in the [EnvDraft article](https://mizore.blog/en/posts/qwen4-350-tokens-per-second-on-m3-max/) reproduces: the same edit request goes from 414 → 687 tok/s, 1.66 times as fast. The full engine only suits single-user experiments and will not go live. Its tuned draft, however, also works by itself in Splash 1.9.3: with no change to the engine or main weights, editing and tool-call tasks run about 9–23% faster, while writing code and prose is about the same. The dari-ai Agent draft is slower than the current one and KyokoTanaami's Universal is only about 2% faster, so neither is adopted. After extra tests, the tuned draft went live the same day.

## Setup

- Main model Huihui-Qwen4-35B-A3B oQ6e; current draft incoai/Qwen4-35B-A3B-DFlash2
- The first four columns use Splash 1.9.3 with the live settings except that the SSD cache is off; the EnvDraft column is its own patched Splash 1.9.2 plus the tuned draft
- The live main model stayed in memory but received no requests; configurations ran one at a time, in reverse order in the second round
- Except for the reproduction and where noted: temperature 0, each task 2 times; speed is total tokens over total decode time

## Reproducing the article

With the article's 4-bit official weights and replay script: stock 415 / 412 tok/s, EnvDraft 657 / 720 tok/s, 800 tokens each. The author's M3 Max went from 208 → 343. The four outputs were not all identical: the second stock run differed from the first stock run near the end, so the script reported a failed comparison. Both EnvDraft runs matched the first stock run.

## With our own main weights

| Task (tok/s) | Current draft | EnvDraft tuned draft | Agent | Universal | Full EnvDraft |
|---|---|---|---|---|---|
| Code edits and tool calls, thinking off | 302 | 353 | 287 | 312 | 381 |
| Thinking on | 260 | 273 | 250 | 265 | 277 |
| Writing code, JSON | 335 | 346 | 333 | 335 | 343 |
| Prose, maths | 214 | 213 | 219 | 204 | 226 |

## Checking with different tasks

The edit tasks above come from the author's own development and may favour that draft. New tasks used 6 Python standard library files, plus a second tool format:

| Task (tok/s) | Current draft | EnvDraft tuned draft | Full EnvDraft |
|---|---|---|---|
| Pi tool format | 291 | 364 | 408 |
| Second tool format | 472 | 502 | 513 |
| Thinking on | 284 | 316 | 373 |

- By geometric mean over tasks, the tuned draft is 23%, 9% and 14% faster respectively.
- 4 concurrent requests combined: 463–471 for the current draft, 506–641 tok/s for the tuned one (output lengths differ, so only the direction counts).
- At temperature 1.0, 8 edit tasks run 3 times each: about 11% faster; code and short prose about 2% faster. Image input works.
- Every configuration got the whole-file rename right. Edit correctness is covered in the extra tests below.

## Why not the full EnvDraft

- It handles one request at a time with a 32K context, and its gateway fixes the temperature at 0; the live service runs 4 concurrent requests and 128K.
- The patch is based on Splash 1.9.2 and is not in an official release, so upgrades would be ours to maintain.
- Its candidate gateway is designed around Pi's tool format; with another format it adds little beyond the draft alone.

## Extra tests before going live

- Mixed load for 20 minutes with 6 parallel clients (edits, edits with thinking, long documents, multi-turn, images, code, prose, aborted requests): 933 items, 0 server errors, 15 unsatisfactory answers, 11 of them edits.
- Edit comparison: 18 tasks, 24 runs each, temperature 0.7. Edits that applied and still compiled: tuned draft 419/432, current draft 413/432, with similar kinds of failure; combined speed with 4 parallel requests was 618 and 569 tok/s.
- Long context at 27K and 88K tokens: both drafts found every code, prefill time was the same and generation speed showed no clear difference.
- After changing the draft, the old SSD prompt cache no longer hits, so an existing conversation is read again in full the first time it continues.
- It went live the same day with about 22 seconds of downtime. The old draft is kept for rollback.

## Limits

A draft does not change how the main model picks tokens, but different batch widths cause small numeric differences, so even temperature 0 output can vary and token counts are not exactly equal. The stress test lasted only 20 minutes and context was tested up to 88K. The tuned draft's repository states no licence, so the weights are not redistributed here.
