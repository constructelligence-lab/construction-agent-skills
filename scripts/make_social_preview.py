#!/usr/bin/env python3
"""Render assets/social-preview.png (1280x640) from the skill index.

Writes assets/social-preview.html, then screenshots it with headless Chrome if one is found
(set CHROME=/path/to/chrome to override). Counts come from the skills, so re-run this after
adding a skill. Upload the PNG in GitHub: Settings > General > Social preview.
"""
from __future__ import annotations

import html
import os
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_index as bi  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COLOURS = ["#0a66d8", "#5b4cc4", "#0f9a8e", "#2f9e44", "#d9480f", "#c2255c", "#0b7285",
           "#9c36b5", "#1971c2", "#e03131", "#b08900", "#5c7cfa", "#087f5b", "#495057"]
CHROME_PATHS = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                "google-chrome", "chromium", "chromium-browser"]


def page() -> str:
    entries = bi.load_skills()
    counts = Counter(e["section"] for e in entries)
    sections = [s for s in bi.SECTION_ORDER if counts[s]]
    total = len(entries)
    cards = "".join(
        f'<div class="c"><div class="h"><i style="background:{COLOURS[i % len(COLOURS)]}"></i>{html.escape(s)}</div>'
        f'<div class="n" style="color:{COLOURS[i % len(COLOURS)]}">{counts[s]}<small> skill{"s" if counts[s] > 1 else ""}</small></div></div>'
        for i, s in enumerate(sections))
    cards += ('<div class="c" style="grid-column:span 2"><div class="h">Reviewable drafts, never final answers</div><p>Every skill asks for its inputs, shows a worked '
              'example and produces a draft a named person signs off.</p></div>')
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}} body{{width:1280px;height:640px;background:#f4f5f7;font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;color:#1c1d21;overflow:hidden;position:relative}}
.l{{position:absolute;left:64px;top:64px;width:540px}} .repo{{font-size:21px;color:#6b6e76}}
h1{{font-size:66px;line-height:1.02;letter-spacing:-1.5px;margin:26px 0 26px}}
.sub{{font-size:25px;line-height:1.42;color:#3a3c42}} .sub b{{color:#1c1d21}}
.works{{margin-top:26px;font-size:16px;color:#6b6e76}}
.site{{position:absolute;left:64px;bottom:50px;font-size:22px;font-weight:700;color:#0a66d8}}
.p{{position:absolute;right:24px;top:92px;width:612px;background:#fff;border-radius:18px;box-shadow:0 10px 40px rgba(0,0,0,.12);padding:26px 26px 24px}}
.p h2{{font-size:25px;letter-spacing:-.4px}} .p .t{{font-size:11.5px;color:#6b6e76;margin:5px 0 16px}}
.g{{display:grid;grid-template-columns:repeat(4,1fr);gap:9px}}
.c{{background:#fff;border:1px solid #e6e7ea;border-radius:10px;padding:9px 10px;height:74px;box-shadow:0 1px 3px rgba(0,0,0,.05);display:flex;flex-direction:column;justify-content:space-between}}
.h{{font-size:10.5px;font-weight:600;line-height:1.25}} .h i{{display:inline-block;width:7px;height:7px;border-radius:50%;margin-right:5px;vertical-align:1px}}
.n{{font-size:22px;font-weight:700}} .n small{{font-size:9.5px;color:#6b6e76;font-weight:400}}
.c p{{font-size:9.5px;color:#55585f;line-height:1.35}}
</style></head><body>
<div class="l"><div class="repo">constructelligence-lab / construction-agent-skills</div>
<h1>Construction agent skills</h1>
<div class="sub"><b>{total} free AI agent skills</b> for real construction work: RFIs, submittals, pay apps, delay, safety, estimating.</div>
<div class="works">Claude Code · Codex · Cursor · Gemini CLI · Copilot · any SKILL.md agent</div></div>
<div class="site">constructelligence.co</div>
<div class="p"><h2>{total} agent skills</h2><div class="t">Install in one line. Each one is tested for triggering and ships a worked example.</div>
<div class="g">{cards}</div></div>
</body></html>"""


def main() -> int:
    out_html = ROOT / "assets" / "social-preview.html"
    out_png = ROOT / "assets" / "social-preview.png"
    out_html.write_text(page(), encoding="utf-8")
    chrome = os.environ.get("CHROME") or next(
        (p for p in CHROME_PATHS if Path(p).exists() or shutil.which(p)), None)
    if not chrome:
        print(f"wrote {out_html.relative_to(ROOT)}; no Chrome found, screenshot it at 1280x640 yourself")
        return 0
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1280,640", f"--screenshot={out_png}", out_html.as_uri()],
                   check=True, capture_output=True)
    print(f"wrote {out_png.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
