# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Erzeuge Sprache lokal in Claude Code oder Codex mit Ming 3.0 TTS 0.5B von inclusionAI. Dieser inoffizielle Skill nutzt [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Verwandte Artikel

- Praxistest: [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Funktionen

- Eingebaute Stimmen, Emotionen, Kantonesisch und Sichuanisch sowie Tags wie `[Laughter]` und `[Sigh]`.
- Stimmdesign aus einer Beschreibung und Klonen aus einer Aufnahme.
- Batch-Skripte, reproduzierbare Takes und eine `index.html`-Audiovorschau.
- Optionale Prüfung mit Whisper und eine offizielle PyTorch-Engine.

## Installation

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

Oder bitte deinen Agenten, ihn zu installieren.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

Für ein einzelnes Projekt klonst du nach `.claude/skills/ming-tts` oder `.agents/skills/ming-tts` im Projekt. Starte den Agenten neu, wenn der Skill fehlt.

Siehe [Setup-Anforderungen](../references/hardware.md#setup).

## Verwendung

Starte mit `doctor`. Gib den Setup-Plan frei, bevor der Agent die Runtime installiert.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex listet den Skill auch unter `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

Zum Klonen brauchst du eine Aufnahme, die du nutzen darfst. Siehe [Anforderungen an das Referenzaudio](../references/voices.md#cloning).

### Oder einfach sagen

```
Lies diesen Satz mit einer ruhigen Männerstimme: „Das Tor öffnet sich im Morgengrauen.“
Sag „Willkommen zurück, Captain“ mit Ming und einer britischen Frauenstimme
Klone meine Stimme aus me.wav und sag „Danke fürs Spielen!“
Gib mir 3 Versionen der Händlerzeile auf Kantonesisch, als ogg für Godot
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft System, GPU, Tools und installierte Runtime |
| `setup` | Plant oder installiert die Runtime |
| `say` | Nutzt eine eingebaute Stimme |
| `design` | Nutzt eine Stimmbeschreibung |
| `clone` | Nutzt eine Referenzaufnahme |
| `codex-rule` | Gibt eine Codex-Regel für den GPU-Zugriff aus |

## Hardware

Linux x86-64 oder Windows über WSL2. Nutze Vulkan auf Intel- oder AMD-GPUs, CUDA auf NVIDIA oder die CPU. Unter macOS (Apple Silicon oder Intel) nutze Metal. Siehe [Setup, gemessene Zeiten und Ausgabedateien](../references/hardware.md) und [GPU-Zugriff in Codex](../references/troubleshooting.md#gpu_not_visible).

## Was es nicht kann

Emotionen zuverlässig klonen oder jeden Take garantieren. Siehe [getestete Lesefehler, Textvorbereitung und Grenzen der Prüfung](../references/pitfalls.md).

## Lizenz

Dieser Skill steht unter der [MIT-Lizenz](../LICENSE). Siehe [Lizenzen von Modell und Runtime](../references/license.md).

## Mehr vom Autor

[Artikel über KI-Tools für die Spieleentwicklung in 15 Sprachen](https://terryl.in/de/blog)
