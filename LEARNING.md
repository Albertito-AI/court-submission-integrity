# Three reasons to pause over a quotation

**Court Submission Integrity · A 12-minute exercise in checking a fictional bundle.** The documents and procedure are invented. Work entirely from the supplied examples.

A reviewer encounters three problems. A total differs from the invoice. A sentence occurs one paragraph earlier than the citation suggests. A third reference points to material missing from the bundle. Would the same correction work for all three?

## Inspect the first discrepancy

In the [adverse example](examples/adverse.json), find claim `C1` and exhibit `EX-1` at `printed-page:1`. The submission gives SGD 1,400. The supplied invoice gives SGD 1,250. Independently add 1,000 and 250. The difference from the stated total is SGD 150.

The [recorded demonstration](docs/DEMO.md) identifies a quotation mismatch and a separate arithmetic mismatch. Agreement between the arithmetic and the exhibit is useful. Both could still depend on the same incorrect inputs. Preserve both amounts and ask the author to check the underlying record.

## Decide what to do next

For each case, write down what you observed, the next check and one inference you would withhold.

1. The words attributed to paragraph 9 appear at paragraph 8. Paragraph 9 concerns exceptions.
2. The [unknown example](examples/unknown.json) refers to material the reviewer cannot inspect.
3. The [matched example](examples/matched.json) reproduces the supplied invoice total exactly. Can the reviewer close the file on that basis?

<details>
<summary>Compare your review note</summary>

1. Record `QUOTE_AT_DIFFERENT_PINPOINT`. Read both paragraphs before recommending a revised citation. The exception may affect the proposition.
2. Record `SOURCE_NOT_SUPPLIED`. Request the exact source and version. Its absence from this bundle leaves its existence and contents unresolved.
3. The passage matches. The [recorded observations](examples/demo-observations.json) still list three unresolved items for `matched`, covering the profile, scope and need for substantive review. The filing decision remains `NONE`.

</details>

**Check the quality of your note.** Another reader should be able to locate the same passage, reproduce the calculation and tell what remains open. These internal examples establish no real case facts, filing decision or judicial endorsement. The [validation record](docs/VALIDATION.md) states the limits of the exercise.
