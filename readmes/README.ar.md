# ming-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

ولّد الكلام محليًا في Claude Code أو Codex باستخدام Ming 3.0 TTS 0.5B من inclusionAI. يستخدم هذا الـ skill غير الرسمي [audio.cpp](https://github.com/0xShug0/audio.cpp).

## مقالات ذات صلة

- تجربة النموذج: [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) ⭐ | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## ما الذي يفعله

- أصوات مدمجة ومشاعر والكانتونية ولهجة سيتشوان، ووسوم مثل `[Laughter]` و`[Sigh]`.
- تصميم صوت من وصف واستنساخ صوت من تسجيل.
- نصوص دفعية ونسخ قابلة للتكرار ومعاينة صوتية في `index.html`.
- تحقق اختياري عبر Whisper ومحرك PyTorch رسمي.

## التثبيت

Claude Code

```
git clone https://github.com/terrylinooo/ming-tts ~/.claude/skills/ming-tts
```

Codex

```
git clone https://github.com/terrylinooo/ming-tts ~/.agents/skills/ming-tts
```

أو اطلب من الوكيل تثبيته.

```
Install this skill: https://github.com/terrylinooo/ming-tts
```

لمشروع واحد فقط، انسخ المستودع إلى `.claude/skills/ming-tts` أو `.agents/skills/ming-tts` داخل المشروع. أعد تشغيل الوكيل إذا لم يظهر الـ skill.

راجع [متطلبات الإعداد](../references/hardware.md#setup).

## الاستخدام

ابدأ بـ `doctor`. وافق على خطة الإعداد قبل أن يثبّت الوكيل بيئة التشغيل.

Claude Code

```
/ming-tts doctor
/ming-tts setup
/ming-tts say Welcome to the lunar base. (voice US_Emma)
/ming-tts say 我們的遊戲終於上架了！ happy
/ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
/ming-tts clone Our game launches next week.
```

يعرض Codex الـ skill أيضًا ضمن `/skills`.

```
$ming-tts doctor
$ming-tts setup
$ming-tts say Welcome to the lunar base. (voice US_Emma)
$ming-tts design middle-aged man, deep and husky, speaks slowly | Welcome. What can I get you?
$ming-tts clone Our game launches next week.
```

للاستنساخ، قدّم تسجيلًا يحق لك استخدامه. راجع [متطلبات الصوت المرجعي](../references/voices.md#cloning).

### أو اطلب ذلك بكلماتك

```
اقرأ هذه الجملة بصوت رجل هادئ: "تُفتح البوابة عند الفجر."
قل "مرحبًا بعودتك أيها القبطان" باستخدام Ming بصوت امرأة بريطانية
استنسخ صوتي من me.wav وقل "شكرًا على اللعب!"
أعطني 3 نسخ من جملة صاحب المتجر بالكانتونية، بصيغة ogg لـ Godot
```

| الأمر الفرعي | الوظيفة |
|---|---|
| `doctor` | يفحص النظام وGPU والأدوات وبيئة التشغيل المثبتة |
| `setup` | يخطط لبيئة التشغيل أو يثبّتها |
| `say` | يستخدم صوتًا مدمجًا |
| `design` | يستخدم وصفًا للصوت |
| `clone` | يستخدم تسجيلًا مرجعيًا |
| `codex-rule` | يطبع قاعدة Codex للوصول إلى GPU |

## العتاد

Linux x86-64 أو Windows عبر WSL2. استخدم Vulkan على بطاقات Intel أو AMD، وCUDA على NVIDIA، أو المعالج المركزي. على macOS (Apple Silicon أو Intel) استخدم Metal. راجع [الإعداد والأزمنة المقاسة وملفات الإخراج](../references/hardware.md) و[الوصول إلى GPU في Codex](../references/troubleshooting.md#gpu_not_visible).

## ما لا يستطيع فعله

استنساخ المشاعر بشكل موثوق أو ضمان كل نسخة. راجع [أخطاء القراءة المختبرة وتحضير النص وحدود التحقق](../references/pitfalls.md).

## الترخيص

هذا الـ skill مرخص بـ [رخصة MIT](../LICENSE). راجع [تراخيص النموذج وبيئة التشغيل](../references/license.md).

## المزيد من المؤلف

[مقالات عن أدوات الذكاء الاصطناعي لتطوير الألعاب بـ 15 لغة](https://terryl.in/ar/blog)
