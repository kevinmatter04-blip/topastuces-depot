"""
Génère les images de la fiche Etsy FR (3000x2250 px, 4:3) en HTML/CSS + capture Chrome headless.
(Outil interne — ne pas vendre.)

    python _dev/make_mockups_fr.py

Prérequis : les assets dans _dev/mockup_assets (pages du PDF rendues avec pdftoppm,
image de la vidéo) et Chrome/Chromium/Edge installé.
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PACK = HERE.parent
ASSETS = HERE / "mockup_assets"
OUT = PACK / "mockups_fr"
BUILD = HERE / "mockup_build"
W, H = 3000, 2250

sys.path.insert(0, str(PACK))
from generate_pdf import find_browser  # noqa: E402


def a(name: str) -> str:
    return (ASSETS / name).as_uri()


def ex(name: str) -> str:
    return (PACK / "exemples_test" / name).as_uri()


BASE_CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Playfair+Display:ital,wght@0,600;0,700;0,800;1,600;1,700&display=swap');
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: {W}px; height: {H}px; overflow: hidden; }}
body {{ font-family: 'Inter', 'Helvetica Neue', Arial, sans-serif; color: #1c1b19; position: relative; }}
.serif {{ font-family: 'Playfair Display', Georgia, serif; }}
.dark {{ background: radial-gradient(circle at 75% 40%, #3a332d 0%, #2b2622 45%, #1d1916 100%); color: #f3ede4; }}
.cream {{ background: radial-gradient(circle at 30% 20%, #fbf8f3 0%, #f3ece2 60%, #ebe2d5 100%); }}
.gold {{ color: #b08d57; }}
.eyebrow {{ font-size: 40px; letter-spacing: .3em; text-transform: uppercase; font-weight: 700; color: #b08d57; }}
.pill {{ display: inline-flex; align-items: center; gap: 22px; border-radius: 999px; padding: 26px 52px; font-weight: 700; font-size: 52px; }}
.pill-gold {{ background: #b08d57; color: #1d1916; }}
.pill-line {{ border: 3px solid rgba(243,237,228,.45); color: #f3ede4; font-weight: 500; font-size: 42px; padding: 20px 40px; }}
.pill-dark {{ background: #2b2622; color: #f3ede4; font-weight: 600; font-size: 44px; padding: 22px 44px; }}
.flag {{ display: inline-flex; width: 78px; height: 52px; border-radius: 8px; overflow: hidden; box-shadow: 0 0 0 3px rgba(0,0,0,.15); }}
.flag i {{ flex: 1; }}
.phone {{ position: absolute; border-radius: 90px; background: #0e0d0c; padding: 26px; box-shadow: 0 60px 120px rgba(0,0,0,.45), inset 0 0 0 4px #3b3631; }}
.phone .screen {{ width: 100%; height: 100%; border-radius: 66px; overflow: hidden; position: relative; background: #000; }}
.phone .screen img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.phone .notch {{ position: absolute; top: 46px; left: 50%; transform: translateX(-50%); width: 170px; height: 46px; border-radius: 30px; background: #0e0d0c; z-index: 3; }}
.tablet {{ position: absolute; border-radius: 60px; background: #0e0d0c; padding: 34px; box-shadow: 0 70px 140px rgba(0,0,0,.45), inset 0 0 0 4px #3b3631; }}
.tablet img {{ width: 100%; height: 100%; object-fit: cover; border-radius: 28px; display: block; }}
.page {{ position: absolute; background: #fff; box-shadow: 0 40px 90px rgba(40,30,20,.28); border-radius: 10px; overflow: hidden; }}
.page img {{ width: 100%; display: block; }}
.caption {{ position: absolute; left: 8%; right: 8%; text-align: center; color: #fff; font-weight: 800; font-size: 50px; line-height: 1.2; text-shadow: 0 4px 18px rgba(0,0,0,.8); z-index: 2; }}
.shop {{ position: absolute; bottom: 70px; right: 110px; font-size: 34px; letter-spacing: .25em; text-transform: uppercase; opacity: .6; }}
"""


def phone(x, y, w, img, rot=0, caption=None, cap_top=None, play=False):
    h = int(w * 2.05)
    cap = f'<div class="caption" style="top:{cap_top}%">{caption}</div>' if caption else ""
    play_btn = ('<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;z-index:2">'
                '<div style="width:190px;height:190px;border-radius:50%;background:rgba(255,255,255,.88);display:flex;'
                'align-items:center;justify-content:center"><div style="width:0;height:0;border-left:70px solid #2b2622;'
                'border-top:44px solid transparent;border-bottom:44px solid transparent;margin-left:18px"></div></div></div>'
                ) if play else ""
    return (f'<div class="phone" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;transform:rotate({rot}deg)">'
            f'<div class="screen"><div class="notch"></div>{cap}{play_btn}<img src="{img}"></div></div>')


FLAG = '<span class="flag"><i style="background:#1f3f9a"></i><i style="background:#fff"></i><i style="background:#d6283a"></i></span>'
SHOP = '<div class="shop">TopAstuces</div>'

MOCKUPS = {}

# 1 — Couverture
MOCKUPS["01_couverture"] = ("dark", f"""
<div style="position:absolute;left:190px;top:250px;width:1500px">
  <div class="eyebrow">TikTok · Reels · YouTube Shorts</div>
  <h1 class="serif" style="font-size:210px;line-height:1.02;margin-top:50px;font-weight:800">60 Prompts<br>Vidéo <span class="gold" style="font-style:italic;font-weight:700">Faceless</span></h1>
  <div style="margin-top:70px"><span class="pill pill-gold">{FLAG} EN FRANÇAIS</span></div>
  <p style="font-size:62px;line-height:1.35;margin-top:70px;color:#d8cfc2;max-width:1350px">Script + accroche + visuels B-roll pour chaque vidéo. Publie sans montrer ton visage.</p>
  <div style="display:flex;gap:24px;flex-wrap:wrap;margin-top:90px">
    <span class="pill pill-line">ChatGPT · Claude</span><span class="pill pill-line">Midjourney · Gemini</span><span class="pill pill-line">CapCut</span>
  </div>
</div>
<div class="tablet" style="left:1880px;top:170px;width:960px;height:1340px;transform:rotate(4deg)"><img src="{a('p1.png')}"></div>
{phone(1640, 1060, 500, ex('CAT1-07_broll_1_chambre.jpg'), rot=-6, caption='Tes soirées volent tes matins', cap_top=14)}
{phone(2380, 1180, 470, ex('CAT1-07_broll_2_tiroir.jpg'), rot=5)}
{SHOP}
""")

# 2 — Contenu du pack
pages = [("p1.png", -14, 260), ("p3.png", -7, 760), ("p5.png", 0, 1260), ("p68.png", 7, 1760), ("p69.png", 14, 2260)]
fan = "".join(f'<div class="page" style="left:{x - 100}px;top:{640 + abs(r) * 10}px;width:820px;transform:rotate({r}deg);z-index:{10 - abs(r)}"><img src="{a(p)}"></div>'
              for p, r, x in pages)
MOCKUPS["02_contenu"] = ("cream", f"""
<div style="position:absolute;top:150px;width:100%;text-align:center">
  <div class="eyebrow">Ce que tu reçois</div>
  <h1 class="serif" style="font-size:150px;margin-top:30px">Tout pour publier dès aujourd'hui</h1>
</div>
{fan}
<div style="position:absolute;bottom:130px;width:100%;display:flex;justify-content:center;gap:30px;z-index:20">
  <span class="pill pill-dark">PDF de 69 pages</span><span class="pill pill-dark">60 scripts</span>
  <span class="pill pill-dark">120 prompts B-roll</span><span class="pill pill-gold" style="font-size:44px;padding:22px 44px">2 bonus</span>
</div>
""")

# 3 — Comment ça marche
steps = [("01", "Choisis l'accroche", "60 accroches virales prêtes à afficher"),
         ("02", "Génère le script", "Colle le prompt dans ChatGPT ou Claude"),
         ("03", "Crée les visuels 9:16", "Midjourney, Gemini, Flux ou Google Flow"),
         ("04", "Monte dans CapCut", "Voix-off, sous-titres, musique : publié")]
cards = "".join(f'<div style="background:#fff;border-radius:44px;padding:60px 64px;box-shadow:0 30px 70px rgba(40,30,20,.12)">'
                f'<div class="serif gold" style="font-size:120px;line-height:1">{n}</div>'
                f'<div class="serif" style="font-size:72px;font-weight:700;margin-top:24px">{t}</div>'
                f'<div style="font-size:46px;color:#6b665e;margin-top:20px;line-height:1.35">{d}</div></div>'
                for n, t, d in steps)
MOCKUPS["03_comment_ca_marche"] = ("cream", f"""
<div style="position:absolute;left:190px;top:180px;width:1850px">
  <div class="eyebrow">Comment ça marche</div>
  <h1 class="serif" style="font-size:170px;margin-top:30px;line-height:1.05">Une vidéo en <span class="gold" style="font-style:italic">10 minutes</span></h1>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:50px;margin-top:90px">{cards}</div>
</div>
{phone(2200, 250, 780, ex('CAT1-07_broll_1_chambre.jpg'), rot=3, caption='Tes soirées sont en train de voler tes matins.', cap_top=13)}
""")

# 4 — 4 niches, 4 esthétiques
cats = [("p4.png", "Motivation & Mindset", "sombre · quiet luxury"),
        ("p20.png", "Argent & Productivité", "bureau cosy minimaliste"),
        ("p36.png", "Storytelling & Curiosités", "cinéma · moody"),
        ("p52.png", "Astuces rapides", "éditorial épuré")]
cols = "".join(f'<div style="width:620px;text-align:center"><div class="page" style="position:relative;width:620px;border-radius:14px">'
               f'<img src="{a(p)}"></div><div class="serif" style="font-size:58px;font-weight:700;margin-top:56px">{t}</div>'
               f'<div style="font-size:42px;color:#b08d57;margin-top:14px">{s}</div></div>' for p, t, s in cats)
MOCKUPS["04_quatre_niches"] = ("dark", f"""
<div style="position:absolute;top:150px;width:100%;text-align:center">
  <div class="eyebrow">4 catégories × 15 prompts</div>
  <h1 class="serif" style="font-size:160px;margin-top:30px">4 niches. 4 esthétiques.</h1>
</div>
<div style="position:absolute;top:640px;width:100%;display:flex;justify-content:center;gap:70px">{cols}</div>
{SHOP}
""")

# 5 — Zoom sur une fiche
callouts = [("Accroche virale", 517), ("Prompt de script complet", 908), ("2 prompts B-roll 9:16", 1458), ("Conseil audio & rythme", 1678)]
marks = "".join(f'<div style="position:absolute;left:1265px;top:{y}px;display:flex;align-items:center;gap:26px">'
                f'<div style="width:120px;height:6px;background:#b08d57"></div>'
                f'<span class="pill pill-gold" style="font-size:44px;padding:20px 40px">{t}</span></div>' for t, y in callouts)
MOCKUPS["05_zoom_fiche"] = ("cream", f"""
<div class="page" style="left:160px;top:385px;width:1100px;height:1480px;border-radius:20px"><img src="{a('p5_hd.png')}"></div>
{marks}
<div style="position:absolute;left:2230px;top:560px;width:700px">
  <div class="eyebrow">Chaque fiche</div>
  <h1 class="serif" style="font-size:140px;line-height:1.05;margin-top:30px">Copie.<br>Colle.<br><span class="gold" style="font-style:italic">Publie.</span></h1>
  <p style="font-size:46px;color:#6b665e;margin-top:60px;line-height:1.4">Compatible ChatGPT, Claude, Midjourney, Flux, Gemini et Google Flow</p>
</div>
""")

# 6 — Bonus vidéo avec voix
MOCKUPS["06_bonus_video_voix"] = ("dark", f"""
<div style="position:absolute;left:190px;top:230px;width:1400px">
  <span class="pill pill-gold" style="font-size:46px;padding:20px 44px">BONUS</span>
  <h1 class="serif" style="font-size:150px;line-height:1.06;margin-top:60px">Anime tes visuels avec une <span class="gold" style="font-style:italic">voix-off</span></h1>
  <p style="font-size:58px;line-height:1.4;margin-top:60px;color:#d8cfc2">Une image du pack + un prompt testé = un clip de 8 secondes avec narrateur en français et musique.</p>
  <div style="margin-top:80px;display:flex;flex-direction:column;gap:28px;font-size:50px;color:#f3ede4">
    <div><span class="gold">✓</span>&nbsp; Testé : chaque mot prononcé exactement</div>
    <div><span class="gold">✓</span>&nbsp; Fonctionne avec Gemini et Google Flow</div>
  </div>
</div>
<div class="page" style="left:2180px;top:300px;width:720px;transform:rotate(5deg);border-radius:14px"><img src="{a('p68.png')}"></div>
{phone(1640, 360, 700, a('video_frame.jpg'), rot=-3, caption='« Un bon matin commence la veille. »', cap_top=72, play=True)}
{SHOP}
""")


def main():
    browser = find_browser()
    if not browser:
        print("Chrome/Edge introuvable.")
        return 1
    BUILD.mkdir(exist_ok=True)
    OUT.mkdir(exist_ok=True)
    for name, (theme, body) in MOCKUPS.items():
        html = f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><style>{BASE_CSS}</style></head><body class="{theme}">{body}</body></html>'
        src = BUILD / f"{name}.html"
        src.write_text(html, encoding="utf-8")
        dst = OUT / f"{name}.png"
        subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-sandbox", "--hide-scrollbars",
                        "--allow-file-access-from-files", f"--window-size={W},{H}",
                        "--virtual-time-budget=8000", f"--screenshot={dst}", src.as_uri()],
                       check=True, capture_output=True, timeout=120)
        print("OK", dst.name)
    shutil.rmtree(BUILD, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
