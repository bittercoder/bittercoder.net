#!/usr/bin/env python3
"""Builds the site into docs/ (the Pages workflow publishes that folder)."""
import re
import shutil
from html import escape as e
from pathlib import Path
from content import *

ROOT = Path(__file__).parent
OUT = ROOT / "docs"
STATUS = {"public": "Public", "workshop": "In the workshop", "archive": "Archive"}
NAV = [("engineering", "Engineering"), ("consulting", "Consulting"), ("projects", "Projects")]

SLICE = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="14.5" fill="#ffd43b" stroke="#b97f00" stroke-width="2.5"/><circle cx="16" cy="16" r="11.5" fill="#fff6c7"/><path d="M16 16L16 6A10 10 0 0 1 23.07 8.93Z" fill="#eda800" stroke="#fff6c7" stroke-width="1.6" transform="rotate(0 16 16)"/><path d="M16 16L16 6A10 10 0 0 1 23.07 8.93Z" fill="#eda800" stroke="#fff6c7" stroke-width="1.6" transform="rotate(45 16 16)"/><path d="M16 16L16 6A10 10 0 0 1 23.07 8.93Z" fill="#eda800" stroke="#fff6c7" stroke-width="1.6" transform="rotate(90 16 16)"/><path d="M16 16L16 6A10 10 0 0 1 23.07 8.93Z" fill="#eda800" stroke="#fff6c7" stroke-width="1.6" transform="rotate(135 16 16)"/><path d="M16 16L16 6A10 10 0 0 1 23.07 8.93Z" fill="#eda800" stroke="#fff6c7" stroke-width="1.6" transform="rotate(180 16 16)"/><path d="M16 16L16 6A10 10 0 0 1 23.07 8.93Z" fill="#eda800" stroke="#fff6c7" stroke-width="1.6" transform="rotate(225 16 16)"/><path d="M16 16L16 6A10 10 0 0 1 23.07 8.93Z" fill="#eda800" stroke="#fff6c7" stroke-width="1.6" transform="rotate(270 16 16)"/><path d="M16 16L16 6A10 10 0 0 1 23.07 8.93Z" fill="#eda800" stroke="#fff6c7" stroke-width="1.6" transform="rotate(315 16 16)"/></svg>'

ART = {
 "lispish": '<g font-family="monospace" font-size="54" font-weight="700"><text x="22" y="80" fill="var(--citron)">(</text><text x="58" y="78" fill="#fff">λ</text><text x="96" y="80" fill="var(--citron)">)</text></g><text x="138" y="72" font-size="17" fill="#fff" font-family="monospace">;=&gt; yum</text>',
 "devdefined-oauth": '<g fill="none" stroke="#fff" stroke-width="9"><circle cx="78" cy="60" r="24"/><path d="M102 60h82M160 60v24M184 60v18"/></g>',
 "splicer": '<g fill="#fff"><rect x="20" y="36" width="90" height="48"/><rect x="132" y="36" width="90" height="48"/></g><g fill="var(--ink-fixed)"><path d="M28 41h10v6H28zm22 0h10v6H50zm22 0h10v6H72zm68 0h10v6h-10zm22 0h10v6h-10zm22 0h10v6h-10z"/></g><path d="M121 16v88" stroke="var(--citron)" stroke-width="4" stroke-dasharray="8 6"/>',
}
TINT = ["var(--cobalt-fixed)", "var(--grapefruit-fixed)", "var(--ink-fixed)", "var(--teal-fixed)"]

def a(url, text, cls=""):
    return f'<a class="{cls}" href="{e(url)}">{text}</a>'

def url(path):
    return f"{SITE}/{'' if path == 'index.html' else path}"

def page(path, title, desc, body, current="", up=None):
    """Writes one page. `up` overrides the relative prefix, for the 404 page served at any depth."""
    up = "../" * path.count("/") if up is None else up
    canonical = "" if path == "404.html" else f'<link rel="canonical" href="{url(path)}"><meta property="og:url" content="{url(path)}">'
    nav = "".join(f'<a href="{up}{k}.html"{" aria-current=page" if k == current else ""}>{v}</a>' for k, v in NAV)
    doc = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{canonical}
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,600;12..96,800&family=Figtree:wght@400;600&family=JetBrains+Mono:wght@400;700&display=swap">
<link rel="icon" type="image/svg+xml" href="{up}favicon.svg"><link rel="stylesheet" href="{up}style.css"><script src="{up}theme.js"></script></head>
<body>
<header class="top"><a class="brand" href="{up}index.html">{SLICE}<span>bittercoder</span></a><nav>{nav}{a(LINKS["blog"], "Blog")}<button type="button" class="theme" id="theme" hidden></button></nav></header>
<main>{body}</main>
<footer><p>{a(LINKS["linkedin"], "LinkedIn")} {a(LINKS["github"], "GitHub")} {a(LINKS["blog"], "Blog")}</p></footer>
</body></html>'''
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc)

def card(i, p, up="", line=None):
    return f'''<a class="card" data-dialog="d-{p["slug"]}" aria-haspopup="dialog" href="{up}projects/{p["slug"]}.html">
<svg viewBox="0 0 240 120" style="background:{TINT[i % 4]}" aria-hidden="true">{ART[p["slug"]]}</svg>
<div><span class="tag {p["status"]}">{STATUS[p["status"]]}</span><h3>{e(p["name"])}</h3><p>{e(line or p["line"])}</p></div></a>'''

def detail(i, p, h):
    links = " ".join(a(u, e(t), "button" if n == 0 else "button quiet") for n, (t, u) in enumerate(p["links"])) or "<span class=dim>Not released yet. A link will appear here when it is.</span>"
    return f'''<svg viewBox="0 0 240 120" style="background:{TINT[i % 4]}" aria-hidden="true">{ART[p["slug"]]}</svg>
<span class="tag {p["status"]}">{STATUS[p["status"]]}</span><{h} id="t-{p["slug"]}">{e(p["name"])}</{h}><p class="lede">{e(p["line"])}</p>
<p>{e(p["about"])}</p><ul>{"".join(f"<li>{e(x)}</li>" for x in p["points"])}</ul><p class="dim">Built with {e(p["stack"])}</p><p class="actions">{links}</p>'''

def popups(projects):
    """Hidden dialogs that open over the gallery. The project pages remain for direct links."""
    return "".join(f'''<dialog class="project" id="d-{p["slug"]}" aria-labelledby="t-{p["slug"]}">
<form method="dialog"><button class="close" aria-label="Close">&times;</button></form>{detail(i, p, "h2")}</dialog>'''
        for i, p in enumerate(projects)) + '<script src="projects.js"></script>'

def marked(text):
    """Escapes text, highlighting any *word*."""
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", e(text))

def rows(items):
    return '<ul class="rows">' + "".join(
        f'<li><time>{e(y)}</time><span>{a(u, e(t)) if u else e(t)}<small>{e(where)}</small></span></li>' for y, t, where, u in items) + "</ul>"

def build():
    shutil.rmtree(OUT, ignore_errors=True)
    OUT.mkdir()
    for f in (ROOT / "static").iterdir():
        shutil.copy(f, OUT)
    shown = [p for p in PROJECTS if p["show"]]
    hats = "".join(f'<article><h3>{e(r)}</h3><p class="org">{a(u, e(o)) if u else e(o)}</p><p>{e(d)}</p></article>' for r, o, u, d in HATS)
    posts = rows([(y, t, "On the blog", LINKS["blog"] + s + "/") for y, t, s in POSTS])

    page("index.html", "Alex Henderson, engineer and CTO", "Distinguished engineer, fractional CTO, coach and co-founder in Auckland.", f'''
<section class="hero"><h1>I build software, and the <em>teams</em> that build it.</h1>
<p class="lede">I'm Alex Henderson. I've been building software professionally for more than 25 years, led engineering through hyper-growth, and still like getting my hands dirty. Based in Auckland.</p>
<p class="actions">{a("consulting.html", "Work with me", "button")} {a("projects.html", "See what I'm making", "button quiet")}</p></section>
<section><h2>What I'm doing now</h2><div class="hats">{hats}</div></section>
<section><h2>Projects</h2><div class="gallery">{"".join(card(i, p, line=p.get("home_line")) for i, p in enumerate(shown[:3]))}</div><p>{a("projects.html", "All projects")}</p></section>{popups(shown[:3])}
<section><h2>Recent writing</h2>{posts}</section>''')

    page("engineering.html", "Engineering | Alex Henderson", "How I work, what I build with, talks and writing.", f'''
<section class="intro"><h1>I prefer brown-fields to green-fields.</h1>
<p class="lede">The interesting work is in systems that already matter to someone, where you have to change how things work without breaking what is working.</p></section>
<section class="cols"><article><h2>What I'm thinking about</h2><ul><li>Scaling SaaS businesses, people and systems equally</li><li>AI and agentic coding, in how we work and what we ship</li><li>Distributed systems, APIs and back-end services</li><li>Solution design in brown-field environments</li><li>Delivery, and the underrated craft of estimation</li></ul></article>
<article><h2>What I reach for</h2><p class="pills">{"".join(f"<span>{t}</span>" for t in [".NET", "Python", "TypeScript", "React", "AWS", "GCP", "PostgreSQL", "Spanner", "DynamoDB", "Convex", "Iceberg", "DuckDB", "Elastic", "MartenDB", "Wolverine", "TanStack"])}</p><p>I try not to be too precious about any of them.</p></article></section>
<section><h2>Talks and interviews</h2>{rows([(y, t, w, u) for y, t, w, u in TALKS])}</section>
<section><h2>Writing</h2>{posts}<p>{a(LINKS["blog"], "Everything on the blog, back to 2004")}</p></section>''', "engineering")

    services = "".join(f'<article><h2>{e(n)}</h2><p>{e(d)}</p><ul>{"".join(f"<li>{marked(i)}</li>" for i in items)}</ul></article>' for n, d, items in SERVICES)
    page("consulting.html", "Consulting | Alex Henderson", "Fractional CTO, coaching, architecture and AI engineering consulting.", f'''
<section class="intro"><h1>The org you have isn't quite the org you need yet.</h1>
<p class="lede">That is the stage I enjoy most. I help founders, CTOs and senior engineers get from one to the other.</p></section>
<section class="services">{services}</section>
<section class="cta"><h2>Tell me what's stuck</h2><p>A short message about your team and the problem is plenty.</p><p>{a(LINKS["linkedin"], "Message me on LinkedIn", "button")}</p></section>''', "consulting")

    page("projects.html", "Projects | Alex Henderson", "Things I'm making, and a few I made.", f'''
<section class="intro"><h1>Things I'm making.</h1><p class="lede">What I'm working on now, and in the past.</p></section>
<section><div class="gallery">{"".join(card(i, p) for i, p in enumerate(shown))}</div></section>{popups(shown)}''', "projects")

    for i, p in enumerate(shown):
        page(f'projects/{p["slug"]}.html', f'{p["name"]} | Alex Henderson', p["line"], f'''
<p class="back">{a("../projects.html", "All projects")}</p>
<section class="project">{detail(i, p, "h1")}</section>''', "projects")

    page("404.html", "Not found | Alex Henderson", "There is nothing at this address.", f'''
<section class="intro"><h1>Nothing here.</h1><p class="lede">That page has moved, or never existed.</p>
<p class="actions">{a("/index.html", "Back to the start", "button")}</p></section>''', up="/")

    pages = sorted(f.relative_to(OUT).as_posix() for f in OUT.rglob("*.html") if f.name != "404.html")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{url(p)}</loc></url>\n" for p in pages) + "</urlset>\n")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

if __name__ == "__main__":
    build()
    print("built", len(list(OUT.rglob("*.html"))), "pages into", OUT)
