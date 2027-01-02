"""Build a read-only index of the existing citation checks for offline inspection."""
from __future__ import annotations

from html import escape
from typing import Any


def citation_groups(checks: list[dict[str, Any]]) -> dict[tuple[str, str], list[int]]:
    """Return one-based row references in first-occurrence order, including repeats."""
    groups: dict[tuple[str, str], list[int]] = {}
    for number, row in enumerate(checks, 1):
        key = (row["source_id"], row["locator"])
        groups.setdefault(key, []).append(number)
    return groups


def citation_index(checks: list[dict[str, Any]]) -> str:
    """Use local numeric destinations only. Never expose a supplied URL as a link."""
    groups = citation_groups(checks)
    if not groups:
        return ""
    entries = []
    for (source, locator), numbers in groups.items():
        links = []
        for number in numbers:
            row = checks[number - 1]
            links.append(
                f'<li><a href="#reference-{number}">Reference {number} · '
                f'{escape(row["claim_id"])} · {escape(row["block_id"])}</a> '
                f'<code>{escape(row["text_status"])}</code></li>'
            )
        label = escape(locator) if locator else "No pinpoint supplied"
        entries.append(
            f'<li><strong>{escape(source)} · {label}</strong><ul>{"".join(links)}</ul></li>'
        )
    return (
        '<nav class="citation-index" id="citation-index" aria-labelledby="index-title" tabindex="-1">'
        '<h2 id="index-title">Find references by source and pinpoint</h2>'
        f'<p>{len(checks)} reference(s) in {len(groups)} group(s). Every citation appears '
        'once in this index. Follow a reference to compare the quotation and the supplied passage.</p>'
        '<p>Grouping uses the submitted identifiers and exact pinpoints. A missing source or '
        'pinpoint remains unresolved. Inspect all findings and assess each claim separately.</p>'
        f'<ol>{"".join(entries)}</ol></nav>'
    )
