"""Write a weekly quiz (Markdown) built from your own recent mistakes.

Prints the issue body to stdout. Exits with code 3 if there's nothing to quiz on.
"""
import csv
import random
import sys
from collections import Counter

from common import DATA, TAGS

LOOKBACK_DAYS = 14   # journal days, not calendar days
MAX_ITEMS = 8

rows = list(csv.DictReader(open(DATA / "errors.csv", encoding="utf-8"))) if (DATA / "errors.csv").exists() else []
rows = [r for r in rows if r["severity"] != "style"]
if not rows:
    sys.exit(3)

latest = max(int(r["day"]) for r in rows)
recent = [r for r in rows if int(r["day"]) > latest - LOOKBACK_DAYS]
tags = Counter(r["tag"] for r in recent)

# Weight towards your most frequent tags, one item per distinct mistake
seen, pool = set(), []
for tag, _ in tags.most_common():
    for r in recent:
        key = r["correct"].lower()
        if r["tag"] == tag and key not in seen:
            seen.add(key)
            pool.append(r)
items = pool[:MAX_ITEMS]
random.shuffle(items)

out = ["Fix each sentence fragment, then open the answer to check. Close this issue when you're done.", "",
       "**Your most frequent error types (last 2 weeks):** " +
       ", ".join(f"`{t}` {TAGS[t].lower()} ({n})" for t, n in tags.most_common(3)), ""]
for i, r in enumerate(items, 1):
    out += [f"### {i}. ~~{r['incorrect']}~~ → ?", f"*Day {r['day']} · {r['focus']}*", "",
            "<details><summary>Answer</summary>", "", f"**{r['correct']}** — {r['why']}", "", "</details>", ""]
print("\n".join(out))
