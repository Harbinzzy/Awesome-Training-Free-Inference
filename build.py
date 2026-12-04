# -*- coding: utf-8 -*-
"""Rebuild the static pages and GitHub catalogue from the curated JSON files."""
from collections import Counter
from html import escape
import json
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(__file__).resolve().parent
REPO = "https://github.com/Harbinzzy/Awesome-Training-Free-Inference"
WEB = "https://harbinzzy.github.io/Awesome-Training-Free-Inference/"
DATE = "2026-12-04"
FAMILIES = {
    "VLA": ("视觉语言动作", "vla"), "WAM": ("世界动作模型", "wam"),
    "MLLM": ("多模态语言模型", "mllm"), "VGGT / 3D": ("空间几何重建", "geometry"),
    "视频生成": ("Video generation", "video"), "图像生成": ("Image generation", "image"),
    "LLM": ("语言模型", "llm"), "视觉分割": ("视觉分割基础模型", "segmentation"),
}
TECH = {
    "层与步数裁剪": "Layer / step skipping", "Token 剪枝与合并": "Token pruning / merging",
    "缓存复用": "Feature / KV caching", "动态路由": "Dynamic routing",
    "并行解码": "Parallel decoding", "激活干预": "Activation steering", "对比解码": "Contrastive decoding",
    "动作分块": "Action chunking", "价值引导与重排": "Value guidance / reranking",
    "高效注意力": "Efficient / sparse attention", "高效架构": "Efficient architecture",
    "蒸馏": "Distillation", "注意力干预": "Attention intervention", "解码搜索": "Decoding search",
    "量化": "Quantization", "检索与视图组织": "Retrieval / view partitioning",
    "测试时优化": "Test-time optimization", "噪声与采样引导": "Noise / sampling guidance",
    "数值求解与少步采样": "ODE / few-step sampling", "推测验证": "Speculative decoding / verification",
    "条件控制": "Conditional control",
}
PAGES = {"index.html": "免训练", "training.html": "需要训练", "benchmarks.html": "指标对照", "resources.html": "综述与榜单"}

def read(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))

papers = read("papers.json")
boards = read("benchmarks.json")
resources = read("resources.json")

def h(value):
    return escape(str(value), quote=True)

def link(url, label):
    return f'<a href="{h(url)}" target="_blank" rel="noopener">{h(label)} <span aria-hidden="true">↗</span></a>'

def write(filename, value):
    (ROOT / filename).write_text(value, encoding="utf-8")

def page(filename, body, theme):
    nav = "".join(f'<a href="{route}"' + (' aria-current="page"' if filename == route else '') + f'>{label}</a>' for route, label in PAGES.items())
    write(filename, f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="基础模型推理优化论文索引，涵盖 VLA、WAM、MLLM、VGGT、视频生成等方向的加速与推理引导。">
<meta name="theme-color" content="#f6f6f0"><title>{PAGES[filename]} · Inference Atlas</title>
<link rel="stylesheet" href="assets/site.css"><script defer src="assets/site.js"></script></head>
<body class="{theme}"><a class="skip" href="#main">跳到正文</a>
<header><div class="wrap mast"><a class="brand" href="index.html"><i class="mark" aria-hidden="true"></i>Inference Atlas</a>
<nav aria-label="主导航">{nav}</nav><a class="repo" href="{REPO}">GitHub ↗</a></div></header>
<main id="main" class="wrap">{body}</main><footer class="wrap"><span>Inference Atlas</span><span>资料核对 {DATE} · {link(REPO, "源数据与仓库")}</span></footer></body></html>''')

def options(key, label, values):
    opts = "".join(f'<option value="{h(x)}">{h(x)}</option>' for x in sorted(set(values)))
    return f'<label class="sel"><span>{label}</span><select name="{key}"><option value="">全部</option>{opts}</select></label>'

def article(p):
    tags = "".join(f'<span class="tag">{h(x)}</span>' for x in p["techniques"])
    refs = [link(p["paper"], "论文")]
    if p["venueSource"] and p["venueSource"] != p["paper"]:
        refs.append(link(p["venueSource"], "发表记录"))
    if p["code"]:
        refs.append(link(p["code"], "代码"))
    term = " ".join([p["family"], FAMILIES[p["family"]][0], p["name"], p["title"], *p["authors"], p["summary"], p["training"], *[TECH[t] for t in p["techniques"]]])
    attributes = {"family":p["family"], "goal":p["objective"], "tech":"|".join(p["techniques"]), "venue":p["venue"], "year":p["year"], "search":term}
    attrs = " ".join(f'data-{k}="{h(v)}"' for k,v in attributes.items())
    venue = h(p["venue"]) if p["venue"] != "arXiv" else "arXiv · 预印本记录"
    return f'''<article class="paper" {attrs}><div class="pub">{venue}<b>{p["year"]}</b></div><div class="paperbody">
<h4>{h(p["name"])}</h4><div class="formal" lang="en">{h(p["title"])}</div>
<p>{h(p["summary"])}</p><div class="tags"><span class="intent">{h(p["objective"])}</span>{tags}</div>
<details><summary>训练条件与作者</summary><p>{h(p["training"])}</p><small>{h(" · ".join(p["authors"]))}</small></details></div>
<div class="refs">{"".join(refs)}</div></article>'''

def catalogue(free):
    track, route = ("training-free","index.html") if free else ("training-required","training.html")
    items = [p for p in papers if p["track"] == track]
    headline = "Training-free" if free else "Training-aware"
    intro = ("在冻结的基础模型上减少计算，或通过推理时干预改善输出。条目标明所需的校准数据、额外前向与采样条件。" if free else
             "通过微调、蒸馏、训练辅助模块或测试时优化，换取推理效率与可控性。每条记录标明需要学习的参数。")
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
        for tech in sorted({p["techniques"][0] for p in group}):
            rows = sorted((p for p in group if p["techniques"][0] == tech), key=lambda p: (-p["year"],p["name"]))
            subgroups.append(f'<section class="techgroup"><h3>{h(tech)} <small>{h(TECH[tech])}</small></h3>{"".join(map(article,rows))}</section>')
        sections.append(f'<section class="familyblock" id="{slug}"><h2>{h(family)} <small>{h(subtitle)}</small></h2>{"".join(subgroups)}</section>')
    total = len(items)
    hero = f'''<section class="hero"><div><p class="kicker"><i></i> 基础模型推理优化论文库</p>
<h1 lang="en">{headline}<br><em>inference.</em></h1><p class="lead">{intro}</p>
<div class="facts"><span><b>{total}</b> 方法配置</span><span><b>{len(counts)}</b> 模型方向</span><span><b>{len(set(t for p in items for t in p["techniques"]))}</b> 技术类别</span></div></div>
<aside class="distribution"><div class="boxcap"><b>各模型收录量</b><span>方法数</span></div>{"".join(dist)}</aside></section>'''
    filters = options("tech","技术", [t for p in items for t in p["techniques"]]) + options("goal","目标",[p["objective"] for p in items]) + options("venue","会议 / 期刊",[p["venue"] for p in items]) + options("year","年份",[p["year"] for p in items])
    body = f'''{hero}<div class="catalog" id="catalog"><aside class="rail"><div class="railbox"><h2>模型方向</h2><button type="button" data-family-btn="" aria-pressed="true">全部方向 <b>{total}</b></button>{"".join(side)}</div></aside>
<div class="content"><div class="contenthead"><h2>论文索引</h2><span class="result" role="status">{total} 个方法配置</span></div>
<form class="filters" id="filters"><label class="search"><span aria-hidden="true">⌕</span><input type="search" name="q" aria-label="搜索论文" placeholder="搜索方法、论文、作者或技术…"></label><div class="controls">{filters}<button type="reset">重置</button></div></form>
<div id="empty" hidden>没有匹配的论文。<button type="button" id="clear-empty">清除筛选</button></div>{"".join(sections)}</div></div>'''
    page(route,body,track)

def heading(first,second,desc):
    return f'<section class="pagehead"><p class="kicker"><i></i> 基础模型推理优化论文库</p><h1>{first} <em>{second}</em></h1><p class="lead">{desc}</p></section>'

def metrics():
    content = heading("Benchmark","tables.","每组成绩取自同一篇论文的同一张表。阅读时先看模型、硬件和输入设置，再按目标指标排序。")
    jumps = []
    for i,b in enumerate(boards,1):
        jumps.append(f'<a href="#table-{i}">{h(b["title"])}</a>')
    content += '<div class="jump">' + "".join(jumps) + '</div>'
    for i,b in enumerate(boards,1):
        headers = "".join(f'<th scope="col"><button type="button" class="sort" data-col="{j}">{h(c)}</button></th>' for j,c in enumerate(b["columns"],1))
        rows = "".join('<tr><th scope="row">'+h(row[0])+'</th>'+"".join('<td>'+h(v)+'</td>' for v in row[1:])+'</tr>' for row in b["rows"])
        content += f'''<section class="board" id="table-{i}"><div class="boardhead"><div><span class="over">{h(b["family"])}</span><h2>{h(b["title"])}</h2></div>{link(b["source"],"论文原表")}</div><p>{h(b["protocol"])}</p>
<div class="tablewrap"><table aria-label="{h(b["title"])}"><thead><tr><th scope="col">方法 / 配置</th>{headers}</tr></thead><tbody>{rows}</tbody></table></div><small>{h(b["note"])}</small></section>'''
    page("benchmarks.html",content,"benchmarks")

def resource_page():
    intro = heading("Surveys &","resources.","论文目录用于扩展检索，公开榜单与任务基准可追溯具体评测。")
    intro += '<section class="rules"><h2>收录口径</h2><p>以具体方法配置为单位。免训练允许读取校准统计、搜索阈值和更新样本 latent。需要训练的配置包括学习新预测器、训练学生模型、微调权重，以及对测试样本拟合提示参数。两种变体可分别入库。</p><p>会议主会、Findings、期刊与 arXiv 分列。年份采用所引发表或录用记录的年份。标为 arXiv 的条目目前引用预印本记录。收录范围包括机器人、机器学习、视觉、多媒体和 NLP 的精选工作。</p></section>'
    for title,public in [("公开榜单与评测基准",True),("专项综述与论文汇总",False)]:
        chosen = [r for r in resources if (r["kind"] in ["公开榜单","评测基准","评测数据"]) == public]
        cards = "".join(f'<article><span class="over">{h(r["family"])} · {h(r["kind"])}</span><h3>{link(r["url"],r["title"])}</h3><p>{h(r["summary"])}</p></article>' for r in chosen)
        intro += f'<section class="resgroup"><h2>{title}</h2><div class="resgrid">{cards}</div></section>'
    page("resources.html",intro,"resources")

def readme():
    lines=["# Awesome Training-Free Inference","",
           "面向基础模型的推理加速与推理引导（steering）论文目录。覆盖 VLA、WAM、MLLM、VGGT / 3D、视频生成、图像生成、LLM 与视觉分割。","",
           f"[免训练方法]({WEB}) · [需要训练的方法]({WEB}training.html) · [指标对照]({WEB}benchmarks.html) · [综述与公开榜单]({WEB}resources.html)","",
           f"核对日期 {DATE}。共 {len(set(p['paper'] for p in papers))} 篇方法论文、{len(papers)} 个配置与 {len(boards)} 组同协议对照。","",
           "免训练配置可使用校准样本和额外前向。训练类配置包括蒸馏、微调、学习辅助网络和测试时参数优化。下表保留各方法的技术标签和出处，网站另提供中文方法摘要、训练条件及作者。",""]
    for track,heading_text in [("training-free","免训练"),("training-required","需要训练")]:
        lines += ["## "+heading_text,""]
        for family in FAMILIES:
            group = sorted([p for p in papers if p["track"]==track and p["family"]==family],key=lambda p:(p["techniques"][0],-p["year"],p["name"]))
            lines += ["### "+family,"","| 方法 | 技术 | 目标 | 出处 |","| --- | --- | --- | --- |"]
            for p in group:
                lines += [f"| [{p['name']}]({p['paper']}) | {' · '.join(p['techniques'])} | {p['objective']} | [{p['venue']} {p['year']}]({p['venueSource'] or p['paper']}) |"]
            lines += [""]
    lines += ["## 数据与维护","","编辑 [论文数据](data/papers.json)、[指标数据](data/benchmarks.json) 或 [资源数据](data/resources.json)，运行 `python build.py` 生成网页及此目录。直接打开 `index.html` 即可离线浏览已收录数据。",""]
    write("README.md","\n".join(lines))

if __name__ == "__main__":
    catalogue(True)
    catalogue(False)
    metrics()
    resource_page()
    readme()

