# Languages
<!-- agent-hint
covers: language codes, language selection, automatic detection, Hebrew, Javanese and Tagalog codes
source: ovos_stt_plugin_whisper/__init__.py
generated: no
verify: python3 docs/check_examples.py
see: python.md
-->

This page tells you which language values the plugin accepts.

## How the plugin selects the language

1. It takes the language that the caller passes to `execute()`.
2. Without one, it takes the `lang` of the plugin configuration.
3. Without that, it takes the language of the OVOS session.

The plugin keeps the part before the first `-`, so `pt-BR` becomes `pt`. It passes the matching Whisper language name to the model. For a code that is not in the list, it raises `ValueError`.

## Codes

The plugin accepts 99 codes. These are the rows for the languages that have a language leader in OVOS:

| Tag | Code | Accepted |
| :--- | :--- | :--- |
| pt-PT | `pt` | yes |
| pt-BR | `pt` | yes |
| es-CO | `es` | yes |
| fr-FR | `fr` | yes |
| it-IT | `it` | yes |
| de-DE | `de` | yes |
| nl-NL | `nl` | yes |
| da-DK | `da` | yes |
| kab | `kab` | no |
| hi-IN | `hi` | yes |
| bn-IN | `bn` | yes |
| mwr | `mwr` | no |

To print the full set, run this at the root of the repository:

```bash
sed -n '/LANGUAGES = {/,/}/p' ovos_stt_plugin_whisper/__init__.py
```

The set in the plugin does not tell you how well a model transcribes a language.

## Automatic detection

With the language `auto`, the plugin passes no language, and Whisper detects it. Use one of these:

- Pass `auto` to `execute()`.
- Set `lang` to `auto`, and call `execute()` without a language.

A language that the caller passes replaces the `lang` setting. See [Use from Python](python.md) for the effect of `auto` in `transcribe()`.

## Codes that fail

| Language | Accepted code | Rejected code |
| :--- | :--- | :--- |
| Hebrew | `iw` | `he` |
| Javanese | `jw` | `jv` |
| Tagalog | `tl` | `fil` |

`he` and `jv` are the standard tags. The OVOS tag normaliser changes `iw` to `he` and `jw` to `jv`. Thus, a `lang` setting for Hebrew or Javanese ends in `ValueError`. A call that passes `he` or `jv` raises the same error. Thus, a voice assistant that passes one of these tags gets no transcript from this plugin. A Python caller can pass `iw` or `jw` to `execute()`.

`ovos-plugin-manager` 2.2.0 also changes `tl` to `fil`. Thus, with that version, a `lang` setting for Tagalog ends in `ValueError`. A Python caller can pass `tl` to `execute()`.

For Norwegian, the set has `no` and does not have `nb`.

The issue [#23](https://github.com/OpenVoiceOS/ovos-stt-plugin-whisper/issues/23) tracks these codes.

---
[← Prev](models.md) · [Home](index.md) · [Next →](python.md)
