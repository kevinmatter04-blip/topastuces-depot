# Pack Faceless — mode d'emploi (interne, ne pas vendre ce fichier)

## Ce que tu mets dans le téléchargement Etsy
| Fiche | Fichiers à mettre (zippés) |
|---|---|
| Version anglaise | `guide.pdf` + `prompts.json` |
| Version française | `guide_fr.pdf` + `prompts_fr.json` |

Ne mets PAS : `_dev/`, `generate_pdf.py`, les templates `.html`, `guide.html`, `guide_fr.html`, ce fichier.
Fiches Etsy prêtes à copier : `etsy_listing_seo.md` (EN) et `etsy_listing_seo_fr.md` (FR).

## Modifier le pack
1. Modifier un prompt : édite `_dev/build_prompts.py` (EN) ou `_dev/build_prompts_fr.py` (FR), puis relance-le avec `python`.
   Attention : la version FR réutilise les scènes visuelles de la version EN. Si tu changes une scène en EN, relance aussi le script FR.
2. Refaire les PDF : `python generate_pdf.py all` (ou `en` / `fr`). Le script utilise Chrome ou Edge, déjà installé sur ton PC.
3. Changer le nom de boutique sur la couverture : variable `BRAND` en haut de `generate_pdf.py`.

## Choix faits pour la version FR
- Scripts en français, tutoiement, exemples en € (Livret A, marques distributeur…), format A4.
- Prompts visuels B-roll gardés en anglais : Midjourney et Flux donnent de meilleurs résultats en anglais. C'est expliqué dans le guide et dans la FAQ de la fiche.

## Images de test (`exemples_test/`)
2 visuels générés avec les prompts de la fiche CAT1-07 (Nano Banana 3, 9:16), palette « charcoal black, warm amber, beige linen ».
À utiliser pour les écrans de téléphone de tes mockups Etsy. À ne pas mettre dans le téléchargement.

## Mockups Etsy FR (`mockups_fr/`, 3000x2250 px)
Ordre conseillé sur la fiche : 01 couverture · 02 contenu · 03 comment ça marche · 04 quatre niches · 05 zoom fiche · 06 bonus vidéo.
Vidéo de fiche : `exemples_test/CAT1-07_video_test.mp4`.
Pour les refaire après une modif du PDF : rends à nouveau les pages dans `_dev/mockup_assets` puis `python _dev/make_mockups_fr.py`.
