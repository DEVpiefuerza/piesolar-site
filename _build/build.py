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
    ("review", "/audit-a-quote/", "Audit a quote"),
    ("tools", "/tools/", "Tools"),
]

TOOL_CSS = """<style>
html,body{height:100%}
body{display:flex;flex-direction:column;overflow:hidden}
main.toolmain{flex:1;display:flex;flex-direction:column;min-height:0}
.toolbar{display:flex;align-items:center;gap:8px 16px;flex-wrap:wrap;padding:8px clamp(16px,4vw,32px);border-bottom:1px solid var(--line);background:var(--pan);font-size:15px}
.toolbar b{font-family:"Outfit",sans-serif;font-size:17px}
.toolbar a{font-weight:600;text-decoration:none}
.toolbar .back{color:var(--mut);font-weight:500}
.toolbar .full{margin-left:auto}
iframe.tool{flex:1;width:100%;min-height:0;border:0;display:block;background:#fff}
</style>"""

FOOTER = """<footer><div class="wrap">
  <div><strong>Pie Solar</strong><br>Plain answers about home solar, from people who install it.</div>
  <div class="small" style="color:#b9b0c5;max-width:52ch">General information, not legal, tax or financial advice. Rules and rates change; check your utility and the <a href="https://www.cpuc.ca.gov/solarguide">California Solar Consumer Protection Guide</a> before you sign anything. © <span id="yr"></span> Pie Solar · <a href="/privacy/">Privacy</a></div>
</div></footer>
"""

def page(meta, body):
    """Ordinary pages get header + body + footer. Tool pages ({"tool": "/apps/x/"}) get the
    header, a thin tool bar and the tool in a frame filling the rest of the window."""
    tool = meta.get("tool")
    if tool:
        name = html.escape(meta["h1"])
        main = (f'<main class="toolmain">\n<div class="toolbar"><a class="back" href="/tools/">← All tools</a><b>{name}</b>'
                f'<a class="full" href="{tool}" target="_blank" rel="noopener">Full screen ↗</a></div>\n'
                f'<iframe class="tool" src="{tool}" title="{name}" allow="clipboard-write; fullscreen"></iframe>\n</main>\n')
    else:
        main = f"<main>\n{body}\n</main>\n" + FOOTER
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
<script>
/* Microsoft Clarity: which pages and tools people use, so we know what to improve. No ad tracking.
   Visitors who choose "Stay anonymous" never load it (see /privacy/). */
(function(c,l,a,r,i,t,y){{
  var opt; try {{ opt = localStorage.getItem("pie-analytics"); }} catch (e) {{}}
  if (opt === "off") return;
  c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};
  c[a]("consentv2", {{ ad_Storage: "denied", analytics_Storage: "granted" }});
  t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
  y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
}})(window, document, "clarity", "script", "zv5saj3tsp");
</script>
{TOOL_CSS if tool else ""}
</head>
<body>
<header class="top"><div class="wrap">
  <a class="logo" href="/"><img src="/assets/pie-mark.png" width="80" height="40" alt=""><span>Pie <b>Solar</b></span></a>
  <button class="menu" aria-label="Menu" aria-expanded="false"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
  <nav class="nav" aria-label="Main">{navhtml}</nav>
</div></header>
{main}<script src="/assets/site.js"></script>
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

# Old addresses that moved: a tiny page that forwards to the new one (keeps shared links working)
MOVED = {"review-a-quote/index.html": "/audit-a-quote/"}
for old, new in MOVED.items():
    out = ROOT / old
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Moved | Pie Solar</title>
<meta name="robots" content="noindex"><link rel="canonical" href="https://piesolar.com{new}">
<meta http-equiv="refresh" content="0; url={new}"><script>location.replace("{new}"+location.hash)</script></head>
<body><p>This page moved to <a href="{new}">{new}</a>.</p></body></html>
''')
    print("forward", old, "->", new)
