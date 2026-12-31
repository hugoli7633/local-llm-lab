[中文](2027-01-01-minimax-h3-video.md) · **English** · [日本語](2027-01-01-minimax-h3-video.ja.md) · [Home](../README.en.md)

# Local video generation with MiniMax H3, plus two Chinese narration models

Tested: 2027-01-01

## Conclusion

The 8-bit MLX version of MiniMax H3 reliably generates 1536×640 video with sound on the M5 Max. With the community Turbo LoRA, a 5-second shot drops from about 29 minutes to 8–9 minutes, with a memory peak of about 40 GB. A first-frame image works well; changing the camera angle from a reference image does not. The weights carry territorial restrictions, so read the licence before publishing anything.

## Setup

- Weights: [appautomaton/minimax-h3-base-8bit-mlx](https://huggingface.co/appautomaton/minimax-h3-base-8bit-mlx) (103 GiB, SHA256 checked). Runtime: [mlx-h3](https://github.com/appautomaton/mlx-h3) at commit `adee6a3`, MLX 0.32.0
- Adapter: [MiniMax-H3-Turbo-Lora](https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora) v4 step600 EMA
- Main model stopped, one clip at a time, same seed. The shot is an empty dusk scene with a fixed camera, one clip per setup

## Speed and memory

1536×640, 24 fps, 32 kHz stereo. Total time includes loading, decoding and muxing.

| Setup | Length | Total time | Per step | Peak process memory |
|---|---|---|---|---|
| Turbo, 4 steps | 5.17 s | 392 s | 86 s | 40.0 GB |
| Turbo, 6 steps | 5.17 s | 543 s | 84 s | 40.1 GB |
| Turbo, 6 steps + M5 integer path | 5.17 s | 483 s | 73 s | 40.1 GB |
| Turbo, 6 steps | 10.1 s | 1,663 s | 264 s | 55.5 GB |
| Turbo, 6 steps + first frame | 5.17 s | 593 s | 90 s | 42.9 GB |
| Turbo, 6 steps + reference image | 5.17 s | 601 s | 91 s | 42.9 GB |
| Standard, 20 steps | 5.17 s | 1,724 s | 84 s | 36.5 GB |

- 768×320, 2.3 seconds, Turbo 6 steps takes only 51 s and peaks at 29.4 GB.
- Doubling the length makes each step about 3.2 times as slow, so short shots are cheaper.
- All 7 clips decode completely, with no added swapping.

## Picture quality

Judged from stills only; motion and sound were not rated.

- Turbo clips are clean with a stable camera, but darker overall, with less detail in the grass and tower than 20 steps. Object shapes are more regular at 6 steps than at 4.
- First frame: the clip continues from the given image.
- Reference image: the objects keep their look, but the clip did not switch to the requested low night angle. It kept the original angle and faded from dusk to night.
- The native sound is quiet, averaging about -31 to -46 dB.

## Canvas

Sides must be multiples of 32, total pixels at most 768×1344, and length at most about 15 seconds. 1536×640 is 2.4:1; cropping to 1530×640 gives about 2.39:1.

## Licence

The MiniMax H3 Community License excludes the European Union, the United Kingdom, South Korea and the United States, and forbids using or displaying the model or its outputs outside the applicable territory. Public releases must clearly say the content is machine-generated. Commercial products with more than twenty million US dollars in yearly revenue need separate authorisation. This is our reading, not legal advice.

## Chinese narration models

| Model | Voice source | Test audio | Synthesis time | Peak memory |
|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-VoiceDesign | Text description | 9.0 s | 5.9 s | about 7.7 GB |
| Kokoro-82M-v1.1-zh | 100 built-in Chinese voices | 6.9 s | 0.7 s (CPU) | about 2.6 GB |

Both are labelled Apache-2.0 and need no reference recording. One clip each was transcribed with Qwen3-ASR-0.6B, and both came back word for word. Audio quality was not rated. The main model stayed in memory during the test.

## Limitations

- One clip and one seed per setup. People, fast motion and last-frame images were not tested.
- Running H3 alongside the main model was not tested.
- Other Mac engines were not compared. [h3-metal](https://github.com/zuiho-kai/h3-metal) reports faster results on the same machine type; we have not verified this.
