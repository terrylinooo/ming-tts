# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

inclusionAI の Ming 3.0 TTS 0.5B を使い、Claude Code や Codex からローカルで音声を生成します。この非公式 skill は [audio.cpp](https://github.com/0xShug0/audio.cpp) を使います。

## 関連記事

- モデル実測：[Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## できること

- 内蔵ボイス、感情表現、広東語と四川語、`[Laughter]` や `[Sigh]` などのタグ。
- 説明文からのボイスデザインと、録音からのボイスクローン。
- バッチスクリプト、再現可能なテイク、`index.html` の試聴ページ。
- Whisper による確認（任意）と、公式 PyTorch エンジンの利用（任意）。

## インストール

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

エージェントにインストールを頼むこともできます。

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

特定のプロジェクトだけで使う場合は、プロジェクト内の `.claude/skills/ming-tts` または `.agents/skills/ming-tts` に clone します。skill が表示されなければエージェントを再起動してください。

[セットアップの要件](../references/hardware.md#setup)を参照してください。

## 使い方

まず `doctor` を実行します。セットアップ計画を承認すると、エージェントがランタイムをインストールします。

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex では `/skills` にもこの skill が表示されます。

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

クローンには、使用する権利がある録音を用意してください。[参照音声の要件](../references/voices.md#cloning)を参照してください。

### 自然な言葉で頼む

```
落ち着いた男性の声でこのセリフを読んで：「門は夜明けに開く。」
Ming でイギリス英語の女性の声で「おかえりなさい、艦長」と言って
me.wav から私の声をクローンして「遊んでくれてありがとう！」と言って
店主のセリフを広東語で 3 パターン、Godot 用に ogg で作って
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | システム、GPU、ツール、インストール済みランタイムを確認 |
| `setup` | ランタイムのインストールを計画または実行 |
| `say` | 内蔵ボイスを使用 |
| `design` | 声の説明を使用 |
| `clone` | 参照録音を使用 |
| `codex-rule` | GPU にアクセスするための Codex ルールを出力 |

## ハードウェア

Linux x86-64、または WSL2 経由の Windows。Intel や AMD の GPU では Vulkan、NVIDIA では CUDA、または CPU を使います。macOS（Apple Silicon または Intel）では Metal を使います。[セットアップ、実測時間、出力ファイル](../references/hardware.md)と [Codex での GPU アクセス](../references/troubleshooting.md#gpu_not_visible)を参照してください。

## できないこと

感情を安定してクローンすることや、すべてのテイクの正確さは保証できません。[実測した読み間違い、テキストの前処理、確認の限界](../references/pitfalls.md)を参照してください。

## ライセンス

この skill は [MIT ライセンス](../LICENSE)です。[モデルとランタイムのライセンス](../references/license.md)を参照してください。

## 作者のその他の記事

[ゲーム開発のための AI ツールの記事](https://terryl.in/ja/blog)（15 言語）
