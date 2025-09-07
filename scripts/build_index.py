# Build indexes for site consumption
import json
from pathlib import Path

inp = Path("data/items.json")
if not inp.exists():
    raise SystemExit("Run scripts/enrich.py first to create data/items.json")

out_dir = Path("site/public/data")
out_dir.mkdir(parents=True, exist_ok=True)

items = json.loads(inp.read_text())
by_slug = {i["slug"]: i for i in items}
by_cat = {}
for i in items:
    by_cat.setdefault(i["category"], []).append(i)

(out_dir/"items.json").write_text(json.dumps(items), encoding="utf-8")
(out_dir/"by_slug.json").write_text(json.dumps(by_slug), encoding="utf-8")
(out_dir/"by_cat.json").write_text(json.dumps(by_cat), encoding="utf-8")
print("Indexes built.")
