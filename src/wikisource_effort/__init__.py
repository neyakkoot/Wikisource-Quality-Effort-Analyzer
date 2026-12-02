"""Wikisource quality and effort assessment."""
from .scoring import RevisionAssessment, analyze_revision
__all__ = ["RevisionAssessment", "analyze_revision"]
