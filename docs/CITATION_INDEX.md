# Finding repeated references without losing exceptions

Run `python -m court_integrity examples/adverse.json --output review-adverse`
from a source checkout with Python 3.10 or newer. Choose an unused output
directory. Open `review-adverse/report.html`. The fictional example includes a
missing source and a quotation at the wrong pinpoint.

Find the source index, follow a reference and inspect its comparison. Return
to the index and compare the other entries. The same words may have different
significance for different claims. Inspect the separate findings too.

The index groups the supplied source ID and exact submitted pinpoint. The
first occurrence determines group order. A missing pinpoint has its own
group for that source. Repeated citations each retain a numbered destination.
These numbers refer to positions in this report. They need not survive a
change in the order of the input. No external URL is loaded or linked.
If the report has no structured citation checks, no index is shown. Intake
candidates remain separate from structured checks. The JSON report is unchanged.

## Reproduce the engineering check

```sh
python -m unittest discover -s tests -v
python -m examples.record_demo --check
python -m examples.benchmark_index
```

The benchmark uses 5,000 fictional citation rows in 341 distinct groups.
It compares one pass over the rows with an independent reference that scans
the entire list for each group. It checks every group, occurrence and ordering.
Seven pairs alternate execution order. On 2 January 2027 with CPython 3.12.16
and Linux, the median was 1.59 ms for the index and 354.15 ms for repeated
scans. This compares two algorithms for building the index. The previous
report did not provide it. The figures exclude file parsing, rendering,
legal analysis and human review time.

Tests exercise empty reports, escaping, every link and return destination,
repeated and missing references, order and unchanged input. Before drawing
usability conclusions, ask independent readers to find the two discrepant
references with a keyboard and explain what remains unresolved. Record
miscues and elapsed time. No court data or filing decision is involved.
