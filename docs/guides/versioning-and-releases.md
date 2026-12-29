# Versioning and releases — WISLIM-audit

Use calendar versions (`YYYY.MM.DD`) for development. A planned changelog entry identifies a development version. Publish release notes and a date only when the release ships. Keep earlier tags and release identifiers unchanged.

Development version `2026.12.29` is consistent across `pyproject.toml`, `codemeta.json`, `CITATION.cff`, `docs/manuscript/config.yaml`, and `CHANGELOG.md`.

## Check consistency

```bash
python scripts/check_versioning.py --root .
```

## Release checklist

1. Update the version in every manifest listed above and add a dated
   Keep-a-Changelog heading under `CHANGELOG.md` (keep `## [Unreleased]`).
2. Add release notes under `docs/releases/v<version>.md`.
3. Run the test suite and `python scripts/check_versioning.py --root .`.
4. Run `python scripts/render_manuscript.py --root . --validate-only` and, when API
   docs are generated, `python scripts/build_api_docs.py --check`.
5. Open a pull request with validation evidence. Never move or delete tags,
   never mint DOIs without maintainer authorization, and never bypass failing
   gates.

The software release `0.1.0` is dated `2026-12-26`. Preserve the separate book citation for the audited edition and assign a new software release date only on publication.
