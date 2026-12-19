#!/usr/bin/env python3
"""
generate_pdf.py — turns the prompts JSON into the client guide (HTML + PDF).

Usage:
    python generate_pdf.py        -> English guide  (prompts.json    -> guide.pdf,    US Letter)
    python generate_pdf.py fr     -> French guide   (prompts_fr.json -> guide_fr.pdf, A4)
    python generate_pdf.py all    -> both

What it does:
  1. Reads the prompts JSON and the matching HTML template (same folder).
  2. Writes the full guide as HTML (ready to print).
  3. Makes the PDF with the first free tool it finds:
       a) WeasyPrint (pip install weasyprint), or
       b) Google Chrome / Chromium / Microsoft Edge already installed on your computer.
     If neither is found: open the HTML in Chrome -> Ctrl+P -> "Save as PDF"
     (tick "Background graphics").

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
BRAND = "TopAstuces"  # <- your shop name, shown on the cover and footer

LANGS = {
    "en": {
        "prompts": "prompts.json",
        "template": "guide_pdf_template.html",
        "out": "guide",
        "part": "Part",
        "prompts_word": "prompts",
        "label_script": "Script prompt — paste into ChatGPT / Claude",
        "label_visual": "B-roll prompts (9:16) — Midjourney / Flux / Gemini / Flow",
        "label_audio": "Audio &amp; pacing:",
        "categories": [
            ("Aesthetic Motivation & Mindset", "var(--cat1)",
             "Discipline, habits and personal growth with a dark, quiet-luxury aesthetic. Perfect for motivation and self-improvement pages."),
            ("Digital Business, Money & Productivity", "var(--cat2)",
             "Side hustles, money basics and work routines with a minimalist cozy-workspace look. Built for finance, productivity and creator niches."),
            ("Storytelling, Curiosities & Life Facts", "var(--cat3)",
             "Psychology, strange facts and mini stories in a cinematic, moody style. Made for curiosity loops and high watch time."),
            ("Educational Hooks & Quick Tips", "var(--cat4)",
             "Fast lists, mistakes to avoid and 3-step guides in a clean editorial style. Ideal for any 'teach in 20 seconds' account."),
        ],
    },
    "fr": {
        "prompts": "prompts_fr.json",
        "template": "guide_pdf_template_fr.html",
        "out": "guide_fr",
        "part": "Partie",
        "prompts_word": "prompts",
        "label_script": "Prompt de script — à coller dans ChatGPT / Claude",
        "label_visual": "Prompts B-roll (9:16, en anglais) — Midjourney / Flux / Gemini / Flow",
        "label_audio": "Audio &amp; rythme :",
        "categories": [
            ("Motivation esthétique & Mindset", "var(--cat1)",
             "Discipline, habitudes et développement personnel dans une esthétique sombre et « quiet luxury ». Parfait pour les comptes motivation."),
            ("Business digital, Argent & Productivité", "var(--cat2)",
             "Side hustles, bases de l'argent et routines de travail dans un style bureau cosy et minimaliste. Pour les niches finance, productivité et créateurs."),
            ("Storytelling, Curiosités & Faits de vie", "var(--cat3)",
             "Psychologie, faits étonnants et mini-histoires dans un style cinéma, moody. Fait pour les boucles de curiosité et un fort temps de visionnage."),
            ("Accroches éducatives & Astuces rapides", "var(--cat4)",
             "Listes rapides, erreurs à éviter et guides en 3 étapes dans un style éditorial épuré. Idéal pour tout compte « j'explique en 20 secondes »."),
        ],
    },
}


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def render_card(entry: dict, accent: str, L: dict) -> str:
    # keep Midjourney parameters on one line so they copy-paste cleanly
    def keep_params(text: str) -> str:
        return text.replace("--ar 9:16 --style raw", '<span class="nowrap">--ar 9:16 --style raw</span>')
    visuals = "\n".join(f'<pre class="prompt">{keep_params(esc(v))}</pre>' for v in entry["visual_broll_prompts"])
    return f"""
<article class="card" style="--accent:{accent}">
  <div class="card-head"><span class="card-id">{esc(entry['id'])}</span><h3>{esc(entry['title'])}</h3></div>
  <div class="hook">“{esc(entry['viral_hook'])}”</div>
  <div class="label">{L['label_script']}</div>
  <pre class="prompt">{esc(entry['script_prompt'])}</pre>
  <div class="label">{L['label_visual']}</div>
  {visuals}
  <div class="audio"><b>{L['label_audio']}</b> {esc(entry['audio_and_pacing_tip'])}</div>
</article>"""


def build_html(entries: list, L: dict) -> str:
    template = (HERE / L["template"]).read_text(encoding="utf-8")
    toc, sections = [], []
    for n, (name, accent, blurb) in enumerate(L["categories"], start=1):
        items = [e for e in entries if e["category"] == name]
        if not items:
            continue
        toc.append(f'<li><span class="dot" style="background:{accent}"></span>'
                   f'{L["part"]} {n} — {esc(name)}<span class="count">{len(items)} {L["prompts_word"]}</span></li>')
        cards = "\n".join(render_card(e, accent, L) for e in items)
        index = "\n    ".join(
            f'<li><span class="pid">{esc(e["id"])}</span>{esc(e["title"])}<i>{esc(e["viral_hook"])}</i></li>'
            for e in items)
        sections.append(f"""
<section class="page">
  <div class="cat-opener" style="background:{accent}">
    <div class="eyebrow">{L["part"]} {n} · {len(items)} {L["prompts_word"]}</div>
    <h2>{esc(name)}</h2>
    <p>{esc(blurb)}</p>
  </div>
  <ul class="prompt-list">
    {index}
  </ul>
  {cards}
</section>""")

    unknown = {e["category"] for e in entries} - {c[0] for c in L["categories"]}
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


def pdf_with_weasyprint(src: Path, dst: Path) -> bool:
    try:
        from weasyprint import HTML  # type: ignore
    except ImportError:
        return False
    HTML(filename=str(src)).write_pdf(str(dst))
    return True


def pdf_with_browser(src: Path, dst: Path) -> bool:
    browser = find_browser()
    if not browser:
        return False
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-sandbox",
           "--no-pdf-header-footer", "--print-to-pdf-no-header",
           "--virtual-time-budget=10000",
           f"--print-to-pdf={dst}", src.as_uri()]
    try:
        subprocess.run(cmd, check=True, capture_output=True, timeout=180)
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired, OSError) as err:
        print(f"Browser PDF export failed: {err}")
        return False
    return dst.exists() and dst.stat().st_size > 0


def make_guide(lang: str) -> None:
    L = LANGS[lang]
    entries = json.loads((HERE / L["prompts"]).read_text(encoding="utf-8"))
    out_html = HERE / f'{L["out"]}.html'
    out_pdf = HERE / f'{L["out"]}.pdf'
    out_html.write_text(build_html(entries, L), encoding="utf-8")
    print(f"[{lang}] HTML guide written: {out_html.name} ({len(entries)} prompts)")
    if pdf_with_weasyprint(out_html, out_pdf) or pdf_with_browser(out_html, out_pdf):
        print(f"[{lang}] PDF created: {out_pdf.name}")
    else:
        print(f"[{lang}] No PDF tool found. Open {out_html.name} in Chrome or Edge, press Ctrl+P (Cmd+P on Mac),\n"
              "      choose 'Save as PDF' and tick 'Background graphics'.")


def main():
    arg = sys.argv[1].lower() if len(sys.argv) > 1 else "en"
    langs = list(LANGS) if arg == "all" else [arg]
    for lang in langs:
        if lang not in LANGS:
            print(f"Unknown language '{lang}'. Use: en, fr or all.")
            return 1
        make_guide(lang)
    return 0


if __name__ == "__main__":
    sys.exit(main())
