# Decision log

Each entry: date, decision, options considered, reason.

## Coding conventions

1. **Always `sorted()`** around `glob()`, `iterdir()`, `listdir()` and set
   iteration in any code that produces data files or hashes. Directory order
   differs between NTFS (Windows) and ext4 (Linux CI/Docker).
2. **`if __name__ == "__main__":`** guard in every script that uses
   `multiprocessing`. Windows starts worker processes with `spawn`, which
   re-imports the main module.
3. **Always `encoding="utf-8"`** in `open()`, `Path.read_text()` and
   `Path.write_text()`. Enforced by ruff `PLW1514` and by `EncodingWarning`
   as an error in CI.

## Phase 0 — setup (2026-12)

| Area | Decision | Alternatives considered | Reason |
|---|---|---|---|
| Dev OS | Windows (native) | WSL2, Dev Container | Familiar environment; Linux differences are caught by conventions above and by CI on Ubuntu |
| Python | 3.11 (`.python-version`), `requires-python >=3.11` | 3.12 | Safest across Colab/Kaggle and ML libraries |
| Dependencies | uv + `pyproject.toml` + `uv.lock` | pip + requirements.txt, pip-tools, Poetry | Universal lockfile resolved for Windows and Linux at once |
| Build backend | `uv_build` | hatchling, setuptools | Same toolchain as the package manager (revisit if needed) |
| Layout | `src/aiact/` | flat `aiact/` | Tests import the installed package, not the working directory |
| Config | YAML + pydantic (`extra="forbid"`, frozen) | plain dict, Hydra | Typos in keys fail at load time; pydantic is needed in phase 5 anyway |
| Lint/format | ruff, rules `E,W,F,I,B,UP,SIM,PTH,RUF,N` + `PLW1514`, line length 88 | default rule set, 100 chars | `PTH` prevents path bugs across Windows/Linux |
| Type checking | pyright `basic` | none, mypy | Same engine as Pylance in VS Code: editor and CI agree |
| pre-commit | ruff + hygiene hooks (large files, YAML/TOML, EOL) | none, ruff only | Blocks accidental commits of large data/model files |
| CI | GitHub Actions, Ubuntu only, on every push + PR, cancel in progress | Ubuntu + Windows matrix | Laptop covers Windows; CI covers Linux (Docker, Spaces) |
| Branching | `main` only | feature branches + PR | Solo project, commits made locally; revisit before phase 6 |
| Encoding | explicit UTF-8 + `PYTHONUTF8=1` (user env) + ruff `PLW1514` + `EncodingWarning` as error in CI | subsets of these | Each layer catches a different failure mode |
| Line endings | `.gitattributes`: `* text=auto eol=lf` | LF for data files only | Identical file hashes on Windows and Linux |
| Scope | No cuts; dates move instead | testset EN+PL only before exams | Author's choice |
| Editor config | `.vscode/settings.json` + `extensions.json` committed | user-level settings only | Editor saves files the way pre-commit expects; ruff on save |

## Phase 1 — corpus (2026-12)

| Area | Decision | Alternatives considered | Reason |
|---|---|---|---|
| Text version | Consolidated `02024R1689-20260727` is the corpus; OJ `32024R1689` downloaded and hashed, not parsed | OJ only; consolidated only | Current law incl. Digital Omnibus (Reg. 2026/1744) and corrigenda; OJ kept for temporal questions (stretch) |
| Raw data in git | `data/raw/` committed byte-for-byte (`-text`); fixer hooks skip `data/` | download script only; Hugging Face hosting | EUR-Lex page bytes change over time; committed files keep hashes reproducible (revises phase 0 `.gitignore`) |
| Processed data in git | `data/processed/*.jsonl` committed | regenerate only | Every parser change shows up as a reviewable diff |
