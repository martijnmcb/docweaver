# Contributing

## Development principles

- Keep source documents read-only.
- Keep modules small.
- Prefer explicit code over clever code.
- Use type hints.
- Use pathlib for paths.
- Write tests for every meaningful feature.
- Keep builds deterministic.
- Avoid unnecessary network dependencies.

## Local setup

```bash
git clone <repo-url>
cd docweaver
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

On Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
pytest
```

## Branching

Recommended:

- `main` is stable.
- Feature branches use `feature/<name>`.
- Fix branches use `fix/<name>`.

## Code style

Use:

- ruff
- black
- mypy
- pytest

## Pull request checklist

- Tests added or updated.
- Documentation updated.
- No source-folder mutation.
- CLI behavior documented when changed.
- Changelog updated when user-facing behavior changes.

## Commit style

Use clear commits:

```text
feat: add scanner
fix: avoid self links
docs: update config reference
test: add backlink tests
```
