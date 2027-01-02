# Getting started — WISLIM-audit

Install with Python 3.14 or later. Checkout validation supports stock Python 3.11 or later without runtime dependencies. `make verify` runs `tools/validate.py`, the register `--check` commands, and the unittest suite.

## Repository layout

- `docs/` — documentation, guides, manuscript, API notes, release notes
- `tests/` — test suite
- `.github/workflows/` — continuous integration
- stack manifest: `pyproject.toml`

## First checks

```bash
python -m unittest discover -s tests -v
python scripts/check_versioning.py --root .
python scripts/render_manuscript.py --root . --validate-only
```

See [../verification.md](../verification.md) for what each command proves and
[../repository-standard.md](../repository-standard.md) for the standard.

## Interpreter exception for local reproduction

Rule 9 in [AGENTS.md](../../AGENTS.md) requires the checkout validator to work
on stock Python 3.11. Run
`make verify PYTHON=python3.11` without installing any packages. Repeat with
3.14 and 3.15. The pinned interpreter is 3.15. Installation requires Python 3.14 or later. The stock 3.11 exception
applies only to running the validation scripts from source.
Only the separate compliance checks need PyYAML and pytest. With uv 0.14.0 and Python 3.14 or later, run
`uv sync --locked --only-group compliance` and activate `.venv` before
following the [verification guide](../verification.md).
