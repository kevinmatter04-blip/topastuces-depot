#!/usr/bin/env python3
"""
generate_pdf.py — turns prompts.json into the client guide (HTML + PDF).

Usage:
    python generate_pdf.py

What it does:
  1. Reads prompts.json and guide_pdf_template.html (same folder).
  2. Writes guide.html (the full guide, ready to print).
  3. Makes guide.pdf with the first free tool it finds:
       a) WeasyPrint (pip install weasyprint), or
       b) Google Chrome / Chromium / Microsoft Edge already installed on your computer.
     If neither is found: open guide.html in Chrome -> Ctrl+P -> "Save as PDF"
     (Paper: Letter, Margins: Default, tick "Background graphics").

Only uses the Python standard library (WeasyPrint is optional).
"""
import html
import json
import os
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROMPTS = HERE / "prompts.json"
TEMPLATE = HERE / "guide_pdf_template.html"
OUT_HTML = HERE / "guide.html"
OUT_PDF = HERE / "guide.pdf"

BRAND = "TopAstuces"  # <- your shop name, shown on the cover and footer

# Display info for each category (order = order in the guide)
CATEGORY_INFO = [
    ("Aesthetic Motivation & Mindset", "var(--cat1)",
     "Discipline, habits and personal growth with a dark, quiet-luxury aesthetic. Perfect for motivation and self-improvement pages."),
    ("Digital Business, Money & Productivity", "var(--cat2)",
     "Side hustles, money basics and work routines with a minimalist cozy-workspace look. Built for finance, productivity and creator niches."),
    ("Storytelling, Curiosities & Life Facts", "var(--cat3)",
     "Psychology, strange facts and mini stories in a cinematic, moody style. Made for curiosity loops and high watch time."),
    ("Educational Hooks & Quick Tips", "var(--cat4)",
     "Fast lists, mistakes to avoid and 3-step guides in a clean editorial style. Ideal for any 'teach in 20 seconds' account."),
]


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def render_card(entry: dict, accent: str) -> str:
    # keep Midjourney parameters on one line so they copy-paste cleanly
    def keep_params(text: str) -> str:
        return text.replace("--ar 9:16 --style raw", '<span class="nowrap">--ar 9:16 --style raw</span>')
    visuals = "\n".join(f'<pre class="prompt">{keep_params(esc(v))}</pre>' for v in entry["visual_broll_prompts"])
    return f"""
<article class="card" style="--accent:{accent}">
  <div class="card-head"><span class="card-id">{esc(entry['id'])}</span><h3>{esc(entry['title'])}</h3></div>
  <div class="hook">“{esc(entry['viral_hook'])}”</div>
  <div class="label">Script prompt — paste into ChatGPT / Claude</div>
  <pre class="prompt">{esc(entry['script_prompt'])}</pre>
  <div class="label">B-roll prompts (9:16) — Midjourney / Flux / Gemini / Flow</div>
  {visuals}
  <div class="audio"><b>Audio &amp; pacing:</b> {esc(entry['audio_and_pacing_tip'])}</div>
</article>"""


def build_html(entries: list) -> str:
    template = TEMPLATE.read_text(encoding="utf-8")
    toc, sections = [], []
    for n, (name, accent, blurb) in enumerate(CATEGORY_INFO, start=1):
        items = [e for e in entries if e["category"] == name]
        if not items:
            continue
        toc.append(f'<li><span class="dot" style="background:{accent}"></span>'
                   f'Part {n} — {esc(name)}<span class="count">{len(items)} prompts</span></li>')
        cards = "\n".join(render_card(e, accent) for e in items)
        index = "\n    ".join(
            f'<li><span class="pid">{esc(e["id"])}</span>{esc(e["title"])}<i>{esc(e["viral_hook"])}</i></li>'
            for e in items)
        sections.append(f"""
<section class="page">
  <div class="cat-opener" style="background:{accent}">
    <div class="eyebrow">Part {n} · {len(items)} prompts</div>
    <h2>{esc(name)}</h2>
    <p>{esc(blurb)}</p>
  </div>
  <ul class="prompt-list">
    {index}
  </ul>
  {cards}
</section>""")

    unknown = {e["category"] for e in entries} - {c[0] for c in CATEGORY_INFO}
    if unknown:
        print(f"WARNING: categories not shown in the guide: {unknown}")

    return (template
            .replace("{{TOC}}", "\n    ".join(toc))
            .replace("{{CATEGORY_SECTIONS}}", "\n".join(sections))
            .replace("{{TOTAL}}", str(len(entries)))
            .replace("{{BRAND}}", esc(BRAND))
            .replace("{{YEAR}}", str(date.today().year)))


def find_browser():
    names = ["google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome", "msedge", "microsoft-edge"]
    for n in names:
        p = shutil.which(n)
        if p:
            return p
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
        "/opt/pw-browsers/chromium",
    ]
    for c in candidates:
        if os.path.isfile(c):
            return c
    return None


def pdf_with_weasyprint() -> bool:
    try:
        from weasyprint import HTML  # type: ignore
    except ImportError:
        return False
    HTML(filename=str(OUT_HTML)).write_pdf(str(OUT_PDF))
    return True


def pdf_with_browser() -> bool:
    browser = find_browser()
    if not browser:
        return False
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-sandbox",
           "--no-pdf-header-footer", "--print-to-pdf-no-header",
           "--virtual-time-budget=10000",
           f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri()]
    try:
        subprocess.run(cmd, check=True, capture_output=True, timeout=180)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as err:
        print(f"Browser PDF export failed: {err}")
        return False
    return OUT_PDF.exists() and OUT_PDF.stat().st_size > 0


def main():
    entries = json.loads(PROMPTS.read_text(encoding="utf-8"))
    OUT_HTML.write_text(build_html(entries), encoding="utf-8")
    print(f"[1/2] HTML guide written: {OUT_HTML.name} ({len(entries)} prompts)")

    if pdf_with_weasyprint() or pdf_with_browser():
        print(f"[2/2] PDF created: {OUT_PDF.name}")
        return 0
    print("[2/2] No PDF tool found. Open guide.html in Chrome or Edge, press Ctrl+P (Cmd+P on Mac),\n"
          "      choose 'Save as PDF', paper 'Letter', and tick 'Background graphics'.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
