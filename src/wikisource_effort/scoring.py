"""Conservative diff-based scoring for Wikisource text revisions.

This module deliberately does not score ProofreadPage colour or elapsed time.
The output is an exploratory candidate score, not a validated measure of effort.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from difflib import SequenceMatcher
import re
from typing import Any

TAMIL_RANGE = r"\u0B80-\u0BFF"
TAMIL_TOKEN_RE = re.compile(rf"[{TAMIL_RANGE}]+", re.UNICODE)
TAMIL_PAIR_RE = re.compile(rf"([{TAMIL_RANGE}]+)\s+([{TAMIL_RANGE}]+)", re.UNICODE)
WIKI_MARKERS = ("<poem>", "</poem>", "<center>", "</center>", "<br", "{{", "}}", "==")


@dataclass
class RevisionAssessment:
    joined_word_candidates: int = 0
    changed_tamil_tokens: int = 0
    markup_additions: int = 0
    whitespace_only_changes: bool = False
    reverted: bool = False
    candidate_score: float = 0.0
    confidence: str = "low"
    notes: list[str] | None = None

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _joined_word_candidates(old_text: str, new_text: str) -> int:
    """Count possible joins when split components form a token in new text.

    Production must use context and a language dictionary to reduce false
    positives. The result is explicitly a candidate count.
    """
    old_pairs = set(TAMIL_PAIR_RE.findall(old_text))
    new_tokens = set(TAMIL_TOKEN_RE.findall(new_text))
    return sum(1 for left, right in old_pairs if left + right in new_tokens)


def _changed_tamil_tokens(old_text: str, new_text: str) -> int:
    old_tokens = TAMIL_TOKEN_RE.findall(old_text)
    new_tokens = TAMIL_TOKEN_RE.findall(new_text)
    matcher = SequenceMatcher(a=old_tokens, b=new_tokens, autojunk=False)
    changed = 0
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag in {"replace", "delete", "insert"}:
            changed += max(i2 - i1, j2 - j1)
    return changed


def _markup_additions(old_text: str, new_text: str) -> int:
    old_count = sum(old_text.count(marker) for marker in WIKI_MARKERS)
    new_count = sum(new_text.count(marker) for marker in WIKI_MARKERS)
    return max(0, new_count - old_count)


def analyze_revision(
    old_text: str,
    new_text: str,
    *,
    status_changed_to_green: bool = False,
    reverted: bool = False,
) -> RevisionAssessment:
    """Score one revision against its immediate predecessor.

    status_changed_to_green is accepted for clarity but never affects score.
    """
    del status_changed_to_green
    if not isinstance(old_text, str) or not isinstance(new_text, str):
        raise TypeError("old_text and new_text must both be strings")

    if old_text == new_text:
        return RevisionAssessment(
            reverted=reverted,
            notes=["No text changes detected; page status does not earn points."],
        )

    whitespace_only = re.sub(r"\s+", "", old_text) == re.sub(r"\s+", "", new_text)
    joined = _joined_word_candidates(old_text, new_text)
    token_changes = _changed_tamil_tokens(old_text, new_text)
    markup = _markup_additions(old_text, new_text)

    score = min(joined, 20) * 5.0
    score += min(token_changes, 100) * 1.0
    score += min(markup, 20) * 1.0
    notes = [
        "Joined-word counts are candidates and require contextual/lexical review.",
        "Changed-token counts do not prove every edit corrected OCR or spelling.",
        "Page status colour and elapsed time do not contribute to this score.",
    ]
    if whitespace_only:
        score = 0.0
        notes.append("Whitespace-only revision: no positive points awarded.")
    if reverted:
        score = 0.0
        notes.append("Revision marked as reverted: positive points withheld.")

    confidence = "medium" if (joined or token_changes or markup) else "low"
    if whitespace_only or reverted:
        confidence = "high"

    return RevisionAssessment(
        joined_word_candidates=joined,
        changed_tamil_tokens=token_changes,
        markup_additions=markup,
        whitespace_only_changes=whitespace_only,
        reverted=reverted,
        candidate_score=round(score, 2),
        confidence=confidence,
        notes=notes,
    )
