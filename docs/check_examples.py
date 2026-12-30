#!/usr/bin/env python3
"""Compare the README and docs/ with the plugin source. Standard library only."""
import ast
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = (ROOT / "ovos_stt_plugin_whisper" / "__init__.py").read_text(encoding="utf-8")
SETUP = (ROOT / "setup.py").read_text(encoding="utf-8")
PAGES = {p: (ROOT / p).read_text(encoding="utf-8") for p in
         ("README.md", "docs/index.md", "docs/models.md", "docs/languages.md", "docs/python.md")}

errors = []


def same(what, documented, in_code):
    print(f"compared {what}: {in_code}")
    if documented != in_code:
        errors.append(f"{what}: pages say {documented!r}, code says {in_code!r}")


def rows(page, heading):
    """Cells of the table rows under `heading`, without the header and rule rows."""
    section = PAGES[page].split(f"## {heading}\n", 1)[1].split("\n## ", 1)[0]
    table = [line for line in section.splitlines() if line.startswith("|")]
    return [[c.strip().strip("`") for c in line.strip("|").split("|")] for line in table[2:]]


tree = ast.parse(SOURCE)
cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "WhisperSTT")
constants = {n.targets[0].id: ast.literal_eval(n.value) for n in cls.body if isinstance(n, ast.Assign)}
models, languages = constants["MODELS"], constants["LANGUAGES"]
methods = {n.name: n for n in cls.body if isinstance(n, ast.FunctionDef)}

keys = set(re.findall(r'self\.config\.get\("(\w+)"', SOURCE))
config_rows = {r[0]: r[1] for r in rows("README.md", "Configuration")}
same("configuration keys", set(config_rows), keys | {"lang"})

default_model = re.search(r'self\.config\.get\("model"\) or "([^"]+)"', SOURCE).group(1)
same("default model", config_rows["model"], default_model)
same("default model in models.md", f"loads `{default_model}`" in PAGES["docs/models.md"], True)
same("default use_cuda", config_rows["use_cuda"], "false")
same("use_cuda has no truthy default", 'self.config.get("use_cuda"):' in SOURCE, True)
same("default ignore_warnings", config_rows["ignore_warnings"], "false")
same("ignore_warnings default in code", 'self.config.get("ignore_warnings", False)' in SOURCE, True)

table = rows("docs/models.md", "Known models")
documented = [c for r in table for c in r[1:] if c != "none"]
same("known models", sorted(c.strip("`") for c in documented), sorted(models))
same("English-only column", all(r[2] == "none" or r[2].strip("`").endswith(".en") for r in table), True)
same("model count", f"lists {len(models)} known model names" in PAGES["docs/index.md"], True)

same("language count in index.md", f"accepts {len(languages)} language codes" in PAGES["docs/index.md"], True)
language_count = len(set(languages.values()))
same("language count in languages.md",
     f"accepts {len(languages)} codes for {language_count} languages" in PAGES["docs/languages.md"], True)
for tag, code, accepted in rows("docs/languages.md", "Codes"):
    same(f"leader row {tag}", (code, accepted), (tag.split("-")[0], "yes" if tag.split("-")[0] in languages else "no"))
for name, code, alias in rows("docs/languages.md", "Language aliases"):
    same(f"codes for {name}", (name.lower(), name.lower()),
         (languages.get(code), languages.get(alias)))

pipeline = next(n for n in ast.walk(methods["__init__"])
                if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "pipeline")
kwargs = {k.arg: k.value for k in pipeline.keywords}
chunk = ast.literal_eval(kwargs["chunk_length_s"])
left, right = ast.literal_eval(kwargs["stride_length_s"])
same("chunking", f"chunks of {chunk} seconds" in PAGES["docs/models.md"]
     and f"are {left} seconds and {right} seconds" in PAGES["docs/models.md"], True)

args = methods["execute"].args
same("execute signature", ([a.arg for a in args.args], [ast.literal_eval(d) for d in args.defaults]),
     (["self", "audio", "language"], [None]))

name, target = re.search(r"PLUGIN_ENTRY_POINT = '([\w-]+) = ([\w.:]+)'", SETUP).groups()
group = re.search(r"entry_points=\{'([\w.]+)': PLUGIN_ENTRY_POINT\}", SETUP).group(1)
same("entry point target", target, "ovos_stt_plugin_whisper:WhisperSTT")
same("entry point in python.md", f"name `{name}` in the entry point group `{group}`" in PAGES["docs/python.md"], True)

for page, text in PAGES.items():
    for block in re.findall(r"^```json\n(.*?)^```", text, re.M | re.S):
        stt = json.loads(block)["stt"]
        same(f"{page} module", stt["module"], name)
        same(f"{page} JSON keys known", set(stt.get(name, {})) <= keys | {"lang"}, True)
    for block in re.findall(r"^```python\n(.*?)^```", text, re.M | re.S):
        for node in ast.walk(ast.parse(block)):
            if isinstance(node, ast.ImportFrom) and node.module == "ovos_stt_plugin_whisper":
                same(f"{page} import", [a.name for a in node.names], [cls.name])

for error in errors:
    print("DIFF", error)
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
