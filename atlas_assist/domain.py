"""Locate adjacent qualification cues around exact fictional quotations."""

import hashlib
import re

DESCRIPTION = (
    "For a fictional submission only, locate a literal quotation in a single supplied "
    "passage and flag nearby English qualification words outside it. Use typed locators "
    "such as para:8. No assessment of legal meaning, accuracy or admissibility."
)
PROPERTIES = {
    "source_id": {"type": "string", "minLength": 1, "maxLength": 80},
    "locator": {"type": "string", "minLength": 1, "maxLength": 100},
    "quotation": {"type": "string", "minLength": 1, "maxLength": 1000},
    "source_passage": {"type": "string", "minLength": 1, "maxLength": 8000},
}
SCHEMA = {
    "type": "object", "additionalProperties": False, "properties": PROPERTIES,
    "required": list(PROPERTIES),
}
EXAMPLE = {
    "source_id": "FICTIONAL-RULE", "locator": "para:8",
    "quotation": "The reviewer may order production",
    "source_passage": "The reviewer may order production unless the parties agree otherwise.",
}

CUES = re.compile(
    r"\b(?:unless|except|however|provided\s+that|subject\s+to|only\s+if|not|never|without)\b",
    re.IGNORECASE,
)


def analyse(data: dict) -> dict:
    passage, quote = data["source_passage"], data["quotation"]
    if not quote.strip() or not passage.strip() or not data["source_id"].strip():
        raise ValueError("Supply a source ID, quotation and non-blank passage")
    if not re.fullmatch(r"(para|pdf-page|printed-page|section):[^\s]{1,80}", data["locator"]):
        raise ValueError("Use a typed pinpoint")
    result = {
        "source_id": data["source_id"], "locator": data["locator"],
        "passage_sha256": hashlib.sha256(passage.encode("utf-8")).hexdigest(),
        "quotation_sha256": hashlib.sha256(quote.encode("utf-8")).hexdigest(),
        "scope": "UTF-8 text hashes. Offsets are zero-based Unicode character ranges, end "
                 "excluded. Literal matching only. No authenticity, support or truth determination.",
        "human_review_required": True, "filing_decision": "NONE",
    }
    start = passage.find(quote)
    if start == -1:
        return dict(result, status="UNRESOLVED", next="Check transcription and source location.")
    if passage.find(quote, start + 1) != -1:
        return dict(result, status="AMBIGUOUS", next="Identify the intended occurrence manually.")

    end = start + len(quote)
    cues = []
    for match in CUES.finditer(passage):
        if start <= match.start() and match.end() <= end:
            continue
        if match.end() <= start - 120 or match.start() >= end + 120:
            continue
        cues.append({"range": list(match.span()), "cue": " ".join(match.group().lower().split())})
    return dict(result, status="LITERAL_OCCURRENCE", quotation_range=[start, end],
                nearby_cues=cues, next="Inspect the full context. Cues within 120 characters "
                "may be unrelated. An empty list does not rule out qualifications.")
