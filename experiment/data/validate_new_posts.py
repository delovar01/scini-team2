
import json
from collections import Counter
from pathlib import Path

BASE = Path("experiment/data/posts.jsonl")
NEW = Path("experiment/data/posts_additional.jsonl")

def load(path):
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

base = load(BASE)
new = load(NEW)

base_ids = {p["id"] for p in base}
base_texts = {" ".join(p["text"].split()).casefold() for p in base}

new_ids = [p["id"] for p in new]
new_texts = [" ".join(p["text"].split()).casefold() for p in new]

errors = []

if len(new) != 50:
    errors.append(f"Ожидалось 50 постов, получено {len(new)}")

if len(set(new_ids)) != len(new_ids):
    errors.append("Повторяются ID внутри нового файла")

if base_ids.intersection(new_ids):
    errors.append("Найдены ID из старого корпуса")

if base_texts.intersection(new_texts):
    errors.append("Найдены тексты из старого корпуса")

if len(set(new_texts)) != len(new_texts):
    errors.append("Есть дубликаты внутри нового файла")

for p in new:
    if p["label"] != "clean":
        errors.append(f'{p["id"]}: label не clean')

    if p.get("synthetic") is not False:
        errors.append(f'{p["id"]}: synthetic не false')

    if p["date"] <= "2026-10-15":
        errors.append(f'{p["id"]}: неподходящая дата')

print("Постов:", len(new))
print("Распределение по каналам:", dict(Counter(p["channel"] for p in new)))

if errors:
    print("\nОШИБКИ:")
    for error in errors:
        print("-", error)
else:
    print("\nALL CHECKS PASSED")
