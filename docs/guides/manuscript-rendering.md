# Manuscript rendering — WISLIM-audit

The six manuscript sections are listed in `docs/manuscript/config.yaml` and are free of template tokens; `python scripts/render_manuscript.py --root . --formats md,html` renders the offline edition. The full PDF/HTML build guide is `docs/manuscript-build.md`.

## Commands

```bash
python scripts/render_manuscript.py --root . --validate-only
python scripts/render_manuscript.py --root . --formats md,html
python scripts/render_manuscript.py --root . --check
```

- `--validate-only` checks `config.yaml` metadata, the non-empty ordered
  `files` list, and that every listed section exists inside
  `docs/manuscript/` with no `{{token}}` or `<<TOKEN>>` placeholders.
- Rendering writes `output/manuscript/_combined_manuscript.md`,
  `output/manuscript/manuscript.html`, and a deterministic
  `output/manuscript/render_manifest.json` with SHA-256 digests. The output
  directory is regenerable and normally ignored by git.
- `--check` fails when sources or rendered outputs differ from the manifest.
