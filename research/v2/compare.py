"""Reproduce paired comparisons. Python 3, standard library only."""
import csv
from pathlib import Path

with Path(__file__).with_name("runs.csv").open() as src:
    rows = list(csv.DictReader(src))
groups = {}
for r in rows:
    key = (r["arm"], r["task_id"], int(r["attempt"]))
    assert key not in groups
    groups[key] = tuple(int(r[k]) for k in ("input_tokens", "cache_read_tokens", "output_tokens"))
expected = {(f"g{i}-{a}", f"g{i}t{j}", k) for i in (1, 2) for a in "abcd"
            for j in range(1, 9) for k in (1, 2)}
assert set(groups) == expected

for line, left, right in [(1, "a", "b"), (1, "c", "d"), (2, "c", "d")]:
    def cost(arm, task, cache, output):
        total = 0
        for attempt in (1, 2):
            x, y, z = groups[f"g{line}-{arm}", f"g{line}t{task}", attempt]
            total += x + cache*y + output*z
        return total

    print(f"G{line} {right.upper()} vs {left.upper()}")
    for cache, output in [(0, 1), (0, 4), (0.1, 1), (0.1, 4), (1, 1)]:
        a, b = [[cost(arm, t, cache, output) for t in range(1, 9)] for arm in (left, right)]
        wins = [i for i, (x, y) in enumerate(zip(a, b), 1) if y < x]
        loo = [(sum(b)-y)/(sum(a)-x)-1 for x, y in zip(a, b)]
        print(f"cache={cache} output={output} delta={sum(b)/sum(a)-1:+.2%} "
              f"wins={wins} leave-one-out=[{min(loo):+.2%},{max(loo):+.2%}]")
