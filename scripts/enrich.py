# Enrich items: categories, tags, descriptions, SEO, slug, affiliate links
import os, csv, json, re
from pathlib import Path

AFFILIATE_ID = os.getenv("AFFILIATE_ID", "your-id")

def slugify(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[^a-z0-9]+","-", s).strip("-")
    return s[:80]

def affiliateize(url: str) -> str:
    mapping = {
        "jasper.ai": f"affid={AFFILIATE_ID}",
        "canva.com": f"utm_source=aff-{AFFILIATE_ID}",
    }
    for k, param in mapping.items():
        if k in url:
            joiner = "&" if "?" in url else "?"
            return f"{url}{joiner}{param}"
    return url

inp = Path("data/items_seed.csv")
out = Path("data/items.json")
items = []

CATS = ["ai-writing","ai-image","dev-tools","marketing","productivity","research","education"]

def cheap_categorize(name, url):
    s = (name + " " + url).lower()
    if any(k in s for k in ["image","photo","art","logo","design","midjourney","canva"]): return "ai-image"
    if any(k in s for k in ["write","blog","copy","gpt","chat","jasper","notion"]): return "ai-writing"
    if any(k in s for k in ["code","dev","api","github"]): return "dev-tools"
    if any(k in s for k in ["seo","ads","marketing","growth"]): return "marketing"
    if any(k in s for k in ["task","todo","note","notion","calendar"]): return "productivity"
    if any(k in s for k in ["paper","arxiv","research"]): return "research"
    return "education"

with inp.open() as f:
    r = csv.DictReader(f)
    for row in r:
        name = row["name"].strip()
        url = row["url"].strip()
        if not url.startswith("http"):
            continue
        cat = cheap_categorize(name, url)
        slug = slugify(name)
        items.append({
            "name": name,
            "url": affiliateize(url),
            "category": cat,
            "tags": [cat],
            "slug": slug,
            "desc": f"{name} — curated AI resource in {cat.replace('-', ' ')}. Try it in your workflow.",
            "seo": {
                "title": f"{name} — best {cat.replace('-', ' ')} tool",
                "meta": f"Discover {name} in our curated {cat} directory."
            }
        })

out.parent.mkdir(parents=True, exist_ok=True)
with out.open("w") as f:
    json.dump(items, f, indent=2)
print("Enriched:", len(items))
