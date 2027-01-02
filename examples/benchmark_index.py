"""Compare grouping with a repeated-scan reference on fictional citation rows."""
from statistics import median
from time import perf_counter
import json
import platform

from court_integrity.navigation import citation_groups


def scans(rows):
    keys = dict.fromkeys((r["source_id"], r["locator"]) for r in rows)
    return {key: [i for i, r in enumerate(rows, 1)
                  if (r["source_id"], r["locator"]) == key] for key in keys}


def main():
    rows = [dict(source_id=f"Fictional-{n % 31}", locator=f"paragraph:{n % 11}")
            for n in range(5000)]
    expected = scans(rows)
    times = {"scans": [], "citation_groups": []}
    for i in range(7):
        for fn in ((scans, citation_groups) if i % 2 else (citation_groups, scans)):
            start = perf_counter()
            observed = fn(rows)
            times[fn.__name__].append((perf_counter() - start) * 1000)
            if list(observed.items()) != list(expected.items()):
                raise RuntimeError("Group order or membership differs")
    print(json.dumps(dict(python=platform.python_version(), rows=len(rows),
                          groups=len(expected), equal=True, milliseconds=times,
                          ratio_of_medians=median(times["scans"]) / median(times["citation_groups"])),
                     indent=2))


if __name__ == "__main__":
    main()
