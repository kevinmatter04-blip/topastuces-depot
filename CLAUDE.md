# Mémoire projet — TopAstuces (Kevin)

> Fichier lu automatiquement par Claude au début de chaque session. À tenir à jour à la fin de chaque session.
> Dernière mise à jour : 19/12/2026.

## Qui / comment répondre
- Kevin : atelier métallurgie, autodidacte, pas développeur. Boutique Etsy **TopAstuces** = revenu complémentaire (objectif 500–1000 €/mois, 5–10 h/semaine, petit budget).
- Répondre en français, ton direct, court, 3 prochaines actions max, chiffres réalistes, pas de promesses de revenus.

## Produit n°1 : Pack de prompts « Faceless » (TikTok / Reels / Shorts)
Dossier : `etsy_faceless_prompt_pack/` (le mode d'emploi détaillé est dans `LISEZMOI_KEVIN.md`).

| Élément | Anglais | Français |
|---|---|---|
| 60 prompts (4 catégories × 15) | `prompts.json` | `prompts_fr.json` |
| Guide client PDF (69 p.) | `guide.pdf` (US Letter) | `guide_fr.pdf` (A4) |
| Fiche Etsy (titre, 13 tags, description, FAQ, textes images) | `etsy_listing_seo.md` | `etsy_listing_seo_fr.md` |
| **Zip à téléverser sur Etsy** | `a_televerser/Faceless_Prompt_Pack_EN.zip` | `a_televerser/Faceless_Prompt_Pack_FR.zip` |
| Mockups fiche (3000×2250) | à faire | `mockups_fr/01…06` |
| Vidéo de fiche | `exemples_test/CAT1-07_video_test.mp4` (voix FR) | idem |

Outils internes (ne jamais vendre) : `_dev/build_prompts.py` / `_dev/build_prompts_fr.py` (sources des prompts), `generate_pdf.py [en|fr|all]` (PDF via Chrome), `_dev/make_mockups_fr.py` (mockups).

### Décisions prises
- Scripts en français (tutoiement, €, Livret A) ; **prompts visuels B-roll et prompt vidéo bonus gardés en anglais** (meilleurs résultats), expliqué dans le guide et la FAQ.
- Limite stricte de mots dans chaque prompt ; catégorie Mindset à 2,2 mots/s (pauses).
- 2 bonus : Antisèche virale + « Anime tes visuels avec une voix-off » (prompt testé).
- Prix de lancement conseillé : **5–7 €** ; 2 fiches séparées (EN et FR).
- Mentions obligatoires présentes : téléchargement numérique, usage de l'IA, pas de conseil financier, pas de garantie de vues.

### Tests réalisés (fiche CAT1-07 « Tes soirées volent tes matins »)
- Script : OK après resserrage (1er jet trop long → corrigé par la limite de mots).
- 2 images B-roll (Nano Banana 3 via Creative Claw) : réussies du 1er coup.
- Vidéo 8 s avec voix-off FR (Gemini Omni, vidéo gratuite Creative Claw) : chaque mot exact, caméra fluide, aucun objet déformé.

## État au 19/12/2026
- ✅ Pack EN + FR terminé, PDF vérifiés page par page, mockups FR faits, zips prêts.
- ⏳ **Prochaine session : mise en vente de la fiche FR sur Etsy** (puis la fiche EN).
- ⏳ Mockups EN à générer (adapter `_dev/make_mockups_fr.py`).

### Checklist mise en vente (fiche FR)
1. Etsy > Gestionnaire de boutique > Annonces > Ajouter : type **Numérique**.
2. Photos : `mockups_fr/01` à `06` dans l'ordre ; vidéo : `exemples_test/CAT1-07_video_test.mp4`.
3. Titre, tags, description : copier depuis `etsy_listing_seo_fr.md`.
4. Déclarer l'usage d'outils d'IA dans « Comment il est fabriqué ».
5. Fichier : `a_televerser/Faceless_Prompt_Pack_FR.zip`. Prix 5–7 €.
6. Vérifier l'aperçu (miniature lisible sur téléphone), publier, puis suivre vues/favoris 2 semaines avant de toucher au prix.

## Comptes et outils
- **Creative Claw** (connecté) : ~14 crédits restants (≈1 image à 12 crédits). La vidéo gratuite de bienvenue est utilisée. Vidéo ≈ 104 crédits / 8 s.
- **Gemini** : pas de connecteur Claude. Option possible : clé API Google AI Studio enregistrée via la fiche sécurisée (request_credential, hôte generativelanguage.googleapis.com). L'abonnement Gemini à 21 € ne donne pas d'accès API. Pas encore fait.
- Canva : connecteur non autorisé (mockups faits en HTML à la place).

## ⚠️ Points d'attention
- Le travail vient de la branche `claude/affectionate-goodall-h14pya`, via la PR n°1 vers `main` (https://github.com/kevinmatter04-blip/topastuces-depot/pull/1). Si la PR n'est pas encore fusionnée, travailler depuis cette branche.
- Le README décrit ce dépôt comme un « dossier de transit vidé après chaque envoi » : **ne pas vider `etsy_faceless_prompt_pack/`**, c'est la source du produit.
