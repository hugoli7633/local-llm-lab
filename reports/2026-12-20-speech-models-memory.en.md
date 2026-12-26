[中文](2026-12-20-speech-models-memory.md) · **English** · [日本語](2026-12-20-speech-models-memory.ja.md) · [Home](../README.en.md)

# Memory use of speech models

Tested: 2026-12-20

## Conclusion

Memory was measured while choosing models for video translation and dubbing. IndexTTS-2.5 exhausts memory on the GPU and only works on the CPU; final dubbing results were all produced on the CPU.

## Results

| Model | CPU | GPU (MPS) |
|---|---|---|
| IndexTTS-2.5 | 10–13 GB | 175 GB |
| Fun-CosyVoice3 0.5B | 9.2 GB | 6.9 GB |

- The 175 GB for IndexTTS-2.5 is approximate and exceeds physical memory.
- The first long-text GPU run of Fun-CosyVoice3 grew to 26.6 GB and was stopped by a 25 GB watchdog. After two fixes, the GPU peak was 6.9 GB and the process total 15.6 GB.
- FunASR peaked at about 4.4 GB on Chinese speech.

## Limits

This only checked whether memory use was acceptable; audio quality was not compared.
