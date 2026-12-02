"""Command-line entry point for a before/after revision JSON file."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .scoring import analyze_revision


def main() -> None:
    parser = argparse.ArgumentParser(description="Assess one Wikisource text revision")
    parser.add_argument("input", type=Path, help="JSON containing old_text and new_text")
    args = parser.parse_args()
    payload = json.loads(args.input.read_text(encoding="utf-8"))
    result = analyze_revision(
        payload["old_text"],
        payload["new_text"],
        status_changed_to_green=payload.get("status_changed_to_green", False),
        reverted=payload.get("reverted", False),
    )
    print(json.dumps(result.to_dict(), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
