# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

inclusionAI'nin Ming 3.0 TTS 0.5B modeliyle Claude Code veya Codex içinde yerelde konuşma üretin. Bu resmî olmayan skill [audio.cpp](https://github.com/0xShug0/audio.cpp) kullanır.

## İlgili yazılar

- Model testi: [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning)
- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Neler yapar

- Hazır sesler, duygular, Kantonca ve Siçuan lehçesi, `[Laughter]` ve `[Sigh]` gibi etiketler.
- Bir tariften ses tasarımı ve bir kayıttan ses klonlama.
- Toplu betikler, tekrarlanabilir çekimler ve `index.html` ses önizlemesi.
- İsteğe bağlı Whisper doğrulaması ve resmî PyTorch motoru.

## Kurulum

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

Ya da ajanınızdan kurmasını isteyin.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

Tek bir proje için projenin içindeki `.claude/skills/ming-tts` veya `.agents/skills/ming-tts` klasörüne clone edin. Skill görünmüyorsa ajanı yeniden başlatın.

[Kurulum gereksinimlerine](../references/hardware.md#setup) bakın.

## Kullanım

`doctor` ile başlayın. Ajan çalışma ortamını kurmadan önce kurulum planını onaylayın.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex de skill'i `/skills` altında listeler.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

Klonlama için kullanma hakkına sahip olduğunuz bir kayıt verin. [Referans ses gereksinimlerine](../references/voices.md#cloning) bakın.

### Ya da sadece söyleyin

```
Bu repliği sakin bir erkek sesiyle oku: "Kapı şafakta açılır."
Ming ile İngiliz aksanlı bir kadın sesiyle "Tekrar hoş geldin, kaptan" de
me.wav'dan sesimi klonla ve "Oynadığın için teşekkürler!" de
Dükkâncının repliğinden Kantonca 3 versiyon ver, Godot için ogg olarak
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Sistemi, GPU'yu, araçları ve kurulu çalışma ortamını kontrol eder |
| `setup` | Çalışma ortamını planlar veya kurar |
| `say` | Hazır bir ses kullanır |
| `design` | Bir ses tarifi kullanır |
| `clone` | Bir referans kaydı kullanır |
| `codex-rule` | GPU erişimi için bir Codex kuralı yazdırır |

## Donanım

Linux x86-64 veya WSL2 ile Windows. Intel ya da AMD GPU'larda Vulkan, NVIDIA'da CUDA veya CPU kullanın. macOS'ta (Apple Silicon veya Intel) Metal kullanın. [Kurulum, ölçülen süreler ve çıktı dosyaları](../references/hardware.md) ile [Codex'te GPU erişimi](../references/troubleshooting.md#gpu_not_visible) sayfalarına bakın.

## Neler yapamaz

Duyguyu güvenilir biçimde klonlamak veya her çekimi garanti etmek. [Test edilen okuma hataları, metin hazırlığı ve doğrulama sınırları](../references/pitfalls.md) sayfasına bakın.

## Lisans

Bu skill [MIT lisanslıdır](../LICENSE). [Model ve çalışma ortamı lisanslarına](../references/license.md) bakın.

## Yazarın diğer yazıları

[Oyun geliştirme için yapay zekâ araçları üzerine yazılar, 15 dilde](https://terryl.in/tr/blog)
