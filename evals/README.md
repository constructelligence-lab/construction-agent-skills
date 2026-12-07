# Trigger evals

An agent loads a skill only if the request matches the skill's `name` and `description`. These evals check
that the descriptions carry the words people actually use.

`triggers.jsonl` has one line per request: the `query`, and the skill that `expected` should handle it.
Queries with `"expected": null` are unrelated requests that should load no construction skill.

## The CI check (lexical)

```bash
python3 scripts/check_triggers.py            # expected skill in the top 3 for at least 90% of queries
python3 scripts/check_triggers.py --top 1    # stricter
python3 scripts/check_triggers.py --verbose  # show every query and its rank
```

It ranks every skill against each query by word overlap (BM25 over name and description). It is a proxy:
it catches a description that is missing its trigger words, and it says nothing about how a particular
model behaves. It also fails if a skill has no queries, so every new skill must add at least two.

On 2026-12-07, with the hand-written descriptions, 85 of 86 queries ranked the expected skill first. The
original generated descriptions ranked 49 of 56 first, on the same queries for the 28 skills that existed
then. The queries were written by the same people who wrote the descriptions, so treat this as a
regression guard, not an independent benchmark. Queries from real users are the most useful contribution
you can make here.

## Testing a real model

Run each query through your agent with the skills installed, and record which skill it loads. With
Claude Code, for example:

```bash
while IFS= read -r line; do
  query=$(python3 -c 'import json,sys; print(json.loads(sys.argv[1])["query"])' "$line")
  claude -p "$query" --output-format stream-json --verbose 2>/dev/null \
    | grep -o '"skill":"[a-z0-9-]*"' | head -1
done < evals/triggers.jsonl
```

The exact output format depends on your agent and version; adapt the extraction. Please share the results
in an issue, with the model and version, so descriptions can be improved where a model misses.

## Adding queries

Add lines to `triggers.jsonl`. Write them the way a site manager, estimator or architect would type them,
including abbreviations (RFI, ITP, EOT, O&M, BOQ) and regional terms (snag list, punch list; programme,
schedule).
