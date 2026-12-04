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
PERFORMANCE_NOTES = {
    "VLA": "VLS changes how a frozen policy samples actions. Other interventions edit observations, retrieve successful action chunks, or score candidates before execution. Closed-loop task success measures whether those changes help the robot finish.",
    "WAM": "A world action model predicts actions and their visual consequences. Candidate selectors can rank joint actions by predicted return or screen them for risk. LoCo-WAM takes a different approach and updates the video expert from newly observed frames before choosing subsequent actions.",
    "VGGT / 3D": "A feed-forward reconstruction supplies cameras, depth and points. Interventions can revisit the model’s features, align submaps or refine scene estimates against multiview evidence. Camera trajectory error and depth error measure different effects.",
    "MLLM": "Some methods change which evidence reaches the decoder. Others change the decision rule for the next token or verify claims after generation. POPE measures object-presence judgments, while visual search benchmarks test whether the model can locate the detail needed to answer.",
    "Video generation": "These methods change noise, attention or denoising updates at sampling time. Their evaluations target temporal consistency, fidelity to specified frames, or adherence to a motion trajectory.",
    "LLM": "Layerwise decoding uses intermediate predictions to adjust the next token. Activation interventions can also carry an instruction inferred from demonstrations into a new prompt.",
}

FAMILY_NOTES = {
    "training-free": {
        "VLA": "Successive robot observations often share a background. Visual-token pruning and caching exploit that overlap. Action reuse and adaptive flow solvers target the action head. The LIBERO tables report task success alongside the time saved.",
        "WAM": "A world action model can spend much of a policy query predicting a future the robot never executes. WAM-Cache reduces visual prefill cost, while Sparse-WAM and MARS also exploit redundancy during denoising. Prefill FLOPs and end-to-end chunk latency measure different parts of that query.",
        "VGGT / 3D": "FastVGGT merges tokens across input views during joint reconstruction. Streaming methods face a growing history instead. Evict3R prunes stored tokens, while RegVGGT scores new tokens before admitting them. The benchmarks expose view count, memory limits and geometric error.",
        "MLLM": "Visual pruning and merging shorten the image or video prefix before text generation. KV compression reduces memory during decoding, while speculative decoding targets output tokens per second. Video QA scores help reveal which details survive compression.",
        "Video generation": "DiCache probes shallow features before reusing a denoising step. TaylorSeer extrapolates features from earlier steps. Sparse VideoGen2 reduces work within each step by grouping tokens for sparse attention. The benchmarks pair wall-clock speedups with output similarity or VBench.",
        "LLM": "Layer skipping and speculative verification change the work per generated token. Contrastive decoding changes the token decision itself by comparing distributions. Decode throughput and task quality capture different effects.",
    },
    "training-required": {
        "VLA": "Learned visual selectors compress observations, while parallel action decoders and distilled flow heads shorten action generation. Action chunk length matters when translating one model query into a robot control rate.",
        "WAM": "Compact video experts, latent dynamics and few-step students reduce the cost of future prediction. Asynchronous policies can also update actions while the world model is running. Chunk latency records how long the robot waits for a fresh prediction.",
        "VGGT / 3D": "Co-Me learns which geometric tokens can be merged. StreamVGGT distills a causal model for incremental reconstruction, and VGG-T³ fits a compact representation for a particular scene. These approaches spend their training budget at different points in deployment.",
        "MLLM": "Learned resamplers and projection layers reduce the visual prefix supplied to the language model. Other methods distill a smaller vision encoder or train an auxiliary decoder. Token budgets, input resolution and the number of video frames determine the practical savings.",
        "Video generation": "Few-step distillation reduces the number of denoising evaluations. Trained sparse attention and quantization reduce the cost of each evaluation. Causal video students can emit an initial chunk before the entire clip is available.",
        "LLM": "EAGLE learns to draft continuations from the target model’s hidden features. The target verifies those drafts together. Throughput depends on how many draft tokens it accepts and how much the draft network costs.",
    },
}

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
<meta name="theme-color" content="#f6f6f0"><title>{PAGES[filename]} · Inference Atlas</title>
<link rel="stylesheet" href="assets/site.css"><script defer src="assets/site.js"></script></head>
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
            note = PERFORMANCE_NOTES[family] if category == "Performance improvement" else FAMILY_NOTES[track][family]
            subgroups.append(f'<section class="categorygroup"><h3>{h(category)}</h3><p class="family-note">{h(note)}</p>{"".join(techniques)}</section>')
        sections.append(f'<section class="familyblock" id="{slug}"><h2>{h(family)} <small>{h(subtitle)} · <a href="benchmarks.html#bench-{slug}">Benchmark tables ↗</a></small></h2>{"".join(subgroups)}</section>')
    total = len(items)
    hero = f'''<section class="hero"><div><p class="kicker"><i></i> Foundation model research</p>
<h1 lang="en">{headline} <br><em>inference.</em></h1>
<div class="jump category-links"><a href="{route}?goal=Performance+improvement#catalog">Performance improvement</a><a href="{route}?goal=Acceleration#catalog">Acceleration</a></div>
</div>
<aside class="distribution"><div class="boxcap"><b>Browse by model</b><span>Entries</span></div>{"".join(dist)}</aside></section>'''
    filters = options("goal","Category",CATEGORIES) + options("tech","Technique", [t for p in items for t in p["techniques"]]) + options("venue","Venue",[p["venue"] for p in items]) + options("year","Year",[p["year"] for p in items])
    body = f'''{hero}<div class="catalog" id="catalog"><aside class="rail"><div class="railbox"><h2>Model families</h2><button type="button" data-family-btn="" aria-pressed="true">All families <b>{total}</b></button>{"".join(side)}</div></aside>
<div class="content"><div class="contenthead"><h2>Paper index</h2><span class="result" role="status">{total} entries</span></div>
<form class="filters" id="filters"><label class="search"><span aria-hidden="true">⌕</span><input type="search" name="q" aria-label="Search papers" placeholder="Search methods, titles, authors or techniques…"></label><div class="controls">{filters}<button type="reset">Reset</button></div></form>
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
    lines = ["# Awesome Training-Free Inference", "",
             "Acceleration and inference-time performance improvement for VLA, WAM, VGGT, multimodal language models, video generators, and language models.", "",
             f"[Training-free papers]({WEB}) · [Training-required papers]({WEB}training.html) · [Benchmark tables]({WEB}benchmarks.html)", ""]
    for track,heading_text in [("training-free","Training-free"),("training-required","Training-required")]:
        lines += ["## "+heading_text,""]
        for category in CATEGORIES:
            lines += ["### "+category,""]
            for family in FAMILIES:
                group = [p for p in papers if p["track"] == track and p["family"] == family and p["objective"] == category]
                if not group:
                    continue
                lines += ["#### "+family,"","| Method | Technique | Publication |","| --- | --- | --- |"]
                for p in sorted(group, key=lambda p:(p["techniques"][0],-p["year"],p["name"])):
                    lines.append(f"| [{p['name']}]({p['paper']}) | {' · '.join(p['techniques'])} | [{p['venue']} {p['year']}]({p['venueSource'] or p['paper']}) |")
                lines.append("")
    lines += ["## Contributing", "", "Edit [papers.json](data/papers.json) or [benchmarks.json](data/benchmarks.json), then run `python build.py` to rebuild the catalogue.", ""]
    write("README.md","\n".join(lines))

if __name__ == "__main__":
    catalogue(True)
    catalogue(False)
    metrics()
    readme()

