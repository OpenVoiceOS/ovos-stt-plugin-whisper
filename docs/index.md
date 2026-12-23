# OVOS Whisper STT plugin documentation
<!-- agent-hint
covers: reading order of the documentation pages
source: ovos_stt_plugin_whisper/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

This plugin turns speech into text with a Whisper model on your machine.

It accepts 99 language codes and lists 12 known model names.

## Quickstart

Follow the [install steps](../README.md#install). Then set the STT module in `mycroft.conf`:

```json
{"stt": {"module": "ovos-stt-plugin-whisper"}}
```

## Pages

| Page | What you get there |
| :--- | :--- |
| [Models](models.md) | The known model names, local models, English-only models and the device. |
| [Languages](languages.md) | The language codes, automatic detection and the codes that fail. |
| [Use from Python](python.md) | The factory, the methods and their results. |
