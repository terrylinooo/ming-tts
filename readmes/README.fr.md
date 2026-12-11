# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Français** · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Générez de la parole en local dans Claude Code ou Codex avec Ming 3.0 TTS 0.5B d'inclusionAI. Ce skill non officiel utilise [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Articles liés

- Test du modèle: [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning)
- Comparatif des voix intégrées TTS: [Synthèse vocale gratuite : les voix intégrées de 12 modèles](https://terryl.in/fr/blog/open-source-tts-builtin-voices)
- Comparatif du clonage vocal: [Clonage de voix en local avec 11 modèles open source gratuits](https://terryl.in/fr/blog/open-source-tts-voice-cloning)

## Dépôts liés

| Dépôt | Modèle | Article de test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [J’ai testé le clonage de voix gratuit de VoxCPM2 en franglais](https://terryl.in/fr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Voix IA gratuite pour vos jeux : Kokoro TTS, open source](https://terryl.in/fr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS à l’essai : le clonage de voix en français](https://terryl.in/fr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 : clonage de voix sans GPU dédié](https://terryl.in/fr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 : clonage de voix IA gratuit, même sur CPU](https://terryl.in/fr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS : clonage de voix, ~8 s/phrase sur GPU Intel](https://terryl.in/fr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS testé : clonage de voix IA gratuit sur CPU](https://terryl.in/fr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS à l’essai : le clonage de voix](https://terryl.in/fr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonage vocal avec IndexTTS 2.5 : usage commercial gratuit](https://terryl.in/fr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonage de voix OmniVoice : 646 langues, TTS non commercial](https://terryl.in/fr/blog/omnivoice-voice-cloning) |

## Fonctionnalités

- Voix intégrées, émotions, cantonais et sichuanais, et balises comme `[Laughter]` et `[Sigh]`.
- Conception de voix à partir d'une description et clonage à partir d'un enregistrement.
- Scripts par lots, prises reproductibles et aperçu audio `index.html`.
- Vérification optionnelle avec Whisper et moteur PyTorch officiel.

## Installation

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

Ou demandez à votre agent de l'installer.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

Pour un seul projet, clonez dans `.claude/skills/ming-tts` ou `.agents/skills/ming-tts` à l'intérieur du projet. Redémarrez l'agent si le skill n'apparaît pas.

Voir les [prérequis d'installation](../references/hardware.md#setup).

## Utilisation

Commencez par `doctor`. Validez le plan d'installation avant que l'agent installe le runtime.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex liste aussi le skill dans `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

Pour le clonage, fournissez un enregistrement que vous avez le droit d'utiliser. Voir les [exigences pour l'audio de référence](../references/voices.md#cloning).

### Ou demandez simplement

```
Lis cette réplique avec une voix d'homme calme : « La porte s'ouvre à l'aube. »
Dis « Bon retour, capitaine » avec Ming et une voix féminine britannique
Clone ma voix à partir de me.wav et dis « Merci d'avoir joué ! »
Donne-moi 3 versions de la réplique du marchand en cantonais, en ogg pour Godot
```

| Sous-commande | Rôle |
|---|---|
| `doctor` | Vérifie le système, le GPU, les outils et le runtime installé |
| `setup` | Planifie ou installe le runtime |
| `say` | Utilise une voix intégrée |
| `design` | Utilise une description de voix |
| `clone` | Utilise un enregistrement de référence |
| `codex-rule` | Affiche une règle Codex pour l'accès au GPU |

## Matériel

Linux x86-64 ou Windows via WSL2. Utilisez Vulkan sur GPU Intel ou AMD, CUDA sur NVIDIA, ou le CPU. Sous macOS (Apple Silicon ou Intel), utilisez Metal. Voir [installation, temps mesurés et fichiers de sortie](../references/hardware.md) et [accès au GPU dans Codex](../references/troubleshooting.md#gpu_not_visible).

## Limites

Cloner l'émotion de façon fiable ou garantir chaque prise. Voir [erreurs de lecture constatées, préparation du texte et limites de la vérification](../references/pitfalls.md).

## Licence

Ce skill est sous [licence MIT](../LICENSE). Voir les [licences du modèle et du runtime](../references/license.md).

## Du même auteur

[Articles sur les outils d'IA pour le développement de jeux, en 15 langues](https://terryl.in/fr/blog)
