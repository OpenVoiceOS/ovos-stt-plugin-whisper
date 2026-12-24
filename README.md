# OVOS Whisper STT plugin
<!-- agent-hint
covers: install, mycroft.conf block, configuration keys and one Python example
source: ovos_stt_plugin_whisper/__init__.py, setup.py, requirements/requirements.txt
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) speech-to-text (STT) plugin runs [Whisper](https://github.com/openai/whisper) models with the `transformers` library. The model runs on your machine. The plugin sends no audio to a speech service.

## Install

```bash
uv pip install ovos-stt-plugin-whisper torch
```

The command names `torch` because the plugin imports it and the package dependencies do not include it.

Install the `ffmpeg` program too. Transformers uses it to decode the audio that the plugin sends.

Install into the environment that runs OpenVoiceOS, then restart OpenVoiceOS.

## Configuration

Add this to `mycroft.conf`:

```json
{
  "stt": {
    "module": "ovos-stt-plugin-whisper",
    "ovos-stt-plugin-whisper": {
      "use_cuda": true
    }
  }
}
```

`use_cuda` needs a CUDA GPU. If `use_cuda` is not `true`, the plugin runs on the CPU and logs a warning that inference is slow.

| Key | Default | Effect |
| :--- | :--- | :--- |
| `model` | `openai/whisper-large-v3-turbo` | A Hugging Face repository ID or the path of a local model. See [Models](docs/models.md). |
| `use_cuda` | `false` | Run the model on the CUDA device. If CUDA is not available, the plugin logs an error and uses the CPU. |
| `ignore_warnings` | `false` | Do not log a message when `model` is not in the list of known models. |
| `lang` | the `lang` of the `stt` section, or the global `lang` | The language of a call that passes no language. |

A language that the caller passes replaces `lang`. `ovos-dinkum-listener` passes a language with each utterance. `ovos-simple-listener` passes none, so the plugin uses `lang` there. See [Languages](docs/languages.md).

## Example

Run this from a clone of this repository, which holds the sample [jfk.wav](jfk.wav). It prints the transcript.

```python
from ovos_plugin_manager.utils.audio import AudioData
from ovos_stt_plugin_whisper import WhisperSTT

stt = WhisperSTT({"model": "openai/whisper-tiny"})
audio = AudioData.from_file("jfk.wav")
print(stt.execute(audio, language="en-US"))
```

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Documentation index](docs/index.md) | The pages of this repository in reading order. |
| [Models](docs/models.md) | The known model names, local models, English-only models and the device. |
| [Languages](docs/languages.md) | The language codes, automatic detection and the codes that fail. |
| [Use from Python](docs/python.md) | The factory, the methods and their results. |
| [OVOS technical manual: STT plugins](https://openvoiceos.github.io/beta-technical-manual/stt-plugins-reference/) | This plugin next to the other STT plugins of OVOS. |

## Related projects

- [ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager) loads this STT plugin.
- [ovos-stt-plugin-whispercpp](https://github.com/OpenVoiceOS/ovos-stt-plugin-whispercpp) runs Whisper with `whisper.cpp`.
- [ovos-stt-plugin-whisper-lm](https://github.com/OpenVoiceOS/ovos-stt-plugin-whisper-lm) adds language-model rescoring to Whisper.

## License

[Apache-2.0](LICENSE)
