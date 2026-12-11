# Voices and inputs

- **`say`.** Chinese uses the default voice. English options for `--speaker` are `US_Emma`, `US_James`, `UK_George` and `UK_Charlotte`.
- **`--emotion`.** happy (高兴), sad (悲伤), angry (愤怒), afraid (恐惧), disgusted (厌恶), surprised (惊讶), neutral (中性). English and Traditional Chinese names are accepted.
- **`--dialect`.** `cantonese` uses colloquial wording (一起 → 一齊). `chuanyu` selects Sichuanese.
- **`design --voice`.** A Chinese or English sentence can specify age, gender, timbre, pace, mood or setting. Examples: `an old shopkeeper, warm and slow`, `中年男性，低沉沙哑，说话慢条斯理，像深夜酒吧的老板`. Use `clone` for a reference recording.
- **Tags.** The model supports 14 non-verbal tags.
- **Advanced audio.cpp options.** Pass request options for controls such as speech rate, pitch and volume with `--extra "--request-option key=value"`. Use `--backend vulkan|cuda|cpu` to select a build. By default, generation picks the first installed build in CUDA, Vulkan, CPU order.

## Cloning

`clone` requires `--ref`. Use a clean recording of one speaker, 3–10 seconds (about 6 works well), with minimal silence and no music or background noise. WAV is preferred. The script also converts MP3 and M4A to mono WAV. An optional exact transcript (`--ref-text`) lets the model use acoustic features from the reference.

## Text and jobs

- Supply text with `--text`, `--text-file` or `--jobs`. Supported `--lang` values are `zh`, `en`, `ja`, `ko`, `de`, `fr` and `es`. Detection recognizes Chinese, Japanese and Korean and otherwise uses English. Set `--lang de|fr|es` for German, French or Spanish.
- Jobs are a JSON array such as `[{"id": "a-01", "text": "Welcome back.", "lang": "en", "speaker": "US_Emma"}]`. Only `text` is required. Flags provide defaults. Set `speaker`, `emotion`, `dialect` or, for `design`, `voice` per job. audio.cpp loads the model once per take for lines with identical settings.

## Engine

audio.cpp is the default (`--engine audiocpp`). Use `--engine python [--device xpu|cuda|cpu]` for the official release with `say` or `clone`, including `--emotion`. Device selection defaults to automatic. Voice design, named speakers and dialects require audio.cpp.
