# Testing — WISLIM-audit

## Main test command

```bash
python -m unittest discover -s tests -v
```

`make verify` validates provenance, quotations, links, registers, and runs the unittest suite; `python -m unittest discover -s tests -v` runs the tests alone. CI also runs `python -m pytest --noconftest tests/test_repository_standard.py -q` in the compliance job.

## Additional repository gates

```bash
make verify
```


## Repository-standard test

`tests/test_repository_standard.py` reads real tracked files and verifies the
required standard surfaces, manuscript section contract (no unresolved
placeholders), version consistency across manifests/citation/changelog, and
README/CI/docs presence. Run it with:

```bash
python -m pytest --noconftest tests/test_repository_standard.py -q
```

CI in `.github/workflows/` invokes this test in a `compliance` job alongside
version, manuscript, and API-doc checks.
