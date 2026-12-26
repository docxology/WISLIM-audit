# A source-bound audit of WISLIM v2.0.1

1. [Abstract](00_abstract.md)
2. [Source and audit method](01_method.md)
3. [The premise and the priority rule](02_inference.md)
4. [What the evidence supports](03_evidence.md)
5. [Interpretation and limits](04_limits.md)
6. [References](99_references.md)

The [configuration](config.yaml), [preamble](preamble.md), and
[bibliography](references.bib) accompany the source. Follow the
[pinned build guide](../manuscript-build.md) for PDF and HTML.

The build uses [Template at `87704fea`](https://github.com/docxology/template/commit/87704feae0a4490ef7dad9c931d268e8c30273c2). See the [build instructions](../manuscript-build.md) for the exact native tools and registration path.

## Repository-standard render path

`docs/manuscript/config.yaml` lists the canonical ordered section `files` for the docxology public-repository standard. Validate and render an offline Markdown/HTML edition with `python scripts/render_manuscript.py --root . --validate-only` and `python scripts/render_manuscript.py --root . --formats md,html`; rendered output and `render_manifest.json` go to `output/manuscript/` and are regenerable.
The six manuscript sections are listed in `docs/manuscript/config.yaml` and are free of template tokens; `python scripts/render_manuscript.py --root . --formats md,html` renders the offline edition. The full PDF/HTML build guide is `docs/manuscript-build.md`.

