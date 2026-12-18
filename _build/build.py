#!/usr/bin/env python3
"""Builds the site pages from _build/pages/*.html into the site folders.
Each page file starts with a JSON header line: {"out": "sizing/index.html", "title": "...", "desc": "...", "nav": "sizing"}
Run: python3 _build/build.py
"""
import json, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ROOT / "_build" / "pages"

NAV = [
    ("home", "/", "Home"),
    ("how", "/how-solar-works/", "How solar works"),
    ("sizing", "/sizing/", "Size a system"),
    ("review", "/review-a-quote/", "Review a quote"),
    ("tools", "/tools/", "Tools"),
]

def page(meta, body):
    depth = meta["out"].count("/")
    navhtml = "".join(
        f'<a href="{href}"{" aria-current=page" if key == meta.get("nav") else ""}>{label}</a>'
        for key, href, label in NAV)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(meta["title"])}</title>
<meta name="description" content="{html.escape(meta["desc"])}">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&family=Outfit:wght@600;700&display=swap">
<link rel="stylesheet" href="/assets/style.css">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="logo" href="/"><img src="/assets/pie-mark.png" width="80" height="40" alt=""><span>Pie <b>Solar</b></span></a>
  <button class="menu" aria-label="Menu" aria-expanded="false"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  <nav class="nav" aria-label="Main">{navhtml}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="wrap">
  <div><strong>Pie Solar</strong><br>Plain answers about home solar, from people who install it.</div>
  <div class="small" style="color:#b9b0c5;max-width:52ch">General information, not legal, tax or financial advice. Rules and rates change; check your utility and the <a href="https://www.cpuc.ca.gov/solarguide">California Solar Consumer Protection Guide</a> before you sign anything. © <span id="yr"></span> Pie Solar</div>
</div></footer>
<script src="/assets/site.js"></script>
{meta.get("script", "")}
</body>
</html>
"""

import subprocess, sys
subprocess.run([sys.executable, str(ROOT / "_build" / "hero_svg.py")], check=True, stdout=subprocess.DEVNULL)
HERO = (ROOT / "_build" / "hero.svg").read_text()

for f in sorted(PAGES.glob("*.html")):
    first, _, body = f.read_text().partition("\n")
    meta = json.loads(first)
    body = body.replace("<!--HERO-->", HERO)
    out = ROOT / meta["out"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(meta, body))
    print("built", meta["out"])
