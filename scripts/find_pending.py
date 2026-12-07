"""Print `files=<space-separated entries>` for journal entries that have text but no review yet.

Used by the workflow as: python scripts/find_pending.py >> "$GITHUB_OUTPUT"
"""
from common import JOURNAL, entry_day, entry_text, parse_entry, review_path

pending = []
for path in sorted(JOURNAL.glob("day-*.md")):
    day = entry_day(path)
    if day is None or review_path(day).exists():
        continue
    _, body, _ = parse_entry(path)
    if entry_text(body):
        pending.append(f"journal/{path.name}")

print("files=" + " ".join(pending))
