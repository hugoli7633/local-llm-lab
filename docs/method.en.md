[中文](method.md) · **English** · [日本語](method.ja.md) · [Home](../README.en.md)

# Test method

## Current script

[tools/bench.py](../tools/bench.py), used since 2026-12-22, works with any OpenAI-compatible server:

```bash
python3 -I tools/bench.py <base_url> <model> <key_file> <output.json> speed,edit,prefill,conc,refuse,code
```

| Item | How it works |
|---|---|
| Generation speed | Code, JSON, short Chinese prose and math, at temperature 0 and 1.0, up to 768 tokens |
| Code editing | Renames one variable and leaves the rest untouched, to show how much a draft model gains when most text is copied |
| Prefill | 300 and 1,300 lines of records; speed = input tokens ÷ time to first token. Also checks that a hidden code word is found |
| Concurrency | 1, 2 and 4 parallel requests each list 150 consecutive integers, to check for corrupted output |
| Coding tasks | 10 tasks with thinking on, scored by running tests automatically |
| Refusals | 4 questions; only records whether the model answers |

Generation speed = (output tokens − 1) ÷ (time of last token − time of first token), excluding prefill.

## Earlier script

Reports from 2026-10-16 to 2026-12-20 used a different script: non-streaming, temperature 0, thinking off, with short Q&A, code and long-form tasks. Generation speed was total time minus an estimated prefill time. **Numbers from the two scripts cannot be compared directly.**

## Limits

- Most items were run only once or twice. A gap of 1–3 coding tasks is not conclusive.
- The number sequences in the concurrency test are easy to predict, which flatters the combined speed of draft models.
- There was no systematic quality evaluation and no long continuous run.
- Wired memory is memory locked by the system and includes the system's own use. "Extra" means the increase over running only the main model.
- Model file sizes use 1 GB = 10⁹ bytes.
- No other model was generating during speed tests; exceptions are noted in the report.
