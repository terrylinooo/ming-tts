# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Hasilkan suara secara lokal di Claude Code atau Codex dengan Ming 3.0 TTS 0.5B dari inclusionAI. Skill tidak resmi ini memakai [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Artikel terkait

- Uji model: [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Fitur

- Suara bawaan, emosi, Kanton dan Sichuan, serta tag seperti `[Laughter]` dan `[Sigh]`.
- Desain suara dari deskripsi dan kloning dari rekaman.
- Skrip batch, take yang bisa diulang, dan pratinjau audio `index.html`.
- Verifikasi Whisper opsional dan mesin PyTorch resmi.

## Instalasi

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

Atau minta agen Anda memasangnya.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

Untuk satu proyek saja, clone ke `.claude/skills/ming-tts` atau `.agents/skills/ming-tts` di dalam proyek. Mulai ulang agen jika skill tidak muncul.

Lihat [kebutuhan setup](../references/hardware.md#setup).

## Cara pakai

Mulai dengan `doctor`. Setujui rencana setup sebelum agen memasang runtime.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex juga menampilkan skill ini di `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

Untuk kloning, siapkan rekaman yang boleh Anda gunakan. Lihat [syarat audio referensi](../references/voices.md#cloning).

### Atau cukup katakan

```
Bacakan kalimat ini dengan suara pria yang tenang: "Gerbang dibuka saat fajar."
Ucapkan "Selamat datang kembali, kapten" dengan Ming memakai suara wanita Inggris
Kloning suaraku dari me.wav dan ucapkan "Terima kasih sudah bermain!"
Buatkan 3 versi dialog pemilik toko dalam bahasa Kanton, dalam ogg untuk Godot
```

| Subperintah | Fungsi |
|---|---|
| `doctor` | Memeriksa sistem, GPU, alat, dan runtime terpasang |
| `setup` | Merencanakan atau memasang runtime |
| `say` | Memakai suara bawaan |
| `design` | Memakai deskripsi suara |
| `clone` | Memakai rekaman referensi |
| `codex-rule` | Mencetak aturan Codex untuk akses GPU |

## Perangkat keras

Linux x86-64 atau Windows lewat WSL2. Gunakan Vulkan di GPU Intel atau AMD, CUDA di NVIDIA, atau CPU. Di macOS (Apple Silicon atau Intel), gunakan Metal. Lihat [setup, waktu terukur, dan file keluaran](../references/hardware.md) serta [akses GPU di Codex](../references/troubleshooting.md#gpu_not_visible).

## Yang tidak bisa dilakukan

Mengkloning emosi secara andal atau menjamin setiap take. Lihat [salah baca yang sudah diuji, persiapan teks, dan batas verifikasi](../references/pitfalls.md).

## Lisensi

Skill ini berlisensi [MIT](../LICENSE). Lihat [lisensi model dan runtime](../references/license.md).

## Lainnya dari penulis

[Artikel tentang alat AI untuk pengembangan game dalam 15 bahasa](https://terryl.in/id/blog)
