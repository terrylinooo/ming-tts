# Troubleshooting

### Build or model missing

Follow the [setup approval steps](../SKILL.md#check-and-set-up). To reuse a custom installation, set `AUDIOCPP_HOME` or set `AUDIOCPP_CLI` and `MING_MODEL`. Set `AUDIOCPP_BACKEND` if the custom CLI uses a backend other than the `vulkan` default.

### Vulkan build fails

Install shaderc and Vulkan headers (Arch: `pacman -S shaderc vulkan-headers vulkan-icd-loader`, Ubuntu: `apt install glslc libvulkan-dev`). Or set `VULKAN_SDK` to the LunarG SDK. Setup adds its `include`, `lib` and `bin` to the build environment. Setup passes `--backend vulkan` explicitly when building for Vulkan, since audio.cpp otherwise enables CUDA when the toolkit is installed.

### Build fails after an audio.cpp update

Setup clones audio.cpp with shallow history. If the tested revision is missing, run `git -C <audio.cpp> fetch --unshallow` in a shallow checkout. Run `git -C <audio.cpp> checkout d09b2d78`, then rerun setup.

### GPU_NOT_VISIBLE

If Codex's Linux sandbox hides the GPU, approve the same command outside the sandbox or use `--backend cpu` if `doctor` lists a CPU build. For persistent access, print a rule scoped to the script:

```bash
python3 ~/.agents/skills/ming-tts/scripts/ming_tts.py codex-rule
```

From the skill directory, use `python3 scripts/ming_tts.py codex-rule`. Save the output to `~/.codex/rules/ming-tts.rules` and restart Codex.

### OpenCC is required

Run `pip install opencc` or install the system package (Arch: `pacman -S opencc`, Ubuntu: `apt install opencc`).

### Verification skipped or failed

Use `setup --with-whisper` or point `WHISPER_PYTHON` at an environment with faster-whisper and a cached model. Verification runs offline. faster-whisper 1.2 needs `av<16`. For wrong words, see [text and verification pitfalls](pitfalls.md).

### Only raw WAV

Check for `--no-post` or install ffmpeg and generate again.

### Setup blocked by the sandbox

Approve network and runtime-directory access when prompted, or run the printed `setup ... --yes` command in your terminal.

### Python engine fails

Use `setup --python <xpu|cuda|cpu>`. The upstream `requirements.txt` pins `torch==2.6.0` for CUDA. Setup installs the device-specific build. The worker redirects `torch.autocast('cuda')` for XPU and CPU and reads reference audio with soundfile because newer `torchaudio.load` requires torchcodec.
