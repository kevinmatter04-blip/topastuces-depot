# Pack Faceless — mode d'emploi (interne, ne pas vendre ce fichier)

## Ce que tu mets dans le téléchargement Etsy
- `guide.pdf` (le produit principal, 68 pages)
- `prompts.json` (bonus "texte brut")

Ne mets PAS : `_dev/`, `generate_pdf.py`, `guide_pdf_template.html`, `guide.html`, ce fichier.
Astuce : zippe `guide.pdf` + `prompts.json` dans `Faceless_Prompt_Pack.zip`.

## Modifier le pack
1. Modifier un prompt : édite `_dev/build_prompts.py`, puis `python _dev/build_prompts.py`
2. Refaire le PDF : `python generate_pdf.py` (utilise Chrome ou Edge déjà installé sur ton PC)
3. Changer le nom de boutique sur la couverture : variable `BRAND` en haut de `generate_pdf.py`

## Version française plus tard
Copie `_dev/build_prompts.py`, traduis les textes, change `OUTPUT` vers `prompts_fr.json`.
