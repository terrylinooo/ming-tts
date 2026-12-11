---
name: ming-tts
description: Generate speech offline with Ming 3.0 TTS. Use for text to speech, voice-overs, character lines, built-in voices, dialects, voice design, voice cloning, or when invoked as /ming-tts or $ming-tts.
argument-hint: "[doctor|setup|say|design|clone|codex-rule] <text or voice description>"
---

# Ming 3.0 TTS

Run `python3 <skill-dir>/scripts/ming_tts.py` from the user's project, where `<skill-dir>` contains this file. Pass `--text`, `--voice` and other user input as individual arguments using an argument array or shell-safe quoting. Use `--text-file` or `--jobs` for text with complex quoting.

## Check and set up

Run the read-only `doctor` first. For a bare `/ming-tts` or `$ming-tts`, show the [README usage examples](README.md#use). For an explicit `doctor`, explain the result.

If the requested engine or model is missing, explain what `doctor` recommends. For setup, run `setup [--backend auto|vulkan|cuda|cpu|metal] [--with-whisper] [--python xpu|cuda|cpu]` without `--yes` and show the tools, downloads, sizes and destinations in the plan. Run the same command with `--yes` only after the user agrees. If tools are missing, give the relevant distro or Homebrew install command. Setup ends with `Ready.` Generation runs offline.

See [hardware and setup](references/hardware.md) for dependencies, optional downloads and runtime paths. For sandbox approval, `GPU_NOT_VISIBLE` or a `codex-rule` request, see [troubleshooting](references/troubleshooting.md). Tell the user before changing backends.

## Map the request

Use the explicit subcommand after `/ming-tts` or `$ming-tts` when present. Otherwise map the request to the CLI.

| Request | CLI |
|---|---|
| Read a line or record a voice-over | `say`. For a named English voice, set `--speaker`. |
| Make it happy, sad or another emotion | `say --emotion happy` (substitute the requested emotion). |
| Read in Cantonese or Sichuanese | `--dialect cantonese` or `--dialect chuanyu`. |
| Add a laugh, sigh, breath or cough | Start the line with `[Laughter]`, `[Sigh]`, `[Breathing]` or `[Cough]`. |
| Use a voice described in words | `design --voice "<description>"`. In `design <description> \| <text>`, split at the pipe. |
| Clone my voice from me.wav | `clone --ref me.wav` after confirming usage rights. |
| Give me three versions | `--n 3` (default 1, max 10). |
| Repeat that take | Copy its seed from `manifest.json` into `--seed`. |
| Export as OGG for Godot or Unity | `--formats mp3,ogg`. |
| Check the words | `--verify` and listen to the take. |
| Read a script or dialogue | `--jobs` with a JSON file. |

Use only one of `--speaker`, `--emotion`, `--dialect` or a voice description per line. See [voice options and input formats](references/voices.md) for values, languages and the jobs schema.

## Generate

Before cloning, ask for a reference recording the user has the right to use. Get confirmation before using a recording from another person, a video or the internet. See [reference audio requirements](references/voices.md#cloning).

Read [text and verification pitfalls](references/pitfalls.md) before the first generation in a session.

```text
python3 <skill-dir>/scripts/ming_tts.py say --text "<line>" --name <short-name> --request "<user's words>" [--speaker US_Emma | --emotion happy | --dialect cantonese] [--n N]
python3 <skill-dir>/scripts/ming_tts.py design --voice "<voice description>" --text "<line>" --name <short-name>
python3 <skill-dir>/scripts/ming_tts.py clone --ref <recording> [--ref-text "<transcript>"] --text "<line>" --name <short-name>
python3 <skill-dir>/scripts/ming_tts.py say --jobs lines.json --name <short-name> [--n 3] [--verify]
```

Use `--dry-run` to see the text sent and, for audio.cpp, its commands without generating. Report the files made, the text sent and the preview path. See [output files](references/hardware.md#output) for what to return.

On the first generation per project, remind the user that Ming 3.0 TTS is MIT licensed, allows commercial use, modification and redistribution, and requires retaining the license notice. audio.cpp is Apache-2.0. See [license details](references/license.md).

## Hands-on test

[Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning)
