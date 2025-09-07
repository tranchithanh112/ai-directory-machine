import os, json
from pathlib import Path
base = os.getenv("SITE_BASE_URL", "https://example.com").rstrip("/")
items_path = Path("site/public/data/items.json")
if not items_path.exists():
    raise SystemExit("Run build_index.py first to create site/public/data/items.json")

items = json.loads(items_path.read_text())
urls = [f"<url><loc>{base}/</loc></url>"]
for i in items:
    urls.append(f"<url><loc>{base}/{i['slug']}</loc></url>")
for cat in sorted({i['category'] for i in items}):
    urls.append(f"<url><loc>{base}/category/{cat}</loc></url>")
xml = "<?xml version=\"1.0\" encoding=\"UTF-8\"?><urlset xmlns=\"http://www.sitemaps.org/schemas/sitemap/0.9\">" + "".join(urls) + "</urlset>"
Path("site/public/sitemap.xml").write_text(xml, encoding="utf-8")
print("sitemap.xml written")
