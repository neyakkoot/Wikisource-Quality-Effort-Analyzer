# Scoring policy

## Principles

1. **No colour leaderboard.** ProofreadPage status levels are contextual metadata only; changing a page to green earns no automatic contributor points.
2. **Revision-level attribution.** Compare each revision with its immediate predecessor and attribute the observed change to that revision's editor.
3. **Quality over activity.** Avoid rewarding repeated edits, whitespace churn, or reverted changes.
4. **Transparent uncertainty.** Detection counts are candidates, not claims that every change is a correct OCR repair.
5. **No time guessing.** The interval between save timestamps is not active working time.

## Prototype weights

| Signal | Weight | Notes |
|---|---:|---|
| Tamil separated-word joining candidate | 5 points | Example: `அவர் கள்` → `அவர்கள்`; context review needed |
| Changed Tamil token | 1 point | Candidate proxy for character/OCR/spelling repair; capped |
| Added wiki markup marker | 1 point | Capped; semantic usefulness not yet verified |
| Whitespace-only change | 0 | Excluded |
| Reverted revision | 0 positive points | Production system should maintain an auditable reversal chain |
| Page status changed to green | 0 | Prevents final validator from taking credit for prior editors' work |

These weights are illustrative and are not yet empirically validated. The prototype reports a candidate score, not an authoritative measure of human effort.

## Attribution example

- Revision 1: Editor A corrects many OCR errors while the page remains yellow. The diff credit belongs to A.
- Revision 2: Editor B makes a few final corrections and marks the page green. B receives credit for their actual textual changes, not for A's earlier work or the status colour.

## Production requirements

- Retrieve revisions and user identities through MediaWiki API.
- Compare every revision in chronological order, not only the latest state.
- Identify undo/revert events and later superseded changes.
- Add language-specific tokenizers, dictionaries, OCR confusion sets, and book-scan context.
- Evaluate detections against a human-annotated benchmark with precision/recall.
- Allow community review, transparent explanations, and appeals before rankings are published.
