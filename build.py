"""Builds the website in docs/ from guides/ and data/. Run: pip install markdown && python build.py"""
import csv, html, json, pathlib, re
import markdown

ROOT = pathlib.Path(__file__).parent
CFG = json.loads((ROOT / "site.json").read_text("utf-8"))
OUT = ROOT / "docs"
BASE = CFG["base_url"]
e = html.escape


def parse(path):
    _, head, body = path.read_text("utf-8").split("---\n", 2)
    meta = dict(line.split(": ", 1) for line in head.strip().splitlines())
    return meta, body


def protein_rows():
    with open(ROOT / "data/protein-foods.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def to_html(body):
    body = re.sub(r"\n(#+ .*)\n\n?", r"\n\n\1\n\n", body)
    h = markdown.markdown(body, extensions=["tables", "sane_lists", "toc"])
    h = h.replace("<table>", '<div class="table"><table>').replace("</table>", "</table></div>")
    h = re.sub(r"<li>\[ \] ?", '<li class="check">', h)
    h = re.sub(r"(<li>\s*<p>)\[ \] ?", r"\1", h)
    return h


def page(title, desc, path, main, ld):
    url = BASE + path
    nav = "".join(f'<a href="{g["slug"]}.html">{e(g["nav"])}</a>' for g in CFG["guides"])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="{'website' if path == '' else 'article'}">
<meta property="og:url" content="{url}">
<link rel="icon" href="data:,">
<link rel="stylesheet" href="style.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<header><a class="name" href="index.html">{e(CFG["name"])}</a><nav aria-label="Guides">{nav}</nav></header>
<main>{main}</main>
<footer>
<p>Written and maintained by <a href="{CFG["store_url"]}">{e(CFG["store"])}</a>, {e(CFG["store_desc"])}. We sell some of the product types described here.</p>
<p>General information, not medical advice. For a health or skin condition, see a doctor.</p>
<p><a href="{CFG["repo_url"]}">Source and corrections on GitHub</a>. Last reviewed {CFG["reviewed"]}.</p>
</footer>
</body>
</html>
"""


OUT.mkdir(exist_ok=True)
org = {"@type": "Organization", "name": CFG["store"], "url": CFG["store_url"]}
cards = []
for g in CFG["guides"]:
    meta, body = parse(ROOT / f"guides/{g['slug']}.md")
    body = to_html(body).replace("../data/ingredients.json", "index.html")
    shop = f'<p class="shop">{g["shop"]}</p>' if g.get("shop") else ""
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": meta["title"], "description": meta["description"],
          "url": f"{BASE}{g['slug']}.html", "datePublished": CFG["reviewed_iso"], "dateModified": CFG["reviewed_iso"],
          "author": org, "publisher": org, "inLanguage": "en"}
    (OUT / f"{g['slug']}.html").write_text(page(f"{meta['title']} | {CFG['name']}", meta["description"], f"{g['slug']}.html",
        f'<article><h1>{e(meta["title"])}</h1><p class="lede">{e(meta["description"])}</p>{body}{shop}</article>', ld), "utf-8")
    cards.append(f'<li><a href="{g["slug"]}.html">{e(meta["title"])}</a><span>{e(meta["description"])}</span></li>')

tool = (ROOT / "tool.html").read_text("utf-8")
data = protein_rows() if CFG["data"].endswith(".csv") else json.loads((ROOT / CFG["data"]).read_text("utf-8"))
tool = tool.replace("{{DATA}}", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
if "{{LIST}}" in tool:
    tool = tool.replace("{{LIST}}", "".join(
        f'<li data-type="{e(i["type"])}"><h3>{e(i["name"])}</h3><p class="also">{e(i["also"])}</p><p>{e(i["what"])}</p>'
        f'<p><b>When:</b> {e(i["when"])}{". <b>Sunscreen is a must.</b>" if i["sun"] else ""}</p><p><b>Care:</b> {e(i["care"])}</p>'
        f'<p class="src">Source: <a href="{e(i["url"])}">{e(i["source"])}</a></p></li>' for i in data))
home = f'<h1>{e(CFG["headline"])}</h1><p class="lede">{e(CFG["intro"])}</p>'
guides = f'<section><h2>Guides</h2><ul class="guides">{"".join(cards)}</ul></section>'
main = home + (tool + guides if CFG["tool_first"] else guides + tool)
ld = {"@context": "https://schema.org", "@type": "WebSite", "name": CFG["name"], "url": BASE, "description": CFG["description"], "publisher": org}
(OUT / "index.html").write_text(page(f"{CFG['name']}: {CFG['tagline']}", CFG["description"], "", main, ld), "utf-8")
(OUT / "style.css").write_text((ROOT / "style.css").read_text("utf-8"), "utf-8")
(OUT / ".nojekyll").write_text("")
urls = [BASE] + [f"{BASE}{g['slug']}.html" for g in CFG["guides"]]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{u}</loc><lastmod>{CFG['reviewed_iso']}</lastmod></url>\n" for u in urls) + "</urlset>\n")
print("built", len(urls), "pages")
