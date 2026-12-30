from __future__ import annotations

import re
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Iterable

from .util import normalize_space, sha256_text


EUROPEAN_CONTEXT_PHRASES = [
    "European Union",
    "European Commission",
    "European Parliament",
    "Council of the European Union",
    "European Council",
    "European Economic Area",
    "European Research Area",
    "Horizon Europe",
    "European Defence Fund",
    "European Peace Facility",
    "Ukraine Facility",
    "Moldova Reform and Growth Facility",
    "euro area",
    "Member States",
    "Europe",
    "EU",
    "EEA",
    "Belgium", "Bulgaria", "Czechia", "Denmark", "Germany", "Estonia", "Ireland",
    "Greece", "Spain", "France", "Croatia", "Italy", "Cyprus", "Latvia", "Lithuania",
    "Luxembourg", "Hungary", "Malta", "Netherlands", "Austria", "Poland", "Portugal",
    "Romania", "Slovenia", "Slovakia", "Finland", "Sweden", "Ukraine", "Moldova",
]


@dataclass(frozen=True)
class PhraseMatch:
    phrase: str
    field: str
    text: str
    start: int
    end: int

    def as_dict(self) -> dict[str, Any]:
        return {
            "phrase": self.phrase,
            "field": self.field,
            "matched_text": self.text,
            "start": self.start,
            "end": self.end,
        }


@lru_cache(maxsize=1024)
def phrase_pattern(phrase: str) -> re.Pattern[str]:
    pieces = [re.escape(piece) for piece in re.split(r"\s+", phrase.strip()) if piece]
    body = r"\s+".join(pieces)
    return re.compile(r"(?<![\w])" + body + r"(?![\w])", re.IGNORECASE | re.UNICODE)


def find_phrase(text: str, phrase: str, field: str) -> list[PhraseMatch]:
    return [
        PhraseMatch(phrase=phrase, field=field, text=match.group(0), start=match.start(), end=match.end())
        for match in phrase_pattern(phrase).finditer(text or "")
    ]


def find_in_fields(fields: dict[str, str], phrases: Iterable[str]) -> list[PhraseMatch]:
    matches: list[PhraseMatch] = []
    for field, text in fields.items():
        for phrase in phrases:
            matches.extend(find_phrase(text, phrase, field))
    return matches


def group_matches(fields: dict[str, str], groups: list[list[str]]) -> tuple[bool, list[list[PhraseMatch]]]:
    per_group: list[list[PhraseMatch]] = []
    for group in groups:
        matches = find_in_fields(fields, group)
        if not matches:
            return False, per_group
        per_group.append(matches)
    return True, per_group


def groups_present(fields: dict[str, str], groups: list[list[str]]) -> bool:
    """Fast boolean prefilter with the same phrase boundaries as group_matches."""
    for group in groups:
        if not any(
            phrase_pattern(phrase).search(text or "")
            for text in fields.values()
            for phrase in group
        ):
            return False
    return True


def groups_match_in_text(text: str, field: str, groups: list[list[str]]) -> tuple[bool, list[PhraseMatch]]:
    all_matches: list[PhraseMatch] = []
    for group in groups:
        matches = find_in_fields({field: text}, group)
        if not matches:
            return False, []
        all_matches.extend(matches)
    return True, all_matches


def sentence_spans(text: str) -> list[tuple[int, int]]:
    text = text or ""
    if not text:
        return []
    boundaries = [0]
    for match in re.finditer(r"[.!?][\"'”’']?(?=\s+[A-Z0-9€;$“\"'])", text):
        end = match.end()
        while end < len(text) and text[end].isspace():
            end += 1
        boundaries.append(end)
    boundaries.append(len(text))
    spans = []
    for start, end in zip(boundaries, boundaries[1:]):
        while start < end and text[start].isspace():
            start += 1
        while end > start and text[end - 1].isspace():
            end -= 1
        if start < end:
            spans.append((start, end))
    return spans


def matched_sentence_quotes(fields: dict[str, str], groups: list[list[str]], *, maximum: int = 5) -> tuple[list[dict[str, Any]], bool, bool]:
    """Return exact normalized substrings, whether one sentence has all groups, and truncation.

    Complete sentences are preferred. Partial sentences are returned only when no
    single sentence satisfies every group, so review still has inspectable evidence.
    """
    complete_quotes: list[dict[str, Any]] = []
    partial_quotes: list[dict[str, Any]] = []
    for field, text in fields.items():
        if not text:
            continue
        for start, end in sentence_spans(text):
            sentence = text[start:end]
            complete, _ = groups_match_in_text(sentence, field, groups)
            any_matches = find_in_fields({field: sentence}, [phrase for group in groups for phrase in group])
            if not any_matches:
                continue
            quote = {
                "field": field,
                "quote": sentence,
                "quote_sha256": sha256_text(sentence),
                "normalization": "html-text-v1",
                "character_start": start,
                "character_end": end,
                "all_required_groups_in_quote": complete,
                "matched_phrases": [match.as_dict() for match in any_matches],
                "source_substring_verified": sentence in text,
            }
            (complete_quotes if complete else partial_quotes).append(quote)
    all_in_one = bool(complete_quotes)
    selected = complete_quotes if complete_quotes else partial_quotes
    truncated = len(selected) > maximum
    return selected[:maximum], all_in_one, truncated


def context_matches(fields: dict[str, str], phrases: Iterable[str] = EUROPEAN_CONTEXT_PHRASES) -> list[PhraseMatch]:
    return find_in_fields(fields, phrases)


def flatten_matches(groups: list[list[PhraseMatch]]) -> list[dict[str, Any]]:
    return [match.as_dict() for group in groups for match in group]


def normalized_evidence_text(value: str) -> str:
    return normalize_space(value)
