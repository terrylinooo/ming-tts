# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Tạo giọng nói ngay trên máy trong Claude Code hoặc Codex với Ming 3.0 TTS 0.5B của inclusionAI. Skill không chính thức này dùng [audio.cpp](https://github.com/0xShug0/audio.cpp).

## Bài viết liên quan

- Thử nghiệm mô hình: [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Tính năng

- Giọng có sẵn, cảm xúc, tiếng Quảng Đông và tiếng Tứ Xuyên, cùng các thẻ như `[Laughter]` và `[Sigh]`.
- Thiết kế giọng từ mô tả và nhân bản giọng từ bản ghi âm.
- Script hàng loạt, bản thu tái tạo được và trang nghe thử `index.html`.
- Kiểm tra bằng Whisper (tùy chọn) và engine PyTorch chính thức.

## Cài đặt

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

Hoặc nhờ agent cài đặt.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

Nếu chỉ dùng cho một dự án, clone vào `.claude/skills/ming-tts` hoặc `.agents/skills/ming-tts` trong dự án. Khởi động lại agent nếu không thấy skill.

Xem [yêu cầu cài đặt](../references/hardware.md#setup).

## Cách dùng

Bắt đầu với `doctor`. Duyệt kế hoạch cài đặt trước khi agent cài runtime.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex cũng liệt kê skill trong `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

Để nhân bản giọng, hãy dùng bản ghi âm bạn có quyền sử dụng. Xem [yêu cầu với âm thanh tham chiếu](../references/voices.md#cloning).

### Hoặc chỉ cần nói

```
Đọc câu này bằng giọng nam điềm tĩnh: "Cổng thành mở lúc bình minh."
Nói "Chào mừng trở lại, thuyền trưởng" bằng Ming với giọng nữ Anh
Nhân bản giọng tôi từ me.wav và nói "Cảm ơn bạn đã chơi!"
Cho tôi 3 phiên bản câu thoại của chủ tiệm bằng tiếng Quảng Đông, xuất ogg cho Godot
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra hệ thống, GPU, công cụ và runtime đã cài |
| `setup` | Lập kế hoạch hoặc cài đặt runtime |
| `say` | Dùng giọng có sẵn |
| `design` | Dùng mô tả giọng |
| `clone` | Dùng bản ghi âm tham chiếu |
| `codex-rule` | In ra quy tắc Codex để truy cập GPU |

## Phần cứng

Linux x86-64 hoặc Windows qua WSL2. Dùng Vulkan cho GPU Intel hoặc AMD, CUDA cho NVIDIA, hoặc CPU. Trên macOS (Apple Silicon hoặc Intel), dùng Metal. Xem [cài đặt, thời gian đo thực tế và tệp đầu ra](../references/hardware.md) và [truy cập GPU trong Codex](../references/troubleshooting.md#gpu_not_visible).

## Những gì không làm được

Nhân bản cảm xúc một cách ổn định hoặc bảo đảm mọi bản thu. Xem [lỗi đọc sai đã kiểm tra, chuẩn bị văn bản và giới hạn của việc kiểm tra](../references/pitfalls.md).

## Giấy phép

Skill này dùng [giấy phép MIT](../LICENSE). Xem [giấy phép của mô hình và runtime](../references/license.md).

## Thêm từ tác giả

[Bài viết về công cụ AI cho phát triển game bằng 15 ngôn ngữ](https://terryl.in/vi/blog)
