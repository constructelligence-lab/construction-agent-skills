#!/usr/bin/env python3
"""Build the static website for GitHub Pages from the skills. Standard library only.

Usage:
  python3 scripts/build_site.py [--out site] [--base-url https://constructelligence-lab.github.io/construction-agent-skills]

Writes one page per skill (with its worked example), one page per section, a searchable home page, an
install page, sitemap.xml, robots.txt, llms.txt and llms-full.txt (for AI search and agents), a 404 page
and .nojekyll. Every page has a canonical URL, a meta description, Open Graph and Twitter tags and JSON-LD.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_index as bi  # noqa: E402

REPO = "https://github.com/constructelligence-lab/construction-agent-skills"
RAW = "https://raw.githubusercontent.com/constructelligence-lab/construction-agent-skills/main"
SITE_NAME = "Construction agent skills"
ORG = "Constructelligence"
ORG_URL = "https://constructelligence.co"

# Search-friendly landing copy for each section page.
SECTION_SEO = {
    "Start here": ("Find the right construction AI skill", "Describe a construction task and let your AI agent pick and start the right skill."),
    "Preconstruction": ("AI skills for preconstruction", "AI agent skills for bid go/no-go decisions, constructability reviews and sequencing options before a construction job is priced."),
    "Estimating and takeoff": ("AI skills for construction estimating and takeoff", "AI agent skills that check estimates and takeoffs, stress-test productivity, write change order narratives and find value engineering savings."),
    "Architecture and design": ("AI skills for architects and designers", "AI agent skills for design briefs, specification sections, building code and accessibility checklists, and design review agendas."),
    "Visualisation and rendering": ("AI skills for architectural rendering", "AI agent skills for photorealistic architectural render prompts, interior image iteration and render critique before a client sees it."),
    "Engineering": ("AI skills for structural and MEP coordination", "AI agent skills for structural load path sense checks and MEP clash triage, as questions for the engineer, never as design."),
    "Scheduling and planning": ("AI skills for construction scheduling", "AI agent skills for schedule narratives, lookahead constraint sweeps, weekly progress reports and time impact analysis for delay claims."),
    "Site and field operations": ("AI skills for site managers and superintendents", "AI agent skills that turn site notes, photos and meetings into daily reports, RFIs, punch lists and meeting minutes."),
    "Quality, documents and closeout": ("AI skills for submittals, QA/QC and closeout", "AI agent skills for submittal review, submittal registers, drawing revision checks, inspection and test plans, closeout and defect claims."),
    "Safety and compliance": ("AI skills for construction safety", "AI agent skills for job safety analyses, method statements, toolbox talks and site safety inspection reports, written with a competent person."),
    "Contracts and commercial": ("AI skills for construction contracts and commercial work", "AI agent skills for contract risk reviews, notices, pay application checks, bid levelling, subcontractor prequalification and cost forecasts."),
    "Business development": ("AI skills for construction proposals and case studies", "AI agent skills for tailoring construction proposals to the client's criteria and writing case studies from the facts."),
    "Automation and analysis": ("AI skills for BIM and job cost automation", "AI agent skills that write and run Python for IFC data extraction and job cost analysis."),
}

FAQ = [
    ("What are construction agent skills?",
     "Folders of instructions that teach an AI agent such as Claude Code, Codex or Cursor how to do a specific construction task: what to ask for, the steps, what a good answer looks like and what it must never do. Each one has a worked example, and some include templates and scripts."),
    ("Can AI write an RFI, a daily report or a punch list?",
     "Yes, as a draft for a person to review. The rfi-drafting, daily-report-from-notes and punch-list-from-photos skills turn notes and photos into documents in the usual formats, and mark anything unclear for confirmation instead of inventing it."),
    ("Which AI tools do the skills work with?",
     "Claude Code (as a plugin with slash commands), the Claude apps (as uploaded skills), OpenAI Codex, and any agent that reads AGENTS.md, including Cursor, Gemini CLI and GitHub Copilot. The files are plain Markdown, so they also work as knowledge files in ChatGPT and Gemini."),
    ("Will the AI make up rates, code requirements or clause numbers?",
     "The skills are written to stop that. They leave rates, loads, code requirements, clause numbers and dates as marked blanks for you to fill, and the arithmetic in estimates and pay applications is checked by scripts rather than by the model."),
    ("Are the skills free to use commercially?",
     "Yes. They are released under CC BY 4.0: adapt them to your trades, regions and contract forms and use them commercially, with credit to Constructelligence."),
    ("Is it safe to paste project information into an AI tool?",
     "Use a business tier whose terms exclude your data from training, and follow your company's rules on what may be shared. Never paste contracts under negotiation, bid pricing, personal data or anything under an NDA. Every skill ends with guardrails for its own subject."),
]

CSS = """
:root{--bg:#fbfbfd;--card:#fff;--text:#1d1d1f;--sub:#6e6e73;--edge:#e5e5ea;--accent:#0062cc;--code:#f5f5f7;--chip:#eef4ff}
@media (prefers-color-scheme:dark){:root{--bg:#111113;--card:#1c1c1e;--text:#f5f5f7;--sub:#a1a1a6;--edge:#38383a;--accent:#4ea1ff;--code:#2c2c2e;--chip:#1d2a3a}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Helvetica,Arial,sans-serif}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
header.top{border-bottom:1px solid var(--edge);background:var(--card)}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
header.top .wrap{display:flex;gap:20px;align-items:center;height:56px}
header.top .brand{font-weight:700;color:var(--text)}header.top nav{display:flex;gap:16px;margin-left:auto;font-size:15px}
main{padding:28px 0 60px}h1{font-size:clamp(28px,4vw,40px);line-height:1.15;letter-spacing:-.02em;margin:.2em 0 .4em}
h2{font-size:22px;margin:1.8em 0 .5em}h3{font-size:18px;margin:1.4em 0 .4em}
.lead{font-size:18px;color:var(--sub);max-width:780px}
.crumbs{font-size:14px;color:var(--sub)}
code,pre{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:14px;background:var(--code);border-radius:6px}
code{padding:1px 5px}pre{padding:14px 16px;overflow:auto;line-height:1.45}pre code{padding:0;background:none}
table{border-collapse:collapse;width:100%;margin:1em 0;font-size:15px;display:block;overflow-x:auto}
th,td{border:1px solid var(--edge);padding:7px 10px;text-align:left;vertical-align:top}th{background:var(--code)}
blockquote{margin:1em 0;padding:4px 16px;border-left:4px solid var(--edge);color:var(--sub)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px;margin:16px 0}
.card{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:16px 18px;display:flex;flex-direction:column;gap:6px}
.card h3{margin:0;font-size:17px}.card p{margin:0;color:var(--sub);font-size:15px}
.chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:6px}
.chip{font-size:12px;background:var(--chip);border-radius:999px;padding:2px 9px;color:var(--text)}
.search{width:100%;max-width:640px;font-size:17px;padding:12px 16px;border-radius:12px;border:1px solid var(--edge);background:var(--card);color:var(--text)}
.box{background:var(--card);border:1px solid var(--edge);border-radius:14px;padding:4px 22px 14px;margin:20px 0}.box>h2:first-child{margin-top:.8em}
.muted{color:var(--sub);font-size:14px}.cta{display:inline-block;background:var(--accent);color:#fff;border-radius:10px;padding:9px 16px;font-weight:600}
.cta:hover{text-decoration:none;opacity:.9}.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0}
footer{border-top:1px solid var(--edge);padding:24px 0;color:var(--sub);font-size:14px}
[hidden]{display:none!important}
"""

SEARCH_JS = """
const q=document.getElementById('q'),cards=[...document.querySelectorAll('[data-search]')],count=document.getElementById('count');
function run(){const t=q.value.toLowerCase().trim().split(/\\s+/).filter(Boolean);let n=0;
cards.forEach(c=>{const ok=t.every(w=>c.dataset.search.includes(w));c.hidden=!ok;if(ok)n++});
document.querySelectorAll('section[data-section]').forEach(s=>{s.hidden=![...s.querySelectorAll('[data-search]')].some(c=>!c.hidden)});
count.textContent=t.length?n+' matching skills':'';history.replaceState(null,'',t.length?'?q='+encodeURIComponent(q.value):location.pathname)}
q.addEventListener('input',run);const p=new URLSearchParams(location.search).get('q');if(p){q.value=p;run()}
"""


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


# ── a small Markdown renderer: enough for the skills' own files ──────────────────────────────────────────

def inline(text: str, link) -> str:
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append(f"<code>{esc(part[1:-1])}</code>")
            continue
        s = esc(part)
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{esc(link(html.unescape(m.group(2))))}">{m.group(1)}</a>', s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", s)
        out.append(s)
    return "".join(out)


def render_list(lines: list[str], link) -> str:
    """lines: list items with their original indentation; handles nesting by indent."""
    def parse(i: int, indent: int) -> tuple[str, int]:
        ordered = bool(re.match(r"\s*\d+\.\s", lines[i]))
        items = []
        while i < len(lines):
            ln = lines[i]
            cur = len(ln) - len(ln.lstrip())
            m = re.match(r"\s*(?:[-*]|\d+\.)\s+(.*)", ln)
            if cur < indent or not m:
                if cur < indent:
                    break
                # continuation line of the previous item
                if items:
                    items[-1] += " " + inline(ln.strip(), link)
                i += 1
                continue
            if cur > indent:
                sub, i = parse(i, cur)
                items[-1] += sub
                continue
            items.append(inline(m.group(1), link))
            i += 1
        tag = "ol" if ordered else "ul"
        return f"<{tag}>" + "".join(f"<li>{it}</li>" for it in items) + f"</{tag}>", i

    out, i = [], 0
    while i < len(lines):
        block, i = parse(i, len(lines[i]) - len(lines[i].lstrip()))
        out.append(block)
    return "".join(out)


def markdown(text: str, link, shift: int = 0) -> str:
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            out.append(f"<pre><code>{esc(chr(10).join(lines[i + 1:j]))}</code></pre>")
            i = j + 1
            continue
        m = re.match(r"(#{1,6})\s+(.*)", ln)
        if m:
            level = min(6, len(m.group(1)) + shift)
            title = m.group(2).strip()
            out.append(f'<h{level} id="{slug(title)}">{inline(title, link)}</h{level}>')
            i += 1
            continue
        if re.match(r"^-{3,}\s*$", ln):
            out.append("<hr>")
            i += 1
            continue
        if ln.lstrip().startswith("|"):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(lines[i].strip().strip("|"))
                i += 1
            cells = [[c.strip() for c in re.split(r"(?<!\\)\|", r)] for r in rows]
            body = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c) for c in r if c)]
            head, rest = body[0], body[1:]
            out.append("<table><thead><tr>" + "".join(f"<th>{inline(c, link)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c, link)}</td>" for c in r) + "</tr>" for r in rest) + "</tbody></table>")
            continue
        if ln.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(lines[i][1:].strip())
                i += 1
            out.append("<blockquote>" + markdown("\n".join(quote), link) + "</blockquote>")
            continue
        if re.match(r"\s*(?:[-*]|\d+\.)\s+", ln):
            items = []
            while i < len(lines) and lines[i].strip() and (re.match(r"\s*(?:[-*]|\d+\.)\s+", lines[i]) or lines[i].startswith(" ")):
                items.append(lines[i])
                i += 1
            out.append(render_list(items, link))
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"(#{1,6}\s|```|\||>|\s*(?:[-*]|\d+\.)\s)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        if para:
            out.append(f"<p>{inline(' '.join(para), link)}</p>")
        else:
            i += 1
    return "\n".join(out)


# ── pages ────────────────────────────────────────────────────────────────────────────────────────────

def page(base: str, path: str, title: str, description: str, body: str, jsonld: list[dict], extra_head: str = "") -> str:
    url = f"{base}/{path}"
    og = f"{base}/og.png"
    ld = "".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in jsonld)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{esc(url)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{esc(url)}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1280"><meta property="og:image:height" content="640">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(description)}">
<meta name="twitter:image" content="{og}">
<meta name="theme-color" content="#0062cc">
<link rel="alternate" type="text/plain" title="llms.txt" href="{base}/llms.txt">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230062cc'/%3E%3Cpath d='M14 46h36M20 46V26l12-8 12 8v20' stroke='white' stroke-width='5' fill='none' stroke-linejoin='round'/%3E%3C/svg%3E">
<style>{CSS}</style>
{ld}{extra_head}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{base}/">{SITE_NAME}</a>
<nav><a href="{base}/#skills">Skills</a><a href="{base}/install/">Install</a><a href="{base}/#faq">FAQ</a><a href="{REPO}">GitHub</a></nav>
</div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">
{SITE_NAME} — CC BY 4.0, by <a href="{ORG_URL}">{ORG}</a>. Every skill produces a draft that a named person reviews.
· <a href="{REPO}">Source on GitHub</a> · <a href="{REPO}/issues/new?template=skill_request.md">Request a skill</a>
</div></footer>
</body>
</html>
"""


def meta_description(text: str, limit: int = 158) -> str:
    text = " ".join(text.split())
    if len(text) <= limit:
        return text
    cut = text[:limit].rsplit(" ", 1)[0].rstrip(",;:—-")
    return cut + "…"


def skill_body(entry: dict) -> tuple[str, str]:
    path = ROOT / entry["path"]
    text = bi.FRONT_MATTER.sub("", path.read_text(encoding="utf-8"), count=1)
    text = text.split("\n---\n\n*Part of the construction agent skills library", 1)[0]
    text = text.lstrip()
    text = re.sub(r"^# .*\n", "", text, count=1)
    # the intro paragraph is already shown as the lead, so start at the first H2
    idx = text.find("\n## ")
    if idx != -1:
        text = text[idx + 1:]
    return text, path.parent.name


def plain(text: str) -> str:
    """Strip inline markdown (links, emphasis, code) for summaries and meta text."""
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    return re.sub(r"[*`]", "", text)


def build(out: Path, base: str) -> int:
    entries = bi.load_skills()
    for e in entries:
        e["summary"] = plain(e["summary"])
        e["description"] = plain(e["description"])
    by_name = {e["name"]: e for e in entries}
    today = date.today().isoformat()
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    (out / ".nojekyll").write_text("", encoding="utf-8")
    urls: list[tuple[str, str]] = []

    def write(rel: str, content: str, lastmod: str = today) -> None:
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        if rel.endswith("index.html"):
            urls.append((rel[: -len("index.html")], lastmod))

    def card(e: dict) -> str:
        words = " ".join([e["name"].replace("-", " "), e["title"], e["description"], e["section"], " ".join(e["tags"])]).lower()
        tags = "".join(f'<span class="chip">{esc(t)}</span>' for t in e["tags"])
        extra = '<span class="chip">script</span>' if e["has_scripts"] else ""
        return (f'<article class="card" data-search="{esc(words)}"><h3><a href="{base}/skills/{e["name"]}/">{esc(e["title"])}</a></h3>'
                f'<p>{esc(e["summary"])}</p><div class="chips">{tags}{extra}</div></article>')

    sections = [s for s in bi.SECTION_ORDER if any(e["section"] == s for e in entries)]

    # skill pages
    for e in entries:
        text, folder = skill_body(e)

        def link(target: str, folder=folder) -> str:
            if "://" in target or target.startswith("#") or target.startswith("mailto:"):
                return target
            m = re.match(r"\.\./([a-z0-9-]+)/SKILL\.md$", target)
            if m and m.group(1) in by_name:
                return f"{base}/skills/{m.group(1)}/"
            if target.startswith("examples/"):
                return "#worked-example-in-full"
            return f"{REPO}/blob/main/skills/{folder}/{target}"

        content = markdown(text, link, shift=1)
        example_html = ""
        if e["example"]:
            ex_text = (ROOT / e["example"]).read_text(encoding="utf-8")
            ex_text = re.sub(r"^# .*\n", "", ex_text, count=1)

            def ex_link(target: str, folder=folder) -> str:
                if "://" in target:
                    return target
                return f"{REPO}/blob/main/skills/{folder}/examples/{target}"
            example_html = f'<section class="box"><h2 id="worked-example-in-full">Worked example</h2>{markdown(ex_text, ex_link, shift=1)}</section>'
        related = [r for r in entries if r["section"] == e["section"] and r["name"] != e["name"]]
        related_html = "".join(f'<li><a href="{base}/skills/{r["name"]}/">{esc(r["title"])}</a> — {esc(r["summary"])}</li>' for r in related)
        install = (f'<pre><code>/plugin marketplace add constructelligence-lab/construction-agent-skills\n'
                   f'/plugin install construction@construction-skills</code></pre>'
                   f'<p class="muted">Or just this skill, for Claude Code, Codex or any folder:</p>'
                   f'<pre><code>curl -fsSL {RAW}/scripts/install.sh | bash -s -- claude --only {e["name"]}</code></pre>')
        title = f"{e['title']} — AI skill for construction"
        if len(title) > 65:
            title = f"{e['title']} — AI agent skill"
        desc = meta_description(e["description"])
        body = f"""<p class="crumbs"><a href="{base}/">Skills</a> › <a href="{base}/sections/{slug(e['section'])}/">{esc(e['section'])}</a></p>
<h1>{esc(e['title'])}</h1>
<p class="lead">{esc(e['summary'])}</p>
<div class="row"><a class="cta" href="{base}/install/">Install</a><a href="{REPO}/blob/main/{e['path']}">View SKILL.md on GitHub</a><span class="muted">Skill name: <code>{e['name']}</code> · CC BY 4.0 · updated {e['updated']}</span></div>
<section class="box"><h2>When to use it</h2><p>{esc(e['description'])}</p></section>
{content}
{example_html}
<h2>Install this skill</h2>
{install}
{f'<h2>Related skills in {esc(e["section"])}</h2><ul>{related_html}</ul>' if related_html else ''}
"""
        ld = [
            {"@context": "https://schema.org", "@type": "TechArticle", "headline": e["title"], "description": e["description"],
             "url": f"{base}/skills/{e['name']}/", "dateModified": e["updated"], "inLanguage": "en",
             "license": "https://creativecommons.org/licenses/by/4.0/", "keywords": ", ".join(e["tags"]),
             "about": "Construction", "author": {"@type": "Organization", "name": ORG, "url": ORG_URL},
             "isPartOf": {"@type": "WebSite", "name": SITE_NAME, "url": f"{base}/"}},
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                {"@type": "ListItem", "position": 1, "name": "Skills", "item": f"{base}/"},
                {"@type": "ListItem", "position": 2, "name": e["section"], "item": f"{base}/sections/{slug(e['section'])}/"},
                {"@type": "ListItem", "position": 3, "name": e["title"], "item": f"{base}/skills/{e['name']}/"}]},
        ]
        write(f"skills/{e['name']}/index.html", page(base, f"skills/{e['name']}/", title, desc, body, ld), e["updated"])

    # section pages
    for sec in sections:
        group = [e for e in entries if e["section"] == sec]
        heading, desc = SECTION_SEO.get(sec, (sec, bi.SECTION_BLURB.get(sec, "")))
        body = (f'<p class="crumbs"><a href="{base}/">Skills</a> › {esc(sec)}</p><h1>{esc(heading)}</h1><p class="lead">{esc(desc)}</p>'
                f'<div class="grid">{"".join(card(e) for e in group)}</div>'
                f'<p class="muted">All skills are free under CC BY 4.0 and work in Claude Code, Codex, Cursor, Gemini CLI and other agents. <a href="{base}/install/">How to install</a>.</p>')
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": heading, "description": desc, "url": f"{base}/sections/{slug(sec)}/",
               "hasPart": [{"@type": "TechArticle", "headline": e["title"], "url": f"{base}/skills/{e['name']}/"} for e in group]}]
        write(f"sections/{slug(sec)}/index.html", page(base, f"sections/{slug(sec)}/", f"{heading} | {SITE_NAME}", meta_description(desc), body, ld))

    # home
    total = len(entries)
    blocks = []
    for sec in sections:
        group = [e for e in entries if e["section"] == sec]
        blocks.append(f'<section data-section><h2 id="{slug(sec)}"><a href="{base}/sections/{slug(sec)}/">{esc(sec)}</a></h2>'
                      f'<p class="muted">{esc(bi.SECTION_BLURB.get(sec, ""))}</p><div class="grid">{"".join(card(e) for e in group)}</div></section>')
    faq_html = "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in FAQ)
    home_desc = (f"{total} free AI agent skills for construction: RFIs, daily reports, punch lists, estimates, submittals, "
                 "pay applications, schedules, safety and contracts. For Claude Code, Codex, Cursor and more.")
    body = f"""<h1>AI agent skills for construction</h1>
<p class="lead">{total} free, open skills that make Claude Code, Codex, Cursor and other AI agents useful on real construction work — from bid go/no-go to RFIs, submittals, pay applications, delay claims and closeout. Each one asks for what it needs, follows the steps an experienced person would, shows a worked example, and never invents the numbers that matter.</p>
<div class="row"><a class="cta" href="{base}/install/">Install in one line</a><a href="{REPO}">★ Star on GitHub</a><span class="muted">CC BY 4.0 · by <a href="{ORG_URL}">{ORG}</a></span></div>
<p><label for="q" class="muted">Search the skills — try “RFI”, “pay app”, “snag”, “delay”, “submittal”</label><br>
<input id="q" class="search" type="search" placeholder="What do you need to do?" autocomplete="off"> <span id="count" class="muted"></span></p>
<div id="skills">{"".join(blocks)}</div>
<section class="box" id="faq"><h2>Frequently asked questions</h2>{faq_html}</section>
<script>{SEARCH_JS}</script>
"""
    ld = [
        {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": f"{base}/",
         "potentialAction": {"@type": "SearchAction", "target": f"{base}/?q={{search_term_string}}", "query-input": "required name=search_term_string"}},
        {"@context": "https://schema.org", "@type": "SoftwareSourceCode", "name": SITE_NAME, "description": home_desc,
         "codeRepository": REPO, "license": "https://creativecommons.org/licenses/by/4.0/", "programmingLanguage": "Markdown",
         "keywords": "construction, AI agents, agent skills, Claude Code, Codex, RFI, daily report, estimating, submittals, AEC",
         "author": {"@type": "Organization", "name": ORG, "url": ORG_URL}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
        {"@context": "https://schema.org", "@type": "ItemList", "name": "Construction agent skills", "numberOfItems": total,
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": f"{base}/skills/{e['name']}/", "name": e["title"]} for i, e in enumerate(entries)]},
    ]
    write("index.html", page(base, "", f"AI agent skills for construction — {total} free skills for Claude Code, Codex and more", home_desc, body, ld))

    # install page, from docs/install.md
    def install_link(target: str) -> str:
        return target if "://" in target else f"{REPO}/blob/main/docs/{target}"
    install_md = re.sub(r"^# .*\n", "", (ROOT / "docs" / "install.md").read_text(encoding="utf-8"), count=1)
    write("install/index.html", page(base, "install/", f"Install construction AI skills in Claude Code, Codex, Cursor and more | {SITE_NAME}",
                                     "Install the construction agent skills in Claude Code, the Claude apps, OpenAI Codex, Cursor, Gemini CLI, GitHub Copilot, ChatGPT or any agent, in one line.",
                                     f'<p class="crumbs"><a href="{base}/">Skills</a> › Install</p><h1>Install the skills</h1>' + markdown(install_md, install_link, shift=0),
                                     [{"@context": "https://schema.org", "@type": "HowTo", "name": "Install the construction agent skills",
                                       "step": [{"@type": "HowToStep", "text": "Claude Code: /plugin marketplace add constructelligence-lab/construction-agent-skills, then /plugin install construction@construction-skills"},
                                                {"@type": "HowToStep", "text": "Other agents: run the one-line installer with the target claude, codex or agents-md"}]}]))

    # 404
    (out / "404.html").write_text(page(base, "404.html", f"Not found | {SITE_NAME}", "Page not found.",
                                       f'<h1>Not found</h1><p>Try the <a href="{base}/">skill search</a>.</p>', []), encoding="utf-8")

    # social image
    og = ROOT / "assets" / "social-preview.png"
    if og.exists():
        shutil.copy(og, out / "og.png")

    # extra static files served from the site root (search-engine verification files, CNAME)
    extra = ROOT / "site-extra"
    if extra.is_dir():
        for f in sorted(extra.iterdir()):
            if f.is_file() and not f.name.startswith(".") and f.name != "README.md":
                shutil.copy(f, out / f.name)

    # sitemap, robots, llms.txt
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for rel, lastmod in sorted(urls):
        sm.append(f"  <url><loc>{esc(base + '/' + rel)}</loc><lastmod>{lastmod}</lastmod></url>")
    sm.append("</urlset>")
    (out / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    (out / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")

    llms = [f"# {SITE_NAME}", "",
            f"> {total} open agent skills (CC BY 4.0) for construction work: preconstruction, estimating, design, rendering, "
            "engineering, scheduling, site operations, quality and closeout, safety, contracts and commercial, business "
            "development and automation. Each skill is a SKILL.md with inputs to collect, steps, a worked example and guardrails.", "",
            f"Install: `/plugin marketplace add constructelligence-lab/construction-agent-skills` in Claude Code, or "
            f"`curl -fsSL {RAW}/scripts/install.sh | bash -s -- claude|codex|agents-md`. Source: {REPO}", ""]
    for sec in sections:
        llms.append(f"## {sec}")
        llms.append("")
        for e in [e for e in entries if e["section"] == sec]:
            llms.append(f"- [{e['title']}]({RAW}/{e['path']}): {e['summary']}")
        llms.append("")
    llms += ["## Optional", "", f"- [All skills in one file]({base}/llms-full.txt)", f"- [Install guide]({RAW}/docs/install.md)", ""]
    (out / "llms.txt").write_text("\n".join(llms), encoding="utf-8")
    full = [f"# {SITE_NAME} — all skills", "", f"Source: {REPO} · Licence: CC BY 4.0", ""]
    for e in entries:
        full.append(f"\n\n<!-- skill: {e['name']} -->\n")
        full.append((ROOT / e["path"]).read_text(encoding="utf-8"))
    (out / "llms-full.txt").write_text("\n".join(full), encoding="utf-8")

    print(f"built {len(urls)} pages into {out} for {base}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", type=Path, default=ROOT / "site")
    parser.add_argument("--base-url", default="https://constructelligence-lab.github.io/construction-agent-skills")
    args = parser.parse_args()
    return build(args.out, args.base_url.rstrip("/"))


if __name__ == "__main__":
    sys.exit(main())
