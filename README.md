# ai-agent-builder

Python learning / agent-builder exercises.

## Prerequisites

- [uv](https://docs.astral.sh/uv/getting-started/installation/) (0.10+)
- Python **3.15** (uv can install it: `uv python install 3.15`)

## Setup

From the repo root:

```bash
uv sync
```

This creates `.venv`, installs packages from `uv.lock`, and matches the pinned interpreter in `.python-version`.

## Daily use

| Task | Command |
|------|---------|
| Run a script | `uv run python api_requests.py` |
| Add a dependency | `uv add <package>` |
| Add a dev-only dependency | `uv add --dev <package>` |
| Update lockfile after manual `pyproject.toml` edits | `uv lock` then `uv sync` |
| Lint / format | `uv run ruff check .` · `uv run ruff format .` |
| Jupyter kernel | After `uv sync`, pick the `.venv` interpreter in VS Code / Jupyter |

You do not need to `source .venv/bin/activate` if you use `uv run`.

## Dependency sources

- **Authoritative:** `pyproject.toml` + `uv.lock` (commit both).
- **`requirements.txt`:** kept for compatibility; prefer `uv add` / `uv sync` instead of editing it by hand.

## CI note

The GitHub workflow installs only what it needs with pip. Local development uses uv as above.