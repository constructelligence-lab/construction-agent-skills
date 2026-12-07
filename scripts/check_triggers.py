#!/usr/bin/env python3
"""Check that skill descriptions carry the words people actually use. Standard library only.

An agent decides whether to load a skill from its name and description alone, so a description that does
not contain the user's vocabulary is a skill that never runs. This check ranks every skill against each
query in evals/triggers.jsonl by word overlap (BM25 over name + description) and reports where the
expected skill does not come in the top N.

This is a lexical proxy, not a model evaluation: it catches descriptions that are missing trigger words,
and it cannot tell you how a particular model will behave. To test a model, run the same queries through
your agent and compare the skill it loads. evals/README.md explains how.

Usage:
  python3 scripts/check_triggers.py [--top 3] [--min-pass 0.9] [--verbose]
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_index as bi  # noqa: E402

STOP = set("""a an and are as at be but by can do does for from get got has have help how i in into is it its
make me my need of on or our out should so than that the their them then there these this to us use we
what when which who why will with would you your up""".split())


def words(text: str) -> list[str]:
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    out = []
    for t in tokens:
        if t in STOP or len(t) < 2:
            continue
        # crude stemming so "clashes" meets "clash" and "drawings" meets "drawing"
        for suffix in ("ing", "es", "s"):
            if t.endswith(suffix) and len(t) - len(suffix) >= 3:
                t = t[: -len(suffix)]
                break
        out.append(t)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--top", type=int, default=3)
    parser.add_argument("--min-pass", type=float, default=0.9, help="share of queries that must pass")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    entries = bi.load_skills()
    docs = {e["name"]: words(e["name"].replace("-", " ") + " " + e["description"]) for e in entries}
    n = len(docs)
    avg = sum(len(d) for d in docs.values()) / n
    df = Counter(t for d in docs.values() for t in set(d))
    tf = {name: Counter(d) for name, d in docs.items()}

    def score(query: list[str], name: str) -> float:
        k1, b, total = 1.5, 0.75, 0.0
        for t in query:
            if t not in tf[name]:
                continue
            idf = math.log(1 + (n - df[t] + 0.5) / (df[t] + 0.5))
            f = tf[name][t]
            total += idf * f * (k1 + 1) / (f + k1 * (1 - b + b * len(docs[name]) / avg))
        return total

    cases = [json.loads(line) for line in (ROOT / "evals" / "triggers.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    positives = [c for c in cases if c["expected"]]
    unknown = {c["expected"] for c in positives} - set(docs)
    if unknown:
        print(f"FAIL: evals refer to unknown skills: {sorted(unknown)}")
        return 1
    untested = set(docs) - {c["expected"] for c in positives}
    if untested:
        print(f"FAIL: skills with no trigger queries: {sorted(untested)}")
        return 1

    misses = []
    for case in positives:
        q = words(case["query"])
        ranked = sorted(docs, key=lambda name: -score(q, name))
        rank = ranked.index(case["expected"]) + 1
        if rank > args.top:
            misses.append((case["query"], case["expected"], rank, ranked[:3]))
        elif args.verbose:
            print(f"ok   #{rank} {case['expected']:<38} {case['query']}")

    passed = len(positives) - len(misses)
    share = passed / len(positives)
    for query, expected, rank, top in misses:
        print(f"MISS #{rank:<2} {expected:<38} {query}\n         top 3: {', '.join(top)}")
    print(f"\n{passed}/{len(positives)} queries rank the expected skill in the top {args.top} ({share:.0%}); "
          f"minimum {args.min_pass:.0%}. Lexical proxy, not a model evaluation.")
    return 0 if share >= args.min_pass else 1


if __name__ == "__main__":
    sys.exit(main())
