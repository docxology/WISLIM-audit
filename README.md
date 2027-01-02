# WISLIM-audit

An independent textual audit of David Wishengrad’s *Life is Most Important in
Life is The Most Important Truth in Life*, version 2.0.1, dated 4 February 2026.
The contributors examine what the published argument establishes and what
evidence would be needed for its stronger conclusions.

**Audit verdict — revise, do not adopt.** The audit treats the protection of
life and agency as a serious concern. It finds that the paper’s argument for
universal, overriding priority requires a further normative premise.

Start with the [documentation](docs/README.md) or the
[manuscript](docs/manuscript/README.md). The [issue register](docs/audit/README.md)
contains 66 records under `docs/audit/`. Each is an audit observation, not a required fix.
The archived source extraction has 13,255 newline-delimited lines.

Package installation requires Python 3.14 or later. From a source checkout,
run `make verify` with stock Python 3.11 or later to check the local source, model
records, generated registers, and tests. The `.python-version` file selects
Python 3.15 for compatible version managers. You can choose the interpreter
directly with `make verify PYTHON=python3.15`. The GitHub Actions verification
matrix covers 3.11, 3.14 and 3.15. The [verification guide](docs/reproducibility.md)
explains the evidence checks.
The [license](LICENSE) covers the audit text. The
[source provenance](evidence/provenance.md) records the audited work’s own terms.

## Citation and license

Cite this audit using [CITATION.cff](CITATION.cff). The audit text is released under CC-BY-4.0 (see [LICENSE](LICENSE)); code and scripts follow the repository license terms recorded in the citation metadata. Test commands and validation evidence are in [docs/verification.md](docs/verification.md).
