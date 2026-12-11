# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

在 Claude Code 或 Codex 中用 inclusionAI 的 Ming 3.0 TTS 0.5B 在本地生成语音。这个非官方 skill 使用 [audio.cpp](https://github.com/0xShug0/audio.cpp)。

## 相关文章

- 模型实测：[Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning)
- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)
- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)

## 相关 repo

| Repo | 模型 | 实测文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

## 功能

- 内置音色、情绪、粤语和四川话，以及 `[Laughter]`、`[Sigh]` 这类标签。
- 用文字描述设计音色，也能从录音克隆声音。
- 批量脚本、可复现的版本，以及 `index.html` 音频试听页。
- 可选用 Whisper 校验，也可改用官方 PyTorch 引擎。

## 安装

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

或者让你的 agent 来安装。

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

只给单个项目用的话，clone 到项目里的 `.claude/skills/ming-tts` 或 `.agents/skills/ming-tts`。找不到 skill 就重启 agent。

参见[安装要求](../references/hardware.md#setup)。

## 使用方法

先运行 `doctor`。看过安装计划并同意后，agent 才会安装运行环境。

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex 也会在 `/skills` 中列出这个 skill。

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

克隆声音时，请提供你有权使用的录音。参见[参考音频的要求](../references/voices.md#cloning)。

### 或者直接说

```
用沉稳的男声读这句：“城门在黎明时打开。”
用 Ming 以英国女声说“欢迎回来，舰长”
用 me.wav 克隆我的声音，说“感谢游玩！”
商店老板的台词用粤语给我 3 个版本，输出 Godot 用的 ogg
```

| 子命令 | 作用 |
|---|---|
| `doctor` | 检查系统、GPU、工具和已安装的运行环境 |
| `setup` | 规划或安装运行环境 |
| `say` | 使用内置音色 |
| `design` | 使用音色描述 |
| `clone` | 使用参考录音 |
| `codex-rule` | 输出让 Codex 访问 GPU 的规则 |

## 硬件

Linux x86-64，或通过 WSL2 在 Windows 上使用。Intel 或 AMD 显卡用 Vulkan，NVIDIA 用 CUDA，也可以用 CPU。macOS（Apple Silicon 或 Intel）用 Metal。参见[安装、实测耗时和输出文件](../references/hardware.md)以及[在 Codex 中访问 GPU](../references/troubleshooting.md#gpu_not_visible)。

## 做不到的事

无法稳定克隆情绪，也不保证每个版本都正确。参见[实测读错的字、文本预处理和校验的局限](../references/pitfalls.md)。

## 许可证

本 skill 采用 [MIT 许可证](../LICENSE)。参见[模型与运行环境的许可证](../references/license.md)。

## 作者的其他文章

[用 15 种语言撰写的游戏开发 AI 工具文章](https://terryl.in/zh-cn/blog)
