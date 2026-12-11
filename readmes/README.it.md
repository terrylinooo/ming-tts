# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Genera voce in locale in Claude Code o Codex con Ming 3.0 TTS 0.5B di inclusionAI. Questo skill non ufficiale usa [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Articoli correlati

- Test del modello: [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Cosa fa

- Voci integrate, emozioni, cantonese e sichuanese, e tag come `[Laughter]` e `[Sigh]`.
- Design della voce da una descrizione e clonazione da una registrazione.
- Script batch, take riproducibili e un'anteprima audio `index.html`.
- Verifica opzionale con Whisper e un motore PyTorch ufficiale.

## Installazione

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

Oppure chiedi al tuo agente di installarlo.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

Per un solo progetto, clona in `.claude/skills/ming-tts` o `.agents/skills/ming-tts` dentro il progetto. Riavvia l'agente se lo skill non compare.

Vedi i [requisiti di installazione](../references/hardware.md#setup).

## Uso

Parti da `doctor`. Approva il piano di setup prima che l'agente installi il runtime.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex elenca lo skill anche in `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

Per clonare, fornisci una registrazione che hai il diritto di usare. Vedi i [requisiti dell'audio di riferimento](../references/voices.md#cloning).

### Oppure chiedilo a parole

```
Leggi questa battuta con una voce maschile calma: «Il cancello si apre all'alba.»
Di' «Bentornato, capitano» con Ming e una voce femminile britannica
Clona la mia voce da me.wav e di' «Grazie per aver giocato!»
Dammi 3 versioni della battuta del bottegaio in cantonese, in ogg per Godot
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controlla sistema, GPU, strumenti e runtime installato |
| `setup` | Pianifica o installa il runtime |
| `say` | Usa una voce integrata |
| `design` | Usa una descrizione della voce |
| `clone` | Usa una registrazione di riferimento |
| `codex-rule` | Stampa una regola Codex per l'accesso alla GPU |

## Hardware

Linux x86-64 o Windows tramite WSL2. Usa Vulkan su GPU Intel o AMD, CUDA su NVIDIA, oppure la CPU. Su macOS (Apple Silicon o Intel) usa Metal. Vedi [setup, tempi misurati e file di output](../references/hardware.md) e [accesso alla GPU in Codex](../references/troubleshooting.md#gpu_not_visible).

## Cosa non può fare

Clonare l'emozione in modo affidabile o garantire ogni take. Vedi [errori di lettura testati, preparazione del testo e limiti della verifica](../references/pitfalls.md).

## Licenza

Questo skill è sotto [licenza MIT](../LICENSE). Vedi le [licenze del modello e del runtime](../references/license.md).

## Altro dall'autore

[Articoli sugli strumenti di IA per lo sviluppo di videogiochi in 15 lingue](https://terryl.in/it/blog)
