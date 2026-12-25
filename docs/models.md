# Models
<!-- agent-hint
covers: known model names, local and other models, English-only models, device and audio chunking
source: ovos_stt_plugin_whisper/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: languages.md
-->

This page helps you select a model and a device.

## Select a model

Set `model` in the plugin section of `mycroft.conf`:

```json
{
  "stt": {
    "module": "ovos-stt-plugin-whisper",
    "ovos-stt-plugin-whisper": {
      "model": "openai/whisper-small"
    }
  }
}
```

Without `model`, the plugin loads `openai/whisper-large-v3-turbo`.

The value can be:

- A name from the table of known models.
- A different Hugging Face repository ID, for example `projecte-aina/whisper-large-v3-ca-3catparla`.
- The path of a local model directory.

The plugin loads the feature extractor, the tokenizer and the model from that one value. Transformers downloads a repository from Hugging Face on the first load.

## Known models

| Size | Multilingual model | English-only model |
| :--- | :--- | :--- |
| tiny | `openai/whisper-tiny` | `openai/whisper-tiny.en` |
| base | `openai/whisper-base` | `openai/whisper-base.en` |
| small | `openai/whisper-small` | `openai/whisper-small.en` |
| medium | `openai/whisper-medium` | `openai/whisper-medium.en` |
| large | `openai/whisper-large` | none |
| large-v2 | `openai/whisper-large-v2` | none |
| large-v3 | `openai/whisper-large-v3` | none |
| large-v3-turbo | `openai/whisper-large-v3-turbo` | none |

The list does not restrict the value of `model`. For a value outside the list, the plugin logs an information message. Set `ignore_warnings` to `true` to stop that message.

## English-only models

The plugin passes a language name to transformers for each language value except `auto`. Transformers raises `ValueError` when it gets a language for an English-only model.

Thus, call an `.en` model with the language `auto`. `ovos-dinkum-listener` passes a language with each utterance, so use a multilingual model with it.

## Device

The plugin runs on the CPU unless `use_cuda` is `true`. With `use_cuda`, it moves the model to the `cuda` device. If CUDA is not available, it logs an error and uses the CPU. The plugin has no setting that selects a different device.

## Long audio

The pipeline cuts the audio into chunks of 30 seconds. The strides at the two sides of a chunk are 4 seconds and 2 seconds.

---
[Home](index.md) · [Next →](languages.md)
