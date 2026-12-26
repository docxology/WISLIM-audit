# API index — WISLIM-audit

The audit runs from a repository checkout with Python 3.11+ and has no installed
package entry point. Its interfaces are the validation CLI, the register
generators, and the tracked evidence models.

| Interface | Entry | Documented in |
| --- | --- | --- |
| Local verification CLI | `python3 tools/validate.py [--quiet]` | [README.md](README.md), [../reproducibility.md](../reproducibility.md) |
| Issue/review/reply register generators | `scripts/build_issue_register.py`, `scripts/build_review_register.py`, `scripts/build_reply_register.py` | [README.md](README.md), [../method.md](../method.md) |
| OPH quotation verification | `scripts/verify_oph_quotes.py --oph-repo PATH` | [README.md](README.md), [../method.md](../method.md) |
| Issue model | `model/issues.json` | [../audit/README.md](../audit/README.md) |
| Review/reply models | `reviews/oph-lfdi-57/model/` | [../reviews.md](../reviews.md) |
| Test suite | `tests/test_repository.py`, `tests/test_repository_standard.py` | [../verification.md](../verification.md) |
