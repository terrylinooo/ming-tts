# ming-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

Generate speech locally in Claude Code or Codex with inclusionAI's Ming 3.0 TTS 0.5B. This unofficial skill uses [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Hands-on tests

- Hands-on test: [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## What it does

- Built-in voices, emotions, Cantonese and Sichuanese, and tags such as `[Laughter]` and `[Sigh]`.
- Voice design from a description and cloning from a recording.
- Batch scripts, repeatable takes and an `index.html` audio preview.
- Optional Whisper verification and an official PyTorch engine.

## Install

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

Or tell your agent to install it.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

For a project install, clone into `.claude/skills/ming-tts` or `.agents/skills/ming-tts` inside the project. Restart the agent if the skill is missing.

See [setup requirements](references/hardware.md#setup).

## Use

Start with `doctor`. Approve the setup plan before the agent installs the runtime.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex also lists the skill under `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

For cloning, provide a recording you have the right to use. See [reference audio requirements](references/voices.md#cloning).

### Or just say it

```
Read this line in a calm male voice: "The gate opens at dawn."
Say "Welcome back, captain" with Ming in a British female voice
Clone my voice from me.wav and say "Thanks for playing!"
Give me 3 versions of the shopkeeper's line in Cantonese, as ogg for Godot
```

| Subcommand | What it does |
|---|---|
| `doctor` | Checks the system, GPU, tools and installed runtime |
| `setup` | Plans or installs the runtime |
| `say` | Uses a built-in voice |
| `design` | Uses a voice description |
| `clone` | Uses a reference recording |
| `codex-rule` | Prints a Codex rule for GPU access |

## Hardware

Linux x86-64 or Windows via WSL2. Use Vulkan on Intel or AMD GPUs, CUDA on NVIDIA, or CPU. On macOS (Apple Silicon or Intel), use Metal. See [setup, measured timings and output files](references/hardware.md) and [GPU access in Codex](references/troubleshooting.md#gpu_not_visible).

## What it cannot do

Clone with reliable emotion or guarantee every take. See [tested misreads, text preparation and verification limits](references/pitfalls.md).

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

This skill is [MIT licensed](LICENSE). See [model and runtime licenses](references/license.md).

## More from the author

[Articles on AI tools for game development in 15 languages](https://terryl.in/en/blog)
