# Text and verification pitfalls

- **Simplified Chinese.** The script converts Chinese text and voice descriptions with OpenCC. In 20 mixed Chinese-English clone lines, 1 was correct with Traditional text and 15 with Simplified. `--keep-traditional` disables conversion.
- **Misreads.** Both built-in and cloned voices often read 帶著 as 帶住. CLI can become CRI, CI, CLA or Sierra across languages. “Cold start” and “Claude” can also drift. Respell or generate more takes.
- **Numbers and units.** Spell them out. audio.cpp skips the official FST text normalization.
- **Emotion.** Use built-in voices for emotion. Sad can sound angry, and emotion barely changes a cloned voice.
- **Broken takes.** One Japanese line became over 10 seconds of noise, and one cloned line starting with `[Laughter]` became almost 30 seconds of laughter without speech. Regenerate flagged takes (`LONG` in the console, `check_length` in the manifest) with another seed.
- **Seeds.** Random by default. With `--seed`, additional takes count up from it. Fix the seed for comparisons because the model adds noise even at temperature 0.
- **Whisper.** `--verify` reports error rates using toneless pinyin for Chinese and words for other languages. Zero means a match under that comparison. It ignores non-verbal tags and can miss tone errors, homophones and misread polyphonic characters. Recognition of Cantonese with `zh` is unreliable. Listen to the take.
