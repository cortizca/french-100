"""Shared helpers for the 100 Jours de Français pipeline."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JOURNAL = ROOT / "journal"
REVIEWS = ROOT / "reviews"
DATA = ROOT / "data"
MARKER = "<!-- REVIEW -->"
PLACEHOLDER = "Écris ici 6–8 phrases."

TAGS = {
    "GENRE": "Noun gender, le/la/un/une",
    "ACCORD": "Adjective & past participle agreement",
    "TEMPS": "Tense or mood",
    "CONJ": "Verb form",
    "PRÉP": "Prepositions",
    "ART": "Articles, partitives, de",
    "PRON": "Pronouns",
    "LEX": "Word choice, anglicisms",
    "ORTH": "Spelling & accents",
    "SYNT": "Word order, structure",
}
SEVERITIES = {"major", "minor", "style"}


def load_curriculum() -> dict[int, dict]:
    data = json.loads((DATA / "curriculum.json").read_text(encoding="utf-8"))
    return {d["day"]: d for d in data["days"]}


def load_units() -> list[dict]:
    return json.loads((DATA / "curriculum.json").read_text(encoding="utf-8"))["units"]


def parse_entry(path: Path) -> tuple[dict, str, str]:
    """Return (front_matter, body_above_marker, full_text)."""
    text = path.read_text(encoding="utf-8")
    meta: dict = {}
    body = text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body = text[m.end():]
    body = body.split(MARKER, 1)[0]
    return meta, body, text


def entry_text(body: str) -> str:
    """The learner's own writing: the 'Mon texte' section without headings or placeholder."""
    lines = []
    for line in body.splitlines():
        if line.startswith("#") or PLACEHOLDER in line:
            continue
        lines.append(line)
    return "\n".join(lines).strip()


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-zÀ-ÿœŒæÆ]+(?:['’][A-Za-zÀ-ÿœŒæÆ]+)?", text))


def entry_day(path: Path) -> int | None:
    meta, _, _ = parse_entry(path)
    try:
        return int(meta.get("day", ""))
    except ValueError:
        m = re.search(r"day-(\d+)", path.name)
        return int(m.group(1)) if m else None


def review_path(day: int) -> Path:
    return REVIEWS / f"day-{day:03d}.json"
