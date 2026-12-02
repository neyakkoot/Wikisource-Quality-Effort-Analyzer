# Wikisource Quality & Effort Analyzer

A language-aware, revision-history-based tool to assess Wikisource contributor effort and proofreading quality beyond page-status colours.

## Core principle

**The final page colour does not determine who receives credit.** Every editor is assessed against the revision immediately before their edit. Word-level corrections, OCR repair candidates, and structural improvements are counted separately. Status changes (including marking a page green) do not earn automatic points.

## Prototype features

- Tamil-aware candidate detection for separated-word corrections such as `அவர் கள்` → `அவர்கள்`.
- Tamil token change counts as a conservative proxy for proofreading/OCR corrections.
- Wiki markup addition counts, with caps to reduce score farming.
- Zero points for whitespace-only changes and revisions marked as reverted.
- Transparent score breakdown and confidence notes.
- No conversion of elapsed timestamp gaps into working-time points.

## Quick start

Python 3.10 or newer is required.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -e ".[dev]"
pytest
python -m wikisource_effort.cli examples/tamil_revision.json
```

## Project structure

- `src/wikisource_effort/`: scoring engine and CLI
- `tests/`: regression tests
- `docs/SCORING.md`: scoring policy and limitations
- `examples/`: synthetic revision examples

## Important limitations

This is an initial local prototype. It does not yet retrieve live MediaWiki revision histories. Automated token changes are not guaranteed to be OCR or spelling corrections, and joined-word detections are candidates requiring contextual/lexical review. Production use needs multi-revision attribution, revert detection, language-specific validation, human evaluation, and an appeal process.

See [docs/SCORING.md](docs/SCORING.md) before using scores in contests or public rankings.
