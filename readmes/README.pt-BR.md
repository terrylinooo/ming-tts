# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Gere fala localmente no Claude Code ou no Codex com o Ming 3.0 TTS 0.5B da inclusionAI. Este skill não oficial usa [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Artigos relacionados

- Teste do modelo: [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## O que faz

- Vozes integradas, emoções, cantonês e sichuanês, e tags como `[Laughter]` e `[Sigh]`.
- Design de voz a partir de uma descrição e clonagem a partir de uma gravação.
- Scripts em lote, tomadas reproduzíveis e uma prévia de áudio em `index.html`.
- Verificação opcional com Whisper e um motor oficial em PyTorch.

## Instalação

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

Ou peça ao seu agente para instalar.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

Para um único projeto, clone em `.claude/skills/ming-tts` ou `.agents/skills/ming-tts` dentro do projeto. Reinicie o agente se o skill não aparecer.

Veja os [requisitos de instalação](../references/hardware.md#setup).

## Uso

Comece com `doctor`. Aprove o plano de instalação antes de o agente instalar o runtime.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

O Codex também lista o skill em `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

Para clonar, forneça uma gravação que você tem direito de usar. Veja os [requisitos do áudio de referência](../references/voices.md#cloning).

### Ou simplesmente peça

```
Leia esta fala com uma voz masculina calma: "O portão abre ao amanhecer."
Diga "Bem-vindo de volta, capitão" com o Ming em uma voz feminina britânica
Clone minha voz a partir de me.wav e diga "Obrigado por jogar!"
Me dê 3 versões da fala do lojista em cantonês, em ogg para o Godot
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica sistema, GPU, ferramentas e runtime instalado |
| `setup` | Planeja ou instala o runtime |
| `say` | Usa uma voz integrada |
| `design` | Usa uma descrição de voz |
| `clone` | Usa uma gravação de referência |
| `codex-rule` | Mostra uma regra do Codex para acesso à GPU |

## Hardware

Linux x86-64 ou Windows via WSL2. Use Vulkan em GPUs Intel ou AMD, CUDA em NVIDIA, ou a CPU. No macOS (Apple Silicon ou Intel), use Metal. Veja [instalação, tempos medidos e arquivos de saída](../references/hardware.md) e [acesso à GPU no Codex](../references/troubleshooting.md#gpu_not_visible).

## O que não faz

Clonar emoção de forma confiável ou garantir todas as tomadas. Veja [erros de leitura testados, preparo do texto e limites da verificação](../references/pitfalls.md).

## Licença

Este skill tem [licença MIT](../LICENSE). Veja as [licenças do modelo e do runtime](../references/license.md).

## Mais do autor

[Artigos sobre ferramentas de IA para desenvolvimento de jogos em 15 idiomas](https://terryl.in/pt/blog)
