"""Compare scores with your own labels (1 = good match, 0 = poor)."""
import csv

from matcher import match_score

rows = list(csv.DictReader(open("data/pairs.csv", encoding="utf-8")))
scores = {0: [], 1: []}
for r in rows:
    s = match_score(r["resume"], r["job"])
    scores[int(r["label"])].append(s)
    print(r["label"], s, r["job"][:50])
wins = sum((g > b) + 0.5 * (g == b) for g in scores[1] for b in scores[0])
print(f"Good ranked above poor: {wins / (len(scores[1]) * len(scores[0])):.0%}")
