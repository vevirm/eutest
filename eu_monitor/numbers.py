from __future__ import annotations

import re
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from typing import Any

from .matching import find_in_fields, phrase_pattern
from .util import sha256_text


MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
SCALES = {
    "thousand": Decimal("1000"),
    "million": Decimal("1000000"),
    "bn": Decimal("1000000000"),
    "billion": Decimal("1000000000"),
    "trillion": Decimal("1000000000000"),
}

GEOGRAPHIES = [
    ("euro area", "euro_area"), ("EA21", "EA21"), ("EA20", "EA20"),
    ("European Union", "EU"), ("EU27", "EU"), ("EU", "EU"),
    ("Belgium", "Belgium"), ("Bulgaria", "Bulgaria"), ("Czechia", "Czechia"),
    ("Denmark", "Denmark"), ("Germany", "Germany"), ("Estonia", "Estonia"),
    ("Ireland", "Ireland"), ("Greece", "Greece"), ("Spain", "Spain"),
    ("France", "France"), ("Croatia", "Croatia"), ("Italy", "Italy"),
    ("Cyprus", "Cyprus"), ("Latvia", "Latvia"), ("Lithuania", "Lithuania"),
    ("Luxembourg", "Luxembourg"), ("Hungary", "Hungary"), ("Malta", "Malta"),
    ("Netherlands", "Netherlands"), ("Austria", "Austria"), ("Poland", "Poland"),
    ("Portugal", "Portugal"), ("Romania", "Romania"), ("Slovenia", "Slovenia"),
    ("Slovakia", "Slovakia"), ("Finland", "Finland"), ("Sweden", "Sweden"),
    ("Ukraine", "Ukraine"), ("Moldova", "Moldova"), ("Republic of Moldova", "Moldova"),
    ("Montenegro", "Montenegro"), ("Albania", "Albania"), ("Serbia", "Serbia"),
    ("North Macedonia", "North Macedonia"), ("Bosnia and Herzegovina", "Bosnia and Herzegovina"),
    ("Kosovo", "Kosovo"), ("Türkiye", "Türkiye"), ("Turkey", "Türkiye"), ("Georgia", "Georgia"),
    ("United Kingdom", "United Kingdom"), ("Norway", "Norway"), ("Switzerland", "Switzerland"),
]

PERCENT_RE = re.compile(
    r"(?P<sign>[+\-−])?(?P<number>\d+(?:[.,]\d+)*)\s*"
    r"(?P<unit>%|percentage\s+points?\b|pp\b|basis\s+points?\b|bps\b)",
    re.IGNORECASE,
)
CURRENCY_PREFIX_RE = re.compile(
    r"(?P<currency>€|EUR)\s*(?P<sign>[+\-−])?(?P<number>\d+(?:[.,]\d+)*)"
    r"(?:\s*(?P<scale>trillion|billion|million|thousand|bn)\b)?",
    re.IGNORECASE,
)
CURRENCY_SUFFIX_RE = re.compile(
    r"(?P<sign>[+\-−])?(?P<number>\d+(?:[.,]\d+)*)\s*"
    r"(?P<scale>trillion|billion|million|thousand|bn)\s+(?P<currency>EUR|euros?)\b",
    re.IGNORECASE,
)


@dataclass
class Candidate:
    raw: str
    number: str
    sign: str
    unit: str
    scale: str | None
    start: int
    end: int
    error: str | None = None
    value: Decimal | None = None
    normalized_value: str | None = None


def _decimal_string(value: Decimal) -> str:
    text = format(value, "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text or "0"


def parse_decimal(raw: str) -> Decimal:
    """Parse separators conservatively; ambiguous three-digit groups are rejected."""
    if not raw or not re.fullmatch(r"\d+(?:[.,]\d+)*", raw):
        raise ValueError("invalid_numeric_format")
    if "." in raw and "," in raw:
        decimal_separator = "." if raw.rfind(".") > raw.rfind(",") else ","
        thousands_separator = "," if decimal_separator == "." else "."
        whole, fraction = raw.rsplit(decimal_separator, 1)
        if decimal_separator in whole or not fraction:
            raise ValueError("ambiguous_decimal_separator")
        whole = whole.replace(thousands_separator, "")
        if not whole.isdigit() or not fraction.isdigit():
            raise ValueError("ambiguous_decimal_separator")
        return Decimal(whole + "." + fraction)
    separator = "," if "," in raw else "." if "." in raw else None
    if separator is None:
        return Decimal(raw)
    parts = raw.split(separator)
    if len(parts) > 2:
        if all(len(part) == 3 for part in parts[1:]) and all(part.isdigit() for part in parts):
            return Decimal("".join(parts))
        raise ValueError("ambiguous_repeated_separator")
    whole, fraction = parts
    if len(fraction) == 3:
        raise ValueError("ambiguous_three_digit_group")
    if len(fraction) not in {1, 2}:
        raise ValueError("ambiguous_decimal_precision")
    try:
        return Decimal(whole + "." + fraction)
    except InvalidOperation as exc:
        raise ValueError("invalid_decimal") from exc


def _candidate_from_match(match: re.Match[str], kind: str) -> Candidate:
    raw = match.group(0)
    number = match.group("number")
    sign = match.group("sign") or ""
    scale = match.groupdict().get("scale")
    if kind == "percent":
        unit_raw = re.sub(r"\s+", " ", match.group("unit").lower())
        if unit_raw == "%":
            unit = "percent"
        elif unit_raw in {"pp", "percentage point", "percentage points"}:
            unit = "percentage_points"
        else:
            unit = "basis_points"
    else:
        unit = "EUR"
    candidate = Candidate(raw=raw, number=number, sign=sign, unit=unit, scale=scale, start=match.start(), end=match.end())
    try:
        value = parse_decimal(number)
        if sign in {"-", "−"}:
            value = -value
        elif sign == "+":
            value = +value
        if unit == "EUR" and scale:
            value *= SCALES[scale.lower()]
        candidate.value = value
        candidate.normalized_value = _decimal_string(value)
    except (ValueError, InvalidOperation) as exc:
        candidate.error = str(exc) or "invalid_number"
    return candidate


def extract_candidates(sentence: str) -> list[Candidate]:
    candidates: list[Candidate] = []
    for match in PERCENT_RE.finditer(sentence):
        candidates.append(_candidate_from_match(match, "percent"))
    for pattern in (CURRENCY_PREFIX_RE, CURRENCY_SUFFIX_RE):
        for match in pattern.finditer(sentence):
            candidates.append(_candidate_from_match(match, "currency"))
    candidates.sort(key=lambda item: (item.start, item.end))
    non_overlapping: list[Candidate] = []
    for candidate in candidates:
        if non_overlapping and candidate.start < non_overlapping[-1].end:
            continue
        non_overlapping.append(candidate)
    return non_overlapping


def _period_spans(sentence: str) -> list[dict[str, Any]]:
    patterns = [
        ("exact_date", rf"\b\d{{1,2}}\s+(?:{MONTHS})\s+\d{{4}}\b"),
        ("quarter", rf"\b(?:first|second|third|fourth|[1-4](?:st|nd|rd|th)?)\s+quarter\s+of\s+\d{{4}}\b|\bQ[1-4]\s+\d{{4}}\b"),
        ("month_year", rf"\b(?:{MONTHS})\s+\d{{4}}\b"),
        ("year_range", r"\b(?:between\s+)?\d{4}\s*[-–]\s*\d{4}\b"),
        ("year", r"\b\d{4}\b"),
    ]
    found: list[dict[str, Any]] = []
    for kind, pattern in patterns:
        for match in re.finditer(pattern, sentence, re.IGNORECASE):
            found.append({"kind": kind, "raw": match.group(0), "start": match.start(), "end": match.end()})
    found.sort(key=lambda item: (item["start"], -(item["end"] - item["start"])))
    selected: list[dict[str, Any]] = []
    for item in found:
        if any(item["start"] >= other["start"] and item["end"] <= other["end"] for other in selected):
            continue
        selected = [other for other in selected if not (other["start"] >= item["start"] and other["end"] <= item["end"])]
        selected.append(item)
    return sorted(selected, key=lambda item: item["start"])


def _ambiguous_periods(sentence: str, explicit: list[dict[str, Any]]) -> list[str]:
    reasons: list[str] = []
    for match in re.finditer(rf"\b(?:{MONTHS})\b", sentence, re.IGNORECASE):
        if not any(item["start"] <= match.start() < item["end"] for item in explicit):
            reasons.append("month_without_explicit_year")
    vague = re.search(
        r"\b(?:today|a year earlier|so far|latest reporting period|recent months|near term|medium term|last year|previous year|same quarter of the previous year|past year)\b",
        sentence,
        re.IGNORECASE,
    )
    if vague:
        reasons.append("relative_or_vague_period:" + vague.group(0))
    return sorted(set(reasons))


def _clause(sentence: str, index: int, candidates: list[Candidate]) -> tuple[int, int]:
    start = candidates[index - 1].end if index > 0 else 0
    end = candidates[index + 1].start if index + 1 < len(candidates) else len(sentence)
    return start, end


def _metric_type(sentence: str, candidate: Candidate) -> str:
    prefix = sentence[max(0, candidate.start - 120):candidate.start]
    if re.search(r"(?:down\s+from|up\s+from|compared\s+with|compared\s+to|versus)\s*$", prefix, re.IGNORECASE):
        return "comparison_level"
    if re.search(r"(?:raise[sd]?|increased?|decreased?|rose|grew|fell|down|up)\b[^.!?]{0,90}\bby\s*$", prefix, re.IGNORECASE):
        return "change_by"
    return "level"


def _geography(sentence: str, start: int, end: int, candidate: Candidate) -> tuple[dict[str, Any] | None, list[str]]:
    clause = sentence[start:end]
    found = find_in_fields({"clause": clause}, [phrase for phrase, _ in GEOGRAPHIES])
    labels = {phrase: label for phrase, label in GEOGRAPHIES}
    unique = {labels[match.phrase] for match in found}
    clear: list[dict[str, Any]] = []
    for match in found:
        geo_start = start + match.start
        geo_end = start + match.end
        if geo_start < candidate.end:
            continue
        between = sentence[candidate.end:geo_start]
        if re.fullmatch(r"\s*(?:,\s*)?(?:and\s+)?(?:by\s+)?(?:in|for|across|to)\s+(?:the\s+)?", between, re.IGNORECASE):
            clear.append({"label": labels[match.phrase], "raw": match.text, "association": "explicit_preposition_after_value"})
    clear_labels = {item["label"] for item in clear}
    if len(unique) > 1 or len(clear_labels) > 1:
        return None, ["geography_association_ambiguous"]
    if len(unique) == 1:
        if clear:
            return clear[0], []
        match = found[0]
        return {"label": labels[match.phrase], "raw": match.text, "association": "single_explicit_geography_in_clause"}, []
    return None, ["geography_not_explicit_in_value_clause"]


def _nearest_period(periods: list[dict[str, Any]], start: int, end: int, candidate: Candidate) -> dict[str, Any] | None:
    if not periods:
        return None
    def distance(period: dict[str, Any]) -> int:
        if period["end"] <= candidate.start:
            return candidate.start - period["end"]
        if period["start"] >= candidate.end:
            return period["start"] - candidate.end
        return 0
    ordered = sorted(periods, key=distance)
    if len(ordered) > 1 and distance(ordered[0]) == distance(ordered[1]):
        return None
    return ordered[0]


def _base_record(sentence: str, candidate: Candidate) -> dict[str, Any]:
    return {
        "raw_text": candidate.raw,
        "raw_number": candidate.number,
        "normalized_value": candidate.normalized_value,
        "unit": candidate.unit,
        "scale": candidate.scale,
        "character_start": candidate.start,
        "character_end": candidate.end,
        "sentence": sentence,
        "sentence_sha256": sha256_text(sentence),
        "normalization_rule": "decimal separator resolution and explicit unit scale only; no derived indicator",
    }


def extract_numeric_facts(sentence: str) -> dict[str, list[dict[str, Any]]]:
    """Extract only explicit numbers. Ambiguity produces review, never a guess."""
    candidates = extract_candidates(sentence)
    facts: list[dict[str, Any]] = []
    review: list[dict[str, Any]] = []
    if not candidates:
        return {"facts": facts, "review": review}
    all_periods = _period_spans(sentence)
    respectively = bool(re.search(r"\brespectively\b", sentence, re.IGNORECASE))
    price_bases = re.findall(r"\b(?:current prices|constant prices|chain-linked volumes|nominal terms|real terms)\b", sentence, re.IGNORECASE)
    for index, candidate in enumerate(candidates):
        record = _base_record(sentence, candidate)
        reasons: list[str] = []
        if candidate.error:
            reasons.append(candidate.error)
        if respectively:
            reasons.append("respectively_mapping_requires_human_review")
        if len(price_bases) > 1:
            reasons.append("multiple_price_bases_require_human_mapping")
        start, end = _clause(sentence, index, candidates)
        clause = sentence[start:end]
        clause_periods = [period for period in all_periods if period["start"] >= start and period["end"] <= end]
        ambiguous = _ambiguous_periods(clause, clause_periods)
        metric_type = _metric_type(sentence, candidate)
        reference = None
        comparison = None
        if metric_type == "change_by":
            if len(all_periods) != 2:
                reasons.append("change_requires_exactly_two_explicit_periods")
            # Word order alone does not prove which period is the baseline.
            # Keep every change magnitude in review rather than guessing direction.
            reasons.append("change_period_direction_requires_human_review")
            if ambiguous:
                reasons.extend(ambiguous)
        else:
            if ambiguous:
                reasons.extend(ambiguous)
            if len(clause_periods) > 1:
                reasons.append("multiple_periods_require_human_mapping")
            reference = _nearest_period(clause_periods, start, end, candidate)
            if reference is None:
                reasons.append("reference_period_not_explicit" if metric_type == "level" else "comparison_period_not_explicit")
            if metric_type == "comparison_level" and reference is not None:
                comparison = reference
                reference = None
        geography, geography_reasons = _geography(sentence, start, end, candidate)
        reasons.extend(geography_reasons)
        record["metric_type"] = metric_type
        record["reference_period"] = reference["raw"] if reference else None
        record["comparison_period"] = comparison["raw"] if comparison else None
        record["geography"] = geography["label"] if geography else None
        record["geography_raw"] = geography["raw"] if geography else None
        record["geography_association"] = geography["association"] if geography else None
        if reasons:
            record["status"] = "review"
            record["reasons"] = sorted(set(reasons))
            review.append(record)
        else:
            record["status"] = "source_bound"
            facts.append(record)
    return {"facts": facts, "review": review}
