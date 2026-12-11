# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Genera voz en local en Claude Code o Codex con Ming 3.0 TTS 0.5B de inclusionAI. Este skill no oficial usa [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Artículos relacionados

- Prueba del modelo: [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Qué hace

- Voces integradas, emociones, cantonés y sichuanés, y etiquetas como `[Laughter]` y `[Sigh]`.
- Diseño de voz a partir de una descripción y clonación a partir de una grabación.
- Scripts por lotes, tomas reproducibles y una vista previa de audio `index.html`.
- Verificación opcional con Whisper y un motor oficial de PyTorch.

## Instalación

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

O pídele a tu agente que lo instale.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

Para un solo proyecto, clona en `.claude/skills/ming-tts` o `.agents/skills/ming-tts` dentro del proyecto. Reinicia el agente si el skill no aparece.

Consulta los [requisitos de instalación](../references/hardware.md#setup).

## Uso

Empieza con `doctor`. Aprueba el plan de instalación antes de que el agente instale el runtime.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex también muestra el skill en `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

Para clonar, aporta una grabación que tengas derecho a usar. Consulta los [requisitos del audio de referencia](../references/voices.md#cloning).

### O simplemente pídelo

```
Lee esta frase con una voz masculina tranquila: «La puerta se abre al amanecer.»
Di «Bienvenido de nuevo, capitán» con Ming y una voz femenina británica
Clona mi voz de me.wav y di «¡Gracias por jugar!»
Dame 3 versiones de la frase del tendero en cantonés, en ogg para Godot
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa el sistema, la GPU, las herramientas y el runtime instalado |
| `setup` | Planifica o instala el runtime |
| `say` | Usa una voz integrada |
| `design` | Usa una descripción de voz |
| `clone` | Usa una grabación de referencia |
| `codex-rule` | Muestra una regla de Codex para acceder a la GPU |

## Hardware

Linux x86-64 o Windows con WSL2. Usa Vulkan en GPU Intel o AMD, CUDA en NVIDIA, o la CPU. En macOS (Apple Silicon o Intel), usa Metal. Consulta [instalación, tiempos medidos y archivos de salida](../references/hardware.md) y [acceso a la GPU en Codex](../references/troubleshooting.md#gpu_not_visible).

## Qué no puede hacer

Clonar la emoción de forma fiable ni garantizar cada toma. Consulta [errores de lectura comprobados, preparación del texto y límites de la verificación](../references/pitfalls.md).

## Licencia

Este skill tiene [licencia MIT](../LICENSE). Consulta las [licencias del modelo y del runtime](../references/license.md).

## Más del autor

[Artículos sobre herramientas de IA para desarrollo de videojuegos en 15 idiomas](https://terryl.in/es/blog)
