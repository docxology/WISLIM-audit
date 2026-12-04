# Working on WISLIM audit documentation

- Use the [documentation index](README.md) to route readers to the audit method,
  issue register, and external review records. Keep the scope of each record and
  its stable observation IDs visible.
- Amend the canonical [observation register](../model/issues.json) when a
  generated issue page needs a correction. Use `make verify` for the local checks
  described in [reproducibility.md](reproducibility.md).
- Preserve the file identities and source locators recorded in
  [source provenance](../evidence/provenance.md). Check quotation wording against
  the cited source and identify paraphrases in the surrounding prose.
- The [issue index](audit/README.md) and its Markdown observations are generated.
  Update the canonical register and run `make register`.
- The [OPH/LFDI review tracker](reviews/oph-lfdi-57/README.md) indexes the
  generated topic pages. Update the [review model](../reviews/oph-lfdi-57/model/review.json)
  and run `make review` to refresh the tracker and both copies of each topic.
  Preserve the received review’s attribution and distinguish its claims from the
  audit’s assessment. Use `make verify` to check the generated records.
- The [archive index](archive/README.md) describes historical documentation
  and its coverage.
