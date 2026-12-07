"""Validate reviews, render them into journal entries, and rebuild all stats.

Idempotent: every run rebuilds data/ and PROGRESS.md from reviews/*.json,
so the JSON reviews are the single source of truth.
"""
from __future__ import annotations

import csv
import datetime as dt
import json
import re
import sys
from collections import Counter, defaultdict

from common import (DATA, JOURNAL, MARKER, REVIEWS, ROOT, SEVERITIES, TAGS,
                    entry_text, load_curriculum, load_units, parse_entry, word_count)

CURRICULUM = load_curriculum()
UNITS = load_units()


# ---------- validation ----------
def validate(review: dict, name: str) -> list[str]:
    errs = []
    for key in ("day", "target_uses", "target_errors", "corrections", "corrected_text",
                "vocab", "strengths", "takeaway"):
        if key not in review:
            errs.append(f"{name}: missing '{key}'")
    if errs:
        return errs
    if review["day"] not in CURRICULUM:
        errs.append(f"{name}: day {review['day']} not in curriculum")
    if not (0 <= review["target_errors"] <= max(review["target_uses"], 0)):
        errs.append(f"{name}: target_errors must be between 0 and target_uses")
    for i, c in enumerate(review["corrections"]):
        for key in ("incorrect", "correct", "why", "tag", "severity"):
            if key not in c:
                errs.append(f"{name}: correction {i} missing '{key}'")
        if c.get("tag") not in TAGS:
            errs.append(f"{name}: correction {i} has unknown tag {c.get('tag')!r}")
        if c.get("severity") not in SEVERITIES:
            errs.append(f"{name}: correction {i} has unknown severity {c.get('severity')!r}")
    return errs


def load_reviews() -> list[dict]:
    reviews, problems = [], []
    for path in sorted(REVIEWS.glob("day-*.json")):
        try:
            r = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            problems.append(f"{path.name}: invalid JSON ({e})")
            continue
        problems += validate(r, path.name)
        reviews.append(r)
    if problems:
        print("Review validation failed:\n  " + "\n  ".join(problems), file=sys.stderr)
        sys.exit(1)
    return sorted(reviews, key=lambda r: r["day"])


# ---------- per-entry enrichment ----------
def enrich(reviews: list[dict]) -> None:
    """Attach date, words and unit info from the entry file and curriculum."""
    for r in reviews:
        cur = CURRICULUM[r["day"]]
        r["unit"], r["focus"] = cur["unit"], cur["focus"]
        path = JOURNAL / f"day-{r['day']:03d}.md"
        r["date"], r["words"] = "", 0
        if path.exists():
            meta, body, _ = parse_entry(path)
            r["date"] = meta.get("date", "")
            r["words"] = word_count(entry_text(body))
        n = len([c for c in r["corrections"] if c["severity"] != "style"])
        r["errors"] = n
        r["err_per_100"] = round(100 * n / r["words"], 1) if r["words"] else None


# ---------- render review into the entry ----------
def esc(s: str) -> str:
    return s.replace("|", "\\|").replace("\n", " ")


def render_review(r: dict) -> str:
    out = [MARKER, "", f"## 🔍 Corrections — {r['focus']}", ""]
    if r["corrections"]:
        out += ["| ❌ Incorrect | ✅ Correct | 💡 Why | Tag |", "|---|---|---|---|"]
        for c in r["corrections"]:
            mark = " 🎯" if c.get("is_target") else ""
            sev = " *(style)*" if c["severity"] == "style" else ""
            out.append(f"| {esc(c['incorrect'])} | {esc(c['correct'])} | {esc(c['why'])}{sev} | `{c['tag']}`{mark} |")
    else:
        out.append("Aucune erreur. Parfait ! 🎉")
    acc = (f"{r['target_uses'] - r['target_errors']}/{r['target_uses']}" if r["target_uses"] else "0 uses")
    out += ["", f"**Errors:** {r['errors']} · **Words:** {r['words']} · "
                f"**Target structure:** {acc} correct", ""]
    out += ["## ✅ Texte corrigé", "", r["corrected_text"].strip(), ""]
    out += ["## 💪 Points forts", ""] + [f"- {s}" for s in r["strengths"]] + [""]
    out += ["## 📚 Vocabulaire à essayer", "", "| Mot | Sens | Exemple |", "|---|---|---|"]
    out += [f"| **{esc(v['word'])}** | {esc(v.get('meaning', ''))} | *{esc(v.get('example', ''))}* |" for v in r["vocab"]]
    out += ["", "## 📌 À retenir", "", f"> {r['takeaway']}", ""]
    if r.get("prompt_followed") is False:
        out += ["⚠️ *The text doesn't really answer today's prompt.*", ""]
    return "\n".join(out)


def write_entries(reviews: list[dict]) -> None:
    for r in reviews:
        path = JOURNAL / f"day-{r['day']:03d}.md"
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        head = text.split(MARKER, 1)[0].rstrip() + "\n\n"
        head = re.sub(r"^(---\s*\n.*?)(\n---)", lambda m: m.group(1) if "reviewed:" in m.group(1)
                      else m.group(1) + "\nreviewed: true" + m.group(2), head, count=1, flags=re.S)
        path.write_text(head + render_review(r), encoding="utf-8")


# ---------- data files ----------
def write_data(reviews: list[dict]) -> dict:
    with open(DATA / "errors.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["day", "date", "unit", "focus", "tag", "severity", "is_target", "incorrect", "correct", "why"])
        for r in reviews:
            for c in r["corrections"]:
                w.writerow([r["day"], r["date"], r["unit"], r["focus"], c["tag"], c["severity"],
                            bool(c.get("is_target")), c["incorrect"], c["correct"], c["why"]])

    seen = set()
    with open(DATA / "vocab.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["day", "word", "meaning", "example"])
        for r in reviews:
            for v in r["vocab"]:
                key = v["word"].strip().lower()
                if key not in seen:
                    seen.add(key)
                    w.writerow([r["day"], v["word"], v.get("meaning", ""), v.get("example", "")])

    topics = {}
    for u in UNITS:
        rs = [r for r in reviews if r["unit"] == u["unit"]]
        uses = sum(r["target_uses"] for r in rs)
        errs = sum(r["target_errors"] for r in rs)
        acc = round(100 * (uses - errs) / uses) if uses else None
        topics[u["unit"]] = {"focus": u["focus"], "entries": len(rs), "uses": uses,
                             "errors": errs, "accuracy": acc, "status": status(acc)}
    (DATA / "topics.json").write_text(json.dumps(topics, ensure_ascii=False, indent=1), encoding="utf-8")
    return topics


def status(acc: int | None) -> str:
    if acc is None:
        return "⚪"
    return "🟢" if acc >= 85 else "🟡" if acc >= 60 else "🔴"


# ---------- PROGRESS.md ----------
def streak(reviews: list[dict]) -> int:
    dates = sorted({r["date"] for r in reviews if re.match(r"\d{4}-\d{2}-\d{2}$", r["date"])}, reverse=True)
    if not dates:
        return 0
    n, prev = 1, dt.date.fromisoformat(dates[0])
    for d in dates[1:]:
        d = dt.date.fromisoformat(d)
        if (prev - d).days == 1:
            n, prev = n + 1, d
        else:
            break
    return n


def write_progress(reviews: list[dict], topics: dict) -> None:
    done = len(reviews)
    total_err = sum(r["errors"] for r in reviews)
    words = sum(r["words"] for r in reviews)
    rate = round(100 * total_err / words, 1) if words else 0
    out = ["# 📈 Progress", "", "*Generated automatically after each review. Do not edit by hand.*", "",
           "| Days done | Current streak | Words written | Errors | Errors per 100 words |",
           "|---|---|---|---|---|",
           f"| **{done}** / 100 | 🔥 {streak(reviews)} day{"s" if streak(reviews) != 1 else ""} | {words:,} | {total_err} | {rate} |", ""]

    # Trend chart
    pts = [r for r in reviews if r["err_per_100"] is not None][-30:]
    if len(pts) >= 2:
        out += ["## Errors per 100 words (last 30 entries)", "", "```mermaid", "xychart-beta",
                "    x-axis [" + ", ".join(str(r["day"]) for r in pts) + "]",
                "    y-axis \"errors / 100 words\"",
                "    line [" + ", ".join(str(r["err_per_100"]) for r in pts) + "]", "```", ""]

    # Areas for improvement: tag counts, last 7 entries vs the 7 before
    last7 = reviews[-7:]
    prev7 = reviews[-14:-7]
    c_all = Counter(c["tag"] for r in reviews for c in r["corrections"] if c["severity"] != "style")
    c_last = Counter(c["tag"] for r in last7 for c in r["corrections"] if c["severity"] != "style")
    c_prev = Counter(c["tag"] for r in prev7 for c in r["corrections"] if c["severity"] != "style")
    if c_all:
        out += ["## 🎯 Areas for improvement", "",
                "| Tag | What it covers | All time | Last 7 entries | Trend |", "|---|---|---|---|---|"]
        for tag, n in c_all.most_common():
            a, b = c_last[tag], c_prev[tag]
            trend = "—" if not prev7 else ("⬇️ better" if a < b else "⬆️ worse" if a > b else "➡️ same")
            out.append(f"| `{tag}` | {TAGS[tag]} | {n} | {a} | {trend} |")
        out.append("")

    # Grammar confidence
    out += ["## 🧠 Grammar confidence", "",
            "Accuracy = correct uses of the unit's target structure ÷ all uses. 🟢 ≥ 85% · 🟡 60–84% · 🔴 < 60% · ⚪ not started", "",
            "| # | Unit | Entries | Uses | Accuracy | |", "|---|---|---|---|---|---|"]
    for u, t in topics.items():
        acc = f"{t['accuracy']}%" if t["accuracy"] is not None else "—"
        out.append(f"| {u} | {t['focus']} | {t['entries']} | {t['uses']} | {acc} | {t['status']} |")
    out.append("")

    # Recurring mistakes: same correct form appearing 2+ times
    rep = Counter(c["correct"].strip().lower() for r in reviews for c in r["corrections"])
    repeats = [k for k, n in rep.items() if n >= 2]
    if repeats:
        out += ["## 🔁 Mistakes you've made more than once", ""]
        out += [f"- **{k}** ({rep[k]}×)" for k in repeats[:10]] + [""]

    # Recent vocab & takeaways
    recent_vocab = [(r["day"], v) for r in reviews[-5:] for v in r["vocab"]]
    if recent_vocab:
        out += ["## 📚 Recent vocabulary", "", "| Day | Word | Meaning |", "|---|---|---|"]
        out += [f"| {d} | **{esc(v['word'])}** | {esc(v.get('meaning', ''))} |" for d, v in recent_vocab] + [""]
        out += ["Full list: [`data/vocab.csv`](data/vocab.csv)", ""]
    if reviews:
        out += ["## 📌 Latest takeaways", ""]
        out += [f"- **Day {r['day']}:** {r['takeaway']}" for r in reviews[-5:][::-1]] + [""]

    (ROOT / "PROGRESS.md").write_text("\n".join(out), encoding="utf-8")


def tick_readme(reviews: list[dict]) -> None:
    path = ROOT / "README.md"
    text = path.read_text(encoding="utf-8")
    for r in reviews:
        text = text.replace(f"| **{r['day']}** | ⬜ |", f"| **{r['day']}** | ✅ |")
    path.write_text(text, encoding="utf-8")


def main() -> None:
    reviews = load_reviews()
    enrich(reviews)
    write_entries(reviews)
    topics = write_data(reviews)
    write_progress(reviews, topics)
    tick_readme(reviews)
    print(f"Built stats from {len(reviews)} review(s).")


if __name__ == "__main__":
    main()
