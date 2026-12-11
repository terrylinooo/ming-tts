# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Claude Code나 Codex에서 inclusionAI의 Ming 3.0 TTS 0.5B로 로컬 음성을 생성합니다. 이 비공식 skill은 [audio.cpp](https://github.com/0xShug0/audio.cpp)를 사용합니다.

## 관련 글

- 모델 실측: [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 기능

- 내장 음성, 감정, 광둥어와 쓰촨어, `[Laughter]`·`[Sigh]` 같은 태그.
- 설명으로 음성을 디자인하고 녹음으로 음성을 복제.
- 일괄 스크립트, 재현 가능한 테이크, `index.html` 오디오 미리보기.
- 선택적 Whisper 검증과 공식 PyTorch 엔진.

## 설치

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

또는 에이전트에게 설치를 요청하세요.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

한 프로젝트에서만 쓰려면 프로젝트 안의 `.claude/skills/ming-tts` 또는 `.agents/skills/ming-tts`에 clone하세요. skill이 보이지 않으면 에이전트를 다시 시작하세요.

[설치 요구 사항](../references/hardware.md#setup)을 참고하세요.

## 사용법

먼저 `doctor`를 실행하세요. 설치 계획을 승인해야 에이전트가 런타임을 설치합니다.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

Codex는 `/skills`에서도 이 skill을 보여 줍니다.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

복제할 때는 사용 권한이 있는 녹음을 준비하세요. [참조 오디오 요구 사항](../references/voices.md#cloning)을 참고하세요.

### 그냥 말로 요청하기

```
차분한 남성 목소리로 이 대사를 읽어 줘: "성문은 새벽에 열린다."
Ming으로 영국식 여성 목소리로 "돌아오신 걸 환영합니다, 함장님"이라고 말해 줘
me.wav로 내 목소리를 복제해서 "플레이해 주셔서 감사합니다!"라고 말해 줘
상점 주인의 대사를 광둥어로 3가지 버전, Godot용 ogg로 만들어 줘
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 시스템, GPU, 도구, 설치된 런타임 점검 |
| `setup` | 런타임 설치 계획 또는 설치 |
| `say` | 내장 음성 사용 |
| `design` | 음성 설명 사용 |
| `clone` | 참조 녹음 사용 |
| `codex-rule` | GPU 접근용 Codex 규칙 출력 |

## 하드웨어

Linux x86-64 또는 WSL2를 통한 Windows. Intel이나 AMD GPU는 Vulkan, NVIDIA는 CUDA를 쓰거나 CPU를 사용하세요. macOS(Apple Silicon 또는 Intel)에서는 Metal을 사용하세요. [설치, 실측 시간, 출력 파일](../references/hardware.md)과 [Codex에서 GPU 접근](../references/troubleshooting.md#gpu_not_visible)을 참고하세요.

## 할 수 없는 것

감정을 안정적으로 복제하거나 모든 테이크를 보장하지는 못합니다. [실측한 오독, 텍스트 준비, 검증의 한계](../references/pitfalls.md)를 참고하세요.

## 라이선스

이 skill은 [MIT 라이선스](../LICENSE)입니다. [모델과 런타임 라이선스](../references/license.md)를 참고하세요.

## 작성자의 다른 글

[게임 개발을 위한 AI 도구 글, 15개 언어](https://terryl.in/ko/blog)
