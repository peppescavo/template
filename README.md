# MyProject

## Setup

1. Create a virtual environment:

```
python -m venv .venv
```

2. Activate it:

Windows:
```
.\.venv\Scripts\Activate.ps1
```

Linux:
```
source .venv/bin/activate
```

3. Upgrade pip:

```
python -m pip install --upgrade pip
```

4. Install the package in editable mode:

```
pip install -e .
```

5. Install dev dependencies:

```
pip install -e ".[dev]"
```

## Development workflow

1. Complete the Setup steps above (venv + editable install + dev deps).

2. Install pre-commit and enable it:

```
pip install pre-commit
pre-commit install
```

What runs on every commit:
- trailing whitespace removal: removes trailing spaces
- end-of-file newline fix: ensures a final newline
- YAML validation: checks YAML syntax
- large file check: blocks files > 5 MB (default)
- ruff lint + autofix: fixes lint issues
- ruff format: formats code style
- black formatting: formats Python code

Run manually:
```
pre-commit run --all-files
```

## Where to add packages

- Add production/runtime packages to `[project].dependencies` in `pyproject.toml`.
- Add dev-only tools to `[project.optional-dependencies].dev` in `pyproject.toml`.

## What the two groups mean

- Production/runtime dependencies are required to run your code in normal use.
- Dev dependencies are tools you only need while developing, testing, or formatting.

## Dependency management with pip-tools

1. Complete the Setup steps above (venv + editable install).

2. Install pip-tools:

```
pip install pip-tools
```

3. Generate lock files from `pyproject.toml`:

```
pip-compile pyproject.toml -o requirements.lock
pip-compile pyproject.toml --extra dev -o requirements-dev.lock
```

4. Install/sync the environment from the lock files:

```
pip-sync requirements.lock
pip-sync requirements-dev.lock
```

Intent of each file:
- `pyproject.toml`: direct dependencies (runtime) + optional dev dependencies
- `requirements.lock`: fully pinned runtime environment (including transitive deps)
- `requirements-dev.lock`: fully pinned dev environment (runtime + dev + transitive deps)

Workflow to add a new dependency:
1. Install it temporarily: `pip install <pkg>`
2. Decide where it belongs (runtime vs dev) and add it to `pyproject.toml`
3. Re-run `pip-compile` to update the lock files
4. Run `pip-sync` to align the venv
5. Commit `pyproject.toml`, `requirements.lock`, and `requirements-dev.lock`
