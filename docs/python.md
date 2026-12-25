# Use from Python
<!-- agent-hint
covers: loading with OVOSSTTFactory, execute, transcribe, available_languages, errors
source: ovos_stt_plugin_whisper/__init__.py, setup.py
generated: no
verify: python3 docs/check_examples.py
see: languages.md
-->

This page shows how to call the plugin from your own program.

## Load the plugin

The plugin registers the name `ovos-stt-plugin-whisper` in the entry point group `mycroft.plugin.stt`. The factory of `ovos-plugin-manager` loads it by that name:

```python
from ovos_plugin_manager.stt import OVOSSTTFactory
from ovos_plugin_manager.utils.audio import AudioData

stt = OVOSSTTFactory.create({
    "stt": {
        "module": "ovos-stt-plugin-whisper",
        "ovos-stt-plugin-whisper": {"model": "openai/whisper-tiny"}
    }
})
audio = AudioData.from_file("jfk.wav")
print(stt.execute(audio, language="en"))
```

The sample `jfk.wav` is at the root of the repository.

The class is `ovos_stt_plugin_whisper.WhisperSTT`. Its argument is the plugin section as a dictionary. The constructor loads the model, so make one instance and use it again.

## Methods

| Member | Result |
| :--- | :--- |
| `execute(audio, language=None)` | The transcript as a string. |
| `transcribe(audio, lang=None)` | A list with one pair: the transcript and the confidence `1.0`. |
| `available_languages` | The set of accepted language codes. |

`audio` is an `AudioData` object. The plugin converts it to WAV bytes, and transformers decodes these bytes with `ffmpeg`.

The confidence is a fixed value. It is not a score from the model.

## `auto` in `transcribe()`

`transcribe()` comes from the STT base class of `ovos-plugin-manager`. With `lang="auto"`, it asks an audio language detector that the caller connects with `bind()`. This plugin has no detector of its own. Without a detector, `transcribe()` uses the `lang` of the instance.

To let Whisper detect the language, call `execute(audio, "auto")`.

## Errors

- `ValueError`: the language code is not in the set. See [Languages](languages.md).
- `ValueError`: you pass a language to an English-only model. See [Models](models.md).

---
[← Prev](languages.md) · [Home](index.md)
