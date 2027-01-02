# Audit interfaces

The audit runs from a repository checkout with Python 3.11 or later. Its
[package metadata](../../pyproject.toml) supplies no console entry point or
runtime dependencies. [Local verification](../reproducibility.md) explains
the evidence checks. [Manuscript rendering](../manuscript-build.md) uses a
separate Template checkout.

## Local commands

| Command | Input and result |
| --- | --- |
| `make verify` | Run the validation CLI, compare generated issue, review, and reply records with their models, and run the unittest suite. These checks operate on local inputs. |
| `python3 tools/validate.py [--quiet]` | Check source provenance, quotations, schema relationships, local links, and register integrity. `--quiet` suppresses the success summary. The command reports failed checks and exits 1 on validation errors. |
| `make register`, `make review`, `make reply` | Regenerate records from their canonical issue, review, or reply models. Their Python scripts support `--check` for comparison without regeneration. |
| `make test` | Run the unittest suite without the preceding validation and register checks. |
| `make verify-oph OPH_REPO=PATH` | Check cited quotation text against pinned objects available in a supplied Git clone. |
| `make oph-drift OPH_REPO=PATH OPH_REF=REF` | Compare pinned quotations with a named revision already in the local clone. Defaults to `origin/main`; this check reads the supplied clone. |

## Internal evidence and process boundaries

- The [validator](../../tools/validate.py) loads repository JSON and source
  artifacts, accumulates findings, and checks their cross-references.
- The issue, review, and reply generators render Markdown from
  [the issue register model](../../model/issues.json) and the
  [review and reply models](../../reviews/oph-lfdi-57/model/).
  Use [repository guidance](../../AGENTS.md) for stable IDs, quotations, and
  the division between generated files and author-maintained material.
- The [quotation verifier](../../scripts/verify_oph_quotes.py) uses the
  specified Git clone. A matched quotation establishes text agreement at
  the checked revision. Read the passage when judging its meaning.
- GitHub is a separate external interface. The [observation mirror](../../scripts/sync_issues.py)
  and [reply mirror](../../scripts/sync_reply_issues.py) use the authenticated
  GitHub CLI. Their `--check` modes compare hosted state. Write modes can
  create issues or update hosted issue content. Keep access to the live
  repository separate from local manuscript and verification workflows.

[Source provenance](../../evidence/provenance.md) · [External review records](../reviews/README.md)

The [option index](options.md) records the declared arguments for each
local check. Regenerate with `python scripts/build_api_docs.py --write`.
Run `python scripts/build_api_docs.py --check` to compare with the parsers
without running the commands or accessing an upstream checkout.
