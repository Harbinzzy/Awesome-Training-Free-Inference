# -*- coding: utf-8 -*-
"""Rebuild the static pages and GitHub catalogue from the curated JSON files."""
from collections import Counter
from html import escape
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
REPO = "https://github.com/Harbinzzy/Awesome-Training-Free-Inference"
WEB = "https://harbinzzy.github.io/Awesome-Training-Free-Inference/"
FAMILIES = {
    "VLA": ("Vision-language-action models", "vla"),
    "WAM": ("World action models", "wam"),
    "VGGT / 3D": ("Geometry and streaming reconstruction", "geometry"),
    "MLLM": ("Multimodal language models", "mllm"),
    "Video generation": ("Diffusion and flow models", "video"),
    "LLM": ("Language models", "llm"),
}
PAGES = {"index.html": "Training-free", "training.html": "Training-required", "benchmarks.html": "Benchmarks"}
CATEGORIES = ("Performance improvement", "Acceleration")


def read(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))

papers = read("papers.json")
boards = read("benchmarks.json")

excluded_venue = re.compile(
    r"findings|workshop|\b(?:WACV|DAC|MLSys)\b|Design Automation Conference|"
    r"SIGGRAPH Asia.*Technical Communications",
    re.IGNORECASE,
)
def excluded_source(url):
    source = urlsplit(url or "")
    if source.hostname == "aclanthology.org":
        return ".findings-" in source.path
    if source.hostname == "openaccess.thecvf.com":
        return re.search(r"/content/(?:WACV|(?:CVPR|ICCV)\d{4}[WF]/)", source.path, re.I)
    return source.hostname == "proceedings.mlsys.org"

for paper in papers:
    if excluded_venue.search(paper["venue"]) or any(excluded_source(u) for u in (paper["paper"], paper["venueSource"])):
        raise ValueError(f"Excluded publication for {paper['name']}")
for board in boards:
    if excluded_source(board["source"]):
        raise ValueError(f"Excluded benchmark source for {board['title']}")

def h(value):
    return escape(str(value), quote=True)

def link(url, label):
    return f'<a href="{h(url)}" target="_blank" rel="noopener">{h(label)} <span aria-hidden="true">↗</span></a>'

def write(filename, value):
    (ROOT / filename).write_text(value, encoding="utf-8")

def page(filename, body, theme):
    nav = "".join(f'<a href="{route}"' + (' aria-current="page"' if filename == route else '') + f'>{label}</a>' for route, label in PAGES.items())
    write(filename, f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Inference-time methods for improving task performance and accelerating foundation models.">
<meta name="theme-color" content="#ffffff"><title>{PAGES[filename]} · Inference Atlas</title>
<link rel="stylesheet" href="assets/site.css?v=2"><script defer src="assets/site.js?v=2"></script></head>
<body class="{theme}"><a class="skip" href="#main">Skip to content</a>
<header><div class="wrap mast"><a class="brand" href="index.html"><i class="mark" aria-hidden="true"></i>Inference Atlas</a>
<nav aria-label="Primary navigation">{nav}</nav><a class="repo" href="{REPO}">GitHub ↗</a></div></header>
<main id="main" class="wrap">{body}</main><footer class="wrap"><span>Inference Atlas</span><span>{link(REPO, "Source on GitHub")}</span></footer></body></html>''')

def options(key, label, values):
    opts = "".join(f'<option value="{h(x)}">{h(x)}</option>' for x in sorted(set(values)))
    return f'<label class="sel"><span>{label}</span><select name="{key}"><option value="">All</option>{opts}</select></label>'

def article(p):
    tags = "".join(f'<span class="tag">{h(x)}</span>' for x in p["techniques"])
    refs = [link(p["paper"], "Paper")]
    if p["venueSource"] and p["venueSource"] != p["paper"]:
        refs.append(link(p["venueSource"], "Publication"))
    if p["code"]:
        refs.append(link(p["code"], "Code"))
    term = " ".join([p["family"], FAMILIES[p["family"]][0], p["name"], p["title"], *p["authors"], p["summary"], p["training"]])
    attributes = {"family":p["family"], "goal":p["objective"], "tech":"|".join(p["techniques"]), "venue":p["venue"], "year":p["year"], "search":term}
    attrs = " ".join(f'data-{k}="{h(v)}"' for k,v in attributes.items())
    venue = h(p["venue"]) if p["venue"] != "arXiv" else "arXiv · preprint"
    return f'''<article class="paper" {attrs}><div class="pub">{venue}<b>{p["year"]}</b></div><div class="paperbody">
<h5>{h(p["name"])}</h5><div class="formal" lang="en">{h(p["title"])}</div>
<p>{h(p["summary"])}</p><div class="tags">{tags}</div>
<details><summary>Training setup and authors</summary><p>{h(p["training"])}</p><small>{h(" · ".join(p["authors"]))}</small></details></div>
<div class="refs">{"".join(refs)}</div></article>'''

def catalogue(free):
    track, route = ("training-free","index.html") if free else ("training-required","training.html")
    items = [p for p in papers if p["track"] == track]
    headline = "Training-free" if free else "Training-required"
    dist, side, sections = [], [], []
    counts = Counter(p["family"] for p in items)
    for family, (subtitle,slug) in FAMILIES.items():
        group = [p for p in items if p["family"] == family]
        if not group:
            continue
        count = len(group)
        dist.append(f'<a href="#{slug}"><span>{h(family)}</span><i><b style="width:{count/max(counts.values())*100:.1f}%"></b></i><em>{count:02}</em></a>')
        side.append(f'<button type="button" data-family-btn="{h(family)}">{h(family)} <b>{count:02}</b></button>')
        subgroups = []
        for category in CATEGORIES:
            methods = [p for p in group if p["objective"] == category]
            if not methods:
                continue
            techniques = []
            for tech in sorted({p["techniques"][0] for p in methods}):
                rows = sorted((p for p in methods if p["techniques"][0] == tech), key=lambda p: (-p["year"],p["name"]))
                techniques.append(f'<section class="techgroup"><h4>{h(tech)}</h4>{"".join(map(article,rows))}</section>')
            subgroups.append(f'<section class="categorygroup"><h3>{h(category)}</h3>{"".join(techniques)}</section>')
        sections.append(f'<section class="familyblock" id="{slug}"><h2>{h(family)} <small>{h(subtitle)} · <a href="benchmarks.html#bench-{slug}">Benchmark tables ↗</a></small></h2>{"".join(subgroups)}</section>')
    total = len(items)
    hero = f'''<section class="hero"><div><p class="kicker"><i></i> Foundation model research</p>
<h1 lang="en">{headline} <br><em>inference.</em></h1>
</div>
<aside class="distribution"><div class="boxcap"><b>Browse by model</b><span>Entries</span></div>{"".join(dist)}</aside></section>'''
    categories = "".join(
        f'<button type="button" data-goal-btn="{h(category)}" aria-pressed="false">{h(category)}</button>'
        for category in CATEGORIES
    )
    filters = options("tech","Technique", [t for p in items for t in p["techniques"]]) + options("venue","Venue",[p["venue"] for p in items]) + options("year","Year",[p["year"] for p in items])
    body = f'''{hero}<div class="catalog" id="catalog"><aside class="rail"><div class="railbox"><h2>Model families</h2><button type="button" data-family-btn="" aria-pressed="true">All families <b>{total}</b></button>{"".join(side)}</div></aside>
<div class="content"><div class="contenthead"><h2>Paper index</h2><span class="result" role="status">{total} entries</span></div>
<div class="category-switcher" role="group" aria-label="Paper category" hidden>
<button type="button" data-goal-btn="" aria-pressed="true">All</button>{categories}</div>
<form class="filters" id="filters"><label class="search"><span aria-hidden="true">⌕</span><input type="search" name="q" aria-label="Search papers" placeholder="Search papers"></label><div class="controls">{filters}<button type="reset">Reset</button></div></form>
<div id="empty" hidden>No papers match these filters. <button type="button" id="clear-empty">Clear filters</button></div>{"".join(sections)}</div></div>'''
    page(route,body,track)

def heading(first,second,desc):
    return f'<section class="pagehead"><p class="kicker"><i></i> Foundation model research</p><h1>{first} <em>{second}</em></h1><p class="lead">{desc}</p></section>'

def metrics():
    content = heading("Benchmark","tables.","Each table links to the original experiment. Choose a protocol to compare methods on the same input and select a metric to sort the results.")
    families = list(dict.fromkeys(b["family"] for b in boards))
    content += '<div class="jump" aria-label="Benchmark families">' + "".join(
        f'<a href="#bench-{FAMILIES[f][1]}">{h(f)}</a>' for f in families
    ) + '</div>'
    current_family = None
    for i,b in enumerate(boards,1):
        if current_family != b["family"]:
            current_family = b["family"]
            content += f'<h2 class="bench-family" id="bench-{FAMILIES[current_family][1]}">{h(current_family)}</h2>'
        variants = b.get("settings", [{"label": "", "rows": b.get("rows", [])}])
        picker = ""
        if len(variants) > 1:
            choices = "".join(f'<option value="{j}">{h(v["label"])}</option>' for j,v in enumerate(variants))
            picker = f'<label class="sel protocol"><span>Protocol</span><select class="protocol-select">{choices}</select></label>'
        headers = "".join(f'<th scope="col"><button type="button" class="sort" data-col="{j}">{h(c)}</button></th>' for j,c in enumerate(b["columns"],1))
        bodies = []
        for index, variant in enumerate(variants):
            rows = "".join('<tr><th scope="row">'+h(row[0])+'</th>'+"".join('<td>'+h(v)+'</td>' for v in row[1:])+'</tr>' for row in variant["rows"])
            hidden = " hidden" if index else ""
            bodies.append(f'<tbody data-setting="{index}"{hidden}>{rows}</tbody>')
        anchor = b.get("id", f"table-{i}")
        content += f'''<section class="board" id="{h(anchor)}"><div class="boardhead"><div><span class="over">{h(b["family"])}</span><h2>{h(b["title"])}</h2></div>{link(b["source"],"Source table")}</div><p>{h(b["protocol"])}</p>
{picker}<div class="tablewrap"><table aria-label="{h(b["title"])}"><thead><tr><th scope="col">Method / configuration</th>{headers}</tr></thead>{"".join(bodies)}</table></div><small>{h(b["note"])}</small></section>'''
    page("benchmarks.html",content,"benchmarks")

def readme():
    badges = (
        ("Training-free papers", "Papers-Training--free-303030", ""),
        ("Training-required papers", "Papers-Training--required-303030", "training.html"),
        ("Benchmark tables", "Metrics-Benchmark_tables-303030", "benchmarks.html"),
    )
    lines = ["# Awesome Training-Free Inference", "",
             "Acceleration and inference-time performance improvement for VLA, WAM, VGGT, multimodal language models, video generators, and language models.", "",
             " ".join(f"[![{label}](https://img.shields.io/badge/{badge})]({WEB}{route})" for label, badge, route in badges), ""]
    for track,heading_text in [("training-free","Training-free"),("training-required","Training-required")]:
        lines += ["## "+heading_text,""]
        for category in CATEGORIES:
            lines += ["<details>", f"<summary><strong>{category}</strong></summary>", ""]
            for family in FAMILIES:
                group = [p for p in papers if p["track"] == track and p["family"] == family and p["objective"] == category]
                if not group:
                    continue
                lines += ["#### "+family,"","| Method | Technique | Publication |","| --- | --- | --- |"]
                for p in sorted(group, key=lambda p:(p["techniques"][0],-p["year"],p["name"])):
                    lines.append(f"| [{p['name']}]({p['paper']}) | {' · '.join(p['techniques'])} | [{p['venue']} {p['year']}]({p['venueSource'] or p['paper']}) |")
                lines.append("")
            lines += ["</details>", ""]
    lines += ["## Contributing", "", "Edit [papers.json](data/papers.json) or [benchmarks.json](data/benchmarks.json), then run `python build.py` to rebuild the catalogue.", ""]
    write("README.md","\n".join(lines))

if __name__ == "__main__":
    catalogue(True)
    catalogue(False)
    metrics()
    readme()

