# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Локальный синтез речи в Claude Code или Codex с Ming 3.0 TTS 0.5B от inclusionAI. Этот неофициальный skill использует [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Статьи по теме

- Тест модели: [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Возможности

- Встроенные голоса, эмоции, кантонский и сычуаньский, а также теги вроде `[Laughter]` и `[Sigh]`.
- Дизайн голоса по описанию и клонирование по записи.
- Пакетные скрипты, воспроизводимые дубли и аудиопревью `index.html`.
- Необязательная проверка через Whisper и официальный движок PyTorch.

## Установка

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

Или попросите агента установить его.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

Для одного проекта клонируйте в `.claude/skills/ming-tts` или `.agents/skills/ming-tts` внутри проекта. Если skill не появился, перезапустите агента.

См. [требования к установке](../references/hardware.md#setup).

## Использование

Начните с `doctor`. Одобрите план установки, прежде чем агент установит среду выполнения.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex также показывает skill в `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

Для клонирования нужна запись, которую вы вправе использовать. См. [требования к референсному аудио](../references/voices.md#cloning).

### Или просто попросите

```
Прочитай эту реплику спокойным мужским голосом: «Ворота открываются на рассвете.»
Скажи «С возвращением, капитан» с Ming британским женским голосом
Клонируй мой голос из me.wav и скажи «Спасибо за игру!»
Сделай 3 варианта реплики торговца на кантонском, в ogg для Godot
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Проверяет систему, GPU, инструменты и установленную среду |
| `setup` | Планирует или устанавливает среду выполнения |
| `say` | Использует встроенный голос |
| `design` | Использует описание голоса |
| `clone` | Использует референсную запись |
| `codex-rule` | Выводит правило Codex для доступа к GPU |

## Оборудование

Linux x86-64 или Windows через WSL2. Vulkan на GPU Intel или AMD, CUDA на NVIDIA, либо CPU. На macOS (Apple Silicon или Intel) используйте Metal. См. [установку, замеры времени и выходные файлы](../references/hardware.md) и [доступ к GPU в Codex](../references/troubleshooting.md#gpu_not_visible).

## Ограничения

Надёжно клонировать эмоции или гарантировать каждый дубль. См. [проверенные ошибки чтения, подготовку текста и ограничения проверки](../references/pitfalls.md).

## Лицензия

Этот skill распространяется по [лицензии MIT](../LICENSE). См. [лицензии модели и среды выполнения](../references/license.md).

## Другие статьи автора

[Статьи об ИИ-инструментах для разработки игр на 15 языках](https://terryl.in/ru/blog)
