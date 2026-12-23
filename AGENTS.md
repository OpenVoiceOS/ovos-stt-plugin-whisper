# ovos-stt-plugin-whisper

An OVOS speech-to-text plugin that runs Whisper models with the `transformers` library.

## Map

| Path | Contents |
| :--- | :--- |
| `ovos_stt_plugin_whisper/__init__.py` | The whole plugin: `WhisperSTT`, the known models and the language codes. |
| `ovos_stt_plugin_whisper/version.py` | The version block. |
| `setup.py` | Package metadata and the entry point `mycroft.plugin.stt`. |
| `requirements/requirements.txt` | Run-time dependencies, read by `setup.py`. |
| `jfk.wav` | Sample audio. |
| `docs/` | User pages. `docs/check_examples.py` compares them with the source. |
| `.github/workflows/` | Build, licence check, labels and releases. |

## Setup

The plugin imports `torch`, which the package dependencies do not include. It also needs the `ffmpeg` program to transcribe.

```bash
uv venv
uv pip install --python .venv/bin/python -e . torch
```

## CI commands

The repository has no test suite and no lint step.

`.github/workflows/build_tests.yml` runs these on each push:

```bash
python setup.py sdist
python setup.py sdist bdist_wheel
pip install .
```

`.github/workflows/license_check.yml` runs the shared licence check of `gh-automations` on pull requests to `dev`.

## Docs check

```bash
python3 docs/check_examples.py
```

It needs only the standard library. No workflow runs it, so run it after a change to the plugin, `setup.py` or a page.

## Rules

- `setup.py` reads the version from the lines between `START_VERSION_BLOCK` and `END_VERSION_BLOCK` in `version.py`. The release workflow writes that file. Do not edit it.
- `setup.py` reads the dependencies from `requirements/requirements.txt`.
- `release_workflow.yml` publishes an alpha when a pull request merges into `dev`.
- `publish_stable.yml` publishes a stable release on a push to `master`.
