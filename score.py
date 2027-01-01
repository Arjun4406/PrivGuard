import json
import sys
from collections import Counter
from pathlib import Path

from app.masker import mask

default = Path(__file__).with_name("test_set.jsonl")
path = Path(sys.argv[1]) if len(sys.argv) > 1 else default

tp, fp, fn = Counter(), Counter(), Counter()
mistakes = []

for line in path.read_text(encoding="utf-8").splitlines():
    if not line.strip():
        continue
    row = json.loads(line)
    expected = {(e["type"], e["value"]) for e in row["entities"]}

    _, mapping = mask(row["text"])
    
    found = {(key[1:].rsplit("_", 1)[0], value) for key, value in mapping.items()}

    for kind, _ in found & expected:
        tp[kind] += 1
    for kind, _ in found - expected:
        fp[kind] += 1
    for kind, _ in expected - found:
        fn[kind] += 1
    if found != expected:
        mistakes.append((row["text"], expected - found, found - expected))

print(f"{'Type':8}{'Precision':>10}{'Recall':>8}{'F1':>8}")
for kind in sorted(set(tp) | set(fp) | set(fn)):
    p = tp[kind] / (tp[kind] + fp[kind]) if tp[kind] + fp[kind] else 0
    r = tp[kind] / (tp[kind] + fn[kind]) if tp[kind] + fn[kind] else 0
    f1 = 2 * p * r / (p + r) if p + r else 0
    print(f"{kind:8}{p:>10.2f}{r:>8.2f}{f1:>8.2f}")

print(f"\nWrong messages: {len(mistakes)}")
for text, missed, extra in mistakes:
    print(f"- {text}\n    missed: {missed or '-'} | false match: {extra or '-'}")
