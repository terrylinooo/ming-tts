# ming-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

在 Claude Code 或 Codex 裡用 inclusionAI 的 Ming 3.0 TTS 0.5B 在本機產生語音。這個非官方 skill 使用 [audio.cpp](https://github.com/0xShug0/audio.cpp)。

## 相關文章

- 模型實測：[Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 功能

- 內建聲音、情緒、粵語和四川話，以及 `[Laughter]`、`[Sigh]` 這類標籤。
- 用文字描述設計聲音，也能從錄音複製聲音。
- 批次腳本、可重現的版本，以及 `index.html` 音訊試聽頁。
- 可選用 Whisper 檢查，也可改用官方 PyTorch 引擎。

## 安裝

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

或請你的 agent 安裝。

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

只給單一專案用的話，clone 到專案裡的 `.claude/skills/ming-tts` 或 `.agents/skills/ming-tts`。找不到 skill 就重新啟動 agent。

詳見[安裝需求](../references/hardware.md#setup)。

## 使用方式

先跑 `doctor`。看過安裝計畫並同意後，agent 才會安裝執行環境。

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex 也會在 `/skills` 裡列出這個 skill。

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

複製聲音時，請提供你有權使用的錄音。詳見[參考音訊的要求](../references/voices.md#cloning)。

### 或直接用說的

```
用沉穩的男聲唸這句：「城門在黎明時打開。」
用 Ming 以英國女聲說「歡迎回來，艦長」
用 me.wav 複製我的聲音，說「感謝遊玩！」
商店老闆的台詞用粵語給我 3 個版本，輸出 Godot 用的 ogg
```

| 子指令 | 用途 |
|---|---|
| `doctor` | 檢查系統、GPU、工具和已安裝的執行環境 |
| `setup` | 規劃或安裝執行環境 |
| `say` | 使用內建聲音 |
| `design` | 使用聲音描述 |
| `clone` | 使用參考錄音 |
| `codex-rule` | 印出讓 Codex 存取 GPU 的規則 |

## 硬體

Linux x86-64，或透過 WSL2 在 Windows 上使用。Intel 或 AMD 顯示晶片用 Vulkan，NVIDIA 用 CUDA，也可以用 CPU。macOS（Apple Silicon 或 Intel）用 Metal。詳見[安裝、實測耗時和輸出檔案](../references/hardware.md)以及[在 Codex 裡存取 GPU](../references/troubleshooting.md#gpu_not_visible)。

## 做不到的事

無法穩定複製情緒，也不保證每個版本都正確。詳見[實測唸錯的字、文字前處理和檢查的限制](../references/pitfalls.md)。

## 授權

這個 skill 採用 [MIT 授權](../LICENSE)。詳見[模型與執行環境的授權](../references/license.md)。

## 作者的其他文章

[用 15 種語言寫的遊戲開發 AI 工具文章](https://terryl.in/zh-tw/blog)
