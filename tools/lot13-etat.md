# Lot 13 — option 1 + finition B « lisse » (choix Yann 26/11 : pas de repixelisation, image Canva lissée, image-rendering:auto via window.SMOOTHPX)
# « meubles plus fins » (choix de Yann 26/11 : même taille de pixel que le perso, ≈1 unité/pixel)
- Constat : perso ≈1,04 u/px, meubles ≈1,7–2 u/px, murs non pixelisés.
- Test OK : h_lit_paille regénéré seul (ref = sprite actuel + héroïne à l'échelle) → 0,88 u/px, gen MAHcAfpCrGU. Fond blanc possible : cut13 le gère.
- Sol prototype : lot12/floorgen.py (N=200 pour 1 u/px), lot13/floor_fine.js (parquet fin, plinthes, lumière commune, sans ombres floues). À intégrer au palier.
## Cycle (1 meuble / 30 min)
1. `python3 lot13/next.py` → clé, réf (lot13/ref_<clé>.png), style_ref, prompt.
2. create-upload-url + curl POST la réf → generate-image refs [upload, style_ref] SQUARE_1_1.
3. Board DAHZbAEO13g p1 update_fill → commit → export png pro 1024 p1 → `python3 curl -sSf -o raw/lot13_<clé>.png "<URL export>" (dl.py rate parfois : transcript pas encore écrit)` → `python3 lot13/cut13.py <clé>` (finition lisse : 2,2 px/unité, 160 couleurs, liseré rongé 2 px ; vérifier lot13/prev_<clé>.png et le poids ≈ 40 Ko) → queue status done + gen.
4. Journal ici ; send_later +30 min.
Paliers : fin maison (20 objets) → 0.9.61 avec sol fin + plinthes + lumière + murs pixelisés ; puis cuisine/labo/salle d'armes (style C), boutique/guilde (lot 9), décors muraux.
## Journal
- 26/11 : Yann choisit la finition B (lisse). cut13 réécrit ; h_lit_paille recoupé (278x198, 38 Ko, liseré blanc supprimé). build.py injecte SMOOTHPX.
- 26/11 10:0x : h_lit_bois gen MAHcAv84COg → découpé (lisse), OK.
- 26/11 10:3x : h_lit_champi gen MAHcAuvM7h8 → découpé (lisse), OK.
- 26/11 11:0x : h_lit_baldaquin gen MAHcA3NGPMI → découpé (trous noirs entre les montants retirés : HOLES dans cut13).
  À vérifier au palier : ADJ h_lit_baldaquin [4,6,0.86] de build.py (réglé pour l'ancien sprite).
- 26/11 11:4x : h_lit_hamac gen MAHcAyaCNUQ → découpé (HOLES), OK.
- 26/11 12:1x : h_meuble_caisse gen MAHcBBmFSRo → découpé, OK.
- 26/11 12:4x : h_meuble_coffre gen MAHcBEOXVJw → découpé, OK.
- 26/11 13:2x : h_meuble_etabli gen MAHcBXzFz38 → découpé (HOLES entre les pieds).
- 26/11 13:5x : h_meuble_biblio gen MAHcBaNC6KU → découpé ; face vers l'avant-gauche (dos au mur droit) comme l'ancienne — vérifier au palier.
- 26/11 14:2x : h_meuble_armure gen MAHcBmf9SKg → découpé ; pied métallique sous le socle coupé (CLIPBOT).
- 26/11 14:5x : h_lumiere_bougie gen MAHcBjRTbAs (fond blanc) → découpé, OK.
- 26/11 15:2x : h_lumiere_lanterne gen MAHcB05Wtns → découpé, OK.
- 26/11 16:0x : h_compagnon_chat gen MAHcCGdlyz0 (demandé sur fond BLANC : chat noir) → cut13 gère le fond blanc par masque direct. Pour les objets sombres, demander fond blanc.
- 26/11 16:3x : h_compagnon_renard gen MAHcCEwXd8U → découpé, OK.
- 26/11 17:0x : h_compagnon_lapin gen MAHcCUY9yVo → découpé, OK.
- 26/11 17:3x : h_compagnon_crapaud gen MAHcCT2vuFg → découpé, OK.
- 26/11 18:1x : h_compagnon_escargot gen MAHcCiGf1Dg → découpé, OK.
- 26/11 18:4x : h_compagnon_hibou gen MAHcCofa5y4 (fond blanc) → découpé, OK.
- 26/11 19:2x : h_plante_fougere gen MAHcC52wsTY (fond blanc) → découpé, OK.
- 26/11 19:5x : h_plante_bonsai gen MAHcC5YfSmc → découpé. MAISON TERMINÉE → 0.9.61 (floor_fine intégré, ground.js retiré, decoShadow vide pour SMOOTHPX). Baldaquin et biblio OK ; lanterne = suspendue (comme avant).
- 27/11 : Yann valide la maison 0.9.61 (« C'est tout bon »). Lot 13 étendu : cuisine, labo, salle d'armes, coffre (style C). Palier suivant 0.9.62 à la fin de ces objets ; si un objet est sombre → fond BLANC.
- 27/11 10:4x : k_four_atre gen MAHcGmyGAZ0 (fond blanc) → découpé.
- 27/11 : Yann « rajoute le sol pour tout » → lot14/floors.js (remplace les motifs #tx-sol_* : cuisine tomettes/damier, labo carreaux gris, salle d'armes pierre, guilde dalles ; boutique et sols maison via floorArt). Rendu OK, sortira dans la 0.9.62.
- 27/11 11:1x : k_four_fonte gen MAHcG3V7RQs → découpé.
- 27/11 11:4x : k_four_champi gen MAHcG0wDX6k → découpé.
- 27/11 12:1x : k_four_dragon gen MAHcHPud2mY → découpé.
- 27/11 12:55 UTC k_plan_table done (gen MAHcHMx96l4, fond blanc, tabouret inclus)
- 27/11 13:30 UTC k_plan_billot done (gen MAHcHb8JHj4, fond blanc, couperet + herbes)
- 27/11 14:02 UTC k_plan_marbre done (gen MAHcHfANmgY, fond blanc, plateau opaque vérifié)
- 27/11 14:36 UTC k_plan_etal done (gen MAHcHs9_WCI, fond blanc)
- 27/11 15:09 UTC k_aide_lutin done (gen MAHcH9x1UA0, fond blanc, barbe opaque vérifiée)
- 27/11 15:42 UTC k_aide_hibou done (gen MAHcHyR9Hno, fond blanc)
- 27/11 16:16 UTC k_aide_chat done (gen MAHcIDcg6-E, fond blanc, toque opaque)
- 27/11 16:50 UTC k_aide_golem done (gen MAHcII9gHJw, fond blanc)
- 27/11 17:23 UTC l_chaudron done (gen MAHcIUB1dMw, fond blanc, anses pleines pour éviter les trous)
- 27/11 17:58 UTC l_etabli done (gen MAHcIauuC78, fond blanc ; cut13 : nouveau WHOLES={key:(taille,yfrac)} vide les trous blancs fermés sous yfrac — ici entre les bottes d'herbes)
- 27/11 18:31 UTC l_biblio done (gen MAHcIvNAcFg, fond blanc)
- 27/11 19:03 UTC chest done (gen MAHcI2HfJJk, fond blanc)
- 27/11 19:37 UTC a_mannequin done (gen MAHcI1-sZcA, fond blanc)
- 27/11 20:10 UTC a_rochers done (gen MAHcJF6d0G4, fond blanc)
- 27/11 20:43 UTC a_presentoir done (gen MAHcJK8vC1E, fond blanc) — DONE ALL lot 13 (39/39)
- 27/11 20:45 UTC palier 0.9.62 publié : Pages (commit 7dc3030), artefact 1795812195-6836, mémoire 0.9.62. Drive toujours en attente (PC hors ligne). Attente avis Yann avant boutique/guilde.

## Lot 15 (28/11) — décors restants en finition lisse B
- Yann : « fait ce qui te semble le mieux » → 38 décors intérieurs ajoutés à lot13/queue.json (lot:15, champ kind : wall/hang/rug/floor). Même cycle 30 min. Forêt/grotte (15 sprites extérieurs) : plus tard, après un essai.
- Prompt selon kind : wall = accroché au mur, pas de sol, bord arrière plat ; hang = suspendu ; rug = à plat au sol, vu en iso ; floor = posé, trait de contact.
- Paliers : 0.9.63 après les 15 décors maison (captures maison, avis Yann), 0.9.64 après cuisine+labo+salle d armes (23).
- 28/11 15:12 UTC h_tableau_aldric done (gen MAHcN9BsC68, fond blanc) — vérifié en jeu : le tableau est bien incliné sur le mur (audit/sp/wall63.js)
- 28/11 15:47 UTC h_tableau_amanite done (gen MAHcN89UQlI, fond blanc)
- 28/11 16:20 UTC h_tableau_carte done (gen MAHcOD0pGzA, fond blanc)
- 28/11 16:53 UTC h_tableau_epees done (gen MAHcOP37u4k, fond blanc)
- 28/11 17:27 UTC h_tableau_horloge done (gen MAHcOX74MIc, fond blanc, fond de balancier plein)
- 28/11 18:00 UTC h_tableau_trophee done (gen MAHcOR05yEs, fond blanc)
- 28/11 18:34 UTC h_fenetre_grande done (gen MAHcOutGfKA, fond blanc, ciel bleu plein)
- 28/11 19:08 UTC h_fenetre_hublot done (gen MAHcO7r8lLE, fond blanc, ciel de nuit)
- 28/11 19:10 UTC PAUSE demandée par Yann (« on stop pour le moment »). Reprise : prochain = h_fenetre_vitrail (8/38 faits). Relancer le cycle lot 15 (même prompt send_later).
- 29/11 reprise sur Sonnet 5.5. h_fenetre_vitrail done (gen MAHcP2yTMHo, fond blanc) — 9/38
- 29/11 00:40 UTC h_lumiere_lustre done (gen MAHcQBifgGY, fond blanc, WHOLES (400,0.2) pour vider les trous entre chaînes; 2 points blancs dans les maillons) — 10/38
- 29/11 01:14 UTC h_compagnon_chauve done (gen MAHcQTycWaQ, fond blanc, aucun trou) — 11/38
- 29/11 01:47 UTC h_tapis_champi done (gen MAHcQfERvds, fond blanc, aucun trou) — 12/38
- 29/11 02:20 UTC h_tapis_etoile done (gen MAHcQitG0XE, fond blanc, aucun trou) — 13/38
- 29/11 02:53 UTC h_tapis_rouge done (gen MAHcQkFZq7w, fond blanc, aucun trou) — 14/38
- 29/11 03:30 UTC h_tapis_tresse done (gen MAHcQ84SAwc) — 15/38, maison terminée → build 0.9.63
- 29/11 03:20 UTC 0.9.63 publiée (Pages 1ed2357, artifact 1795922172-080a, mémoire 0.9.63). Prochain : k_marmite_fonte (style C)
- 29/11 04:00 UTC k_marmite_fonte done (gen MAHcQxQXJ4c, fond blanc) — 16/38
- 29/11 04:33 UTC k_marmite_cuivre done (gen MAHcRJ87_mk, fond blanc) — 17/38
- 29/11 05:07 UTC k_marmite_chaudron done (gen MAHcROGpYjk, fond blanc) — 18/38
- 29/11 05:40 UTC k_marmite_or done (gen MAHcRe0ipzQ, WHOLES (100,0.1) pour trous des anses) — 19/38
29/11 06:02 UTC k_etagere_planche done (gen MAHcRh_L-68) — 20/38
29/11 06:35 UTC k_etagere_bocaux done (gen MAHcRnyanLg, aucun trou) — 21/38
29/11 07:08 UTC k_etagere_epices done (gen MAHcR6TUk9Q, aucun trou) — 22/38
29/11 07:41 UTC k_etagere_fromages done (gen MAHcRxgD7vQ, aucun trou) — 23/38
29/11 08:14 UTC k_etagere_grimoires done (gen MAHcSOVP2ys, aucun trou) — 24/38
29/11 08:47 UTC k_deco_ail done (gen MAHcSOWgyLQ, WHOLES (1,0.0) pour points blancs) — 25/38
29/11 09:20 UTC k_deco_casseroles done (gen MAHcScgICE8, WHOLES (100,0.1) trou entre casseroles) — 26/38
29/11 09:53 UTC k_deco_chapelet done (gen MAHcSaOAriU, aucun trou) — 27/38
29/11 10:26 UTC k_deco_herbes done (gen MAHcStiAi8Y, WHOLES (100,0.0) triangle corde/barre) — 28/38
29/11 10:59 UTC k_deco_lanternes done (gen MAHcSpMG_Eo, WHOLES (1,0.0) maillons des chaînes) — 29/38
29/11 11:31 UTC k_fenetre done (gen MAHcS-HzvK0, aucun trou) — 30/38
29/11 12:04 UTC k_tapis done (gen MAHcTNiK2T0, aucun trou) — 31/38, cuisine terminée
29/11 12:37 UTC l_carte done (gen MAHcTMgdVuM, aucun trou) — 32/38
29/11 13:11 UTC l_hublot done (gen MAHcTfv5J6M, aucun trou) — 33/38
29/11 13:44 UTC l_lierre done (gen MAHcTdPVbxE, petit 38x40, 8 pixels clairs résiduels au sommet, acceptés) — 34/38
29/11 14:17 UTC a_banniere_rouge done (gen MAHcTv7XrWc, aucun trou) — 35/38
29/11 14:51 UTC a_banniere_bleue done (gen MAHcTrJPg3c, aucun trou) — 36/38
29/11 15:24 UTC a_cible done (gen MAHcTw3bHAg, aucun trou) — 37/38
29/11 15:57 UTC a_ratelier done (gen MAHcT5fs8YU, aucun trou) — 38/38 LOT 15 TERMINÉ → build 0.9.64
## Lot 16 (29/11) — décors extérieurs forêt/grotte (15), « on fait tout » (Yann). Même cycle 30 min ; essai : oak d'abord, vérifier en jeu avant de continuer. Ensuite boutique/guilde (vecteur → sprites).
29/11 16:33 UTC oak done (gen MAHcUFuVNQ8, aucun trou, 185x229) — essai en jeu OK (forêt, échelle bonne, audit/sp/forest65.js) — lot 16 : 1/15
29/11 17:06 UTC pine done (gen MAHcUbytp-M) — lot 16 : 2/15
29/11 17:39 UTC birch done (gen MAHcUaVu1R4, tronc crème conservé) — lot 16 : 3/15
29/11 18:12 UTC willow done (gen MAHcUk4-als, WHOLES willow (1,0.0) pour taches blanches entre lianes) — lot 16 : 4/15
29/11 18:45 UTC dead done (gen MAHcUskgHHY, WHOLES dead (1,0.0)) — lot 16 : 5/15
29/11 19:18 UTC crystal done (gen MAHcU2XIs7Q, aucun trou) — lot 16 : 6/15
29/11 19:51 UTC f_rock done (gen MAHcUxveV9s, aucun trou, 71x59) — lot 16 : 7/15
29/11 20:24 UTC f_bush done (gen MAHcVKhVKZ8, aucun trou, 100x81) — lot 16 : 8/15
f_log done (gen MAHcVO6aHxo, aucun trou, 91x57) — lot 16 : 9/15
f_grotte done (gen MAHcVR5ZsQg, 1 px blanc, 193x172) — lot 16 : 10/15
g_rock done (gen MAHcVg210W0, 1 px blanc, 98x108) — lot 16 : 11/15
g_stal done (gen MAHcVgNOCFo, 5 px clairs, 68x134) — lot 16 : 12/15
g_stairs done (gen MAHcVx5bd1g, 2 px clairs, 66x77, aperçu OK) — lot 16 : 13/15
g_vein done (gen MAHcVzK3JEo, 6 px clairs, 81x101, aperçu OK) — lot 16 : 14/15
g_exit done (gen MAHcWJ-5js8, 203x264, héroïne + trou blanc retirés via cut13) — lot 16 : 15/15
## Lot 17 (30/11) — boutique+guilde : meubles FURNPX (lot9/px.json) regénérés en sprites Canva lissés. Pipeline : lot17/next.py, mkref.py, cut17.py (raw/lot17_<key>.png), lot17/smooth.json -> window.SMOOTHFURN (furn.js). 
s_comptoir done (gen MAHcYF9eCz8, 319x240 boîte, test 0.9.67 OK en jeu) — lot 17 : 1/23
g_bureau done (gen MAHcYBaiS-Q, traits fins sous pieds) — lot 17 : 2/23
s_caisse done (gen MAHcYXr1_UI) — lot 17 : 3/23 (à vérifier en jeu : texte CROS vectoriel et champi dessus)
g_comptoir done (gen MAHcYeVNzjY) — lot 17 : 4/23
g_tonneau done (gen MAHcYgDtqo4) — lot 17 : 5/23
s_tapis done (gen MAHcY0WhT4I, franges gardées via dilatation dans cut17) — lot 17 : 6/23
s_trappe done (gen MAHcYyaocAE) — lot 17 : 7/23
s_porte_maison done (gen MAHcZC_iGG0) — lot 17 : 8/23
s_ardoise done (gen MAHcZME_CgU) — lot 17 : 9/23
s_bocaux done (gen MAHcZRrwNbQ) — lot 17 : 10/23 (petits trous transparents dans le verre des bocaux, à regarder en jeu)
s_ratelier done (gen MAHcZQJqwNQ) — lot 17 : 11/23
s_enseigne done (gen MAHcZog_Pms) — lot 17 : 12/23
s_fenetre done (gen MAHcZyWGJdQ) — lot 17 : 13/23
s_porte_cuisine done (gen MAHcZ5Swrnk) — lot 17 : 14/23
s_pancarte_foret done (gen MAHcaKxJLiY) — lot 17 : 15/23
s_pancarte_armes done (gen MAHcaAeXP8E) — lot 17 : 16/23
s_pancarte_guilde done (gen MAHcacBkL-M) — lot 17 : 17/23
g_porte done (gen MAHcaeCmZEw) — lot 17 : 18/23
g_tableau done (gen MAHcau8t3QA) — lot 17 : 19/23
g_biblio done (gen MAHcalNau9g) — lot 17 : 20/23
g_banniere done (gen MAHcawzZEf4) — lot 17 : 21/23
g_embleme done (gen MAHca1ttMaY) — lot 17 : 22/23
g_cheminee done (gen MAHcbM85Vj4) — lot 17 : 23/23 terminé
- 01/12 : retours Yann « refaire caisse de gros + comptoir ». s_comptoir v2 gen MAHceMGRhxI (comptoir long, balance+pièces recollées depuis l'ancien sprite via lot17/addprops.py). s_caisse remis en todo : regénérer en vraie iso (2 faces latérales, sans texte ni champignon, face gauche lisse pour « GROS ») puis cut17 (remplit l'emprise). Ensuite build 0.9.70 + publication.
- 01/12 : s_caisse v2 gen MAHceP09NY4 (vraie iso, sans texte) → GROS et champignon alignés. 0.9.70 publiée.
- 01/12 : lot 18 retouches : forêt/grotte vérifiées en jeu OK ; despeck lierre+chauve-souris (lot18/despeck.py) ; l_lierre agrandi ×1,8 (ADJ build.py) ; chat cuisine sur plan marbre vérifié OK ; 0.9.71.
