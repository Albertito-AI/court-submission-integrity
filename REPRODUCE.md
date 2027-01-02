# Court submission integrity · Reproducibility exercise

**A quotation is exact but the following sentence adds an exception. What must be checked?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/court-submission-integrity/tree/7e2384ed2a145c61a799e120bc6fd6b8dbd17ec9). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Read the original page and adjacent text, preserve the pinpoint and record what the exception does to the proposition.

**Boundary of the conclusion**
Text matching alone cannot establish an accurate legal submission.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/court-submission-integrity/blob/7e2384ed2a145c61a799e120bc6fd6b8dbd17ec9/README.md)
- [docs/INPUT_CONTRACT.md](https://github.com/Albertito-AI/court-submission-integrity/blob/7e2384ed2a145c61a799e120bc6fd6b8dbd17ec9/docs/INPUT_CONTRACT.md)
- [docs/CAPABILITIES.md](https://github.com/Albertito-AI/court-submission-integrity/blob/7e2384ed2a145c61a799e120bc6fd6b8dbd17ec9/docs/CAPABILITIES.md)
- [docs/DEMO.md](https://github.com/Albertito-AI/court-submission-integrity/blob/7e2384ed2a145c61a799e120bc6fd6b8dbd17ec9/docs/DEMO.md)
- [docs/CITATION_INDEX.md](https://github.com/Albertito-AI/court-submission-integrity/blob/7e2384ed2a145c61a799e120bc6fd6b8dbd17ec9/docs/CITATION_INDEX.md)

## Compare the workflow

Give both workflows a frozen set of public US reporter references with known omissions and transcription errors.

Use [CourtListener citation lookup](https://www.courtlistener.com/help/api/rest/v4/citation-lookup/) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Correctly matched authorities, explicit unresolved items and false matches.
- **Scope** Restrict the comparison to identifying cases. Verifying a quotation or a pinpoint requires a separate source check.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
4e9f9373136050906f8e87bf8af28534e5d76c0457937d6acd5ceaf3e068f79f  README.md
051931be3d265a7d26348f9cf481ab0b4a75450f4456dbf924df6f606dada369  docs/INPUT_CONTRACT.md
dd94d8328f994afb446f03b65619ea7152cd3628b88bbdfead32d2a5b759e6f9  docs/CAPABILITIES.md
ca0607a489a09fdb4c6bb3f9f7b4fc86016c776d3a5b66363ba6f4a40f3054d5  docs/DEMO.md
5882d953be0c06ce18e15e7f2a4040225da055e263e28d3d0dc1abe640edeeeb  docs/CITATION_INDEX.md
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
