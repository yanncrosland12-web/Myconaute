# Myconautes 0.9.72 — Héros personnalisable en pixel fin

Date : 02/12/2026.

## Nouveautés
- **Héros créé (éditeur de personnage)** entièrement refait en pixel art fin, au même niveau de détail que les personnages jouables (Odile, Barnabé, Vesce, Humus).
- **10 poses** (garçon + fille × face, dos, marche, attaque) regénérées et recomposées en respectant le système de recoloration par zone (peau, cheveux, chapeau, bandeau, écharpe, chemise, short, bottes, sac).
- Le héros personnalisé reste jouable comme un personnage normal (sélectionnable au démarrage d'une partie), avec le nouveau rendu visible en exploration comme en combat.

## Corrections
- **Bâton confondu avec la peau** : sur l'ancien script de segmentation, le bâton en bois clair tombait parfois dans la plage de teinte « peau » et changeait de couleur avec elle dans l'éditeur. Plage resserrée + reconnaissance des pixels de contour anti-crénelés pour corriger ça sur toutes les poses.

## Points connus, non corrigés
- Le bâton de la pose d'attaque dépasse légèrement du cadre de l'éditeur de personnage.
- Les bottes prennent souvent une teinte marron par défaut avec une couleur aléatoire.

## Technique
- Nouveau pipeline `lot19/` : génération Canva avec couleurs-clés par zone → segmentation HSV automatique (`lot19/hpx.py`) → injection dans `HPX[g][p]` au build (`build.py`).
- Test de faisabilité d'un calque de coiffure alternative généré par IA : alignement quasi pixel-perfect avec la base (écart de 2 px sur ~835 de hauteur). Prometteur pour les futures options de coiffure/chapeau/tenue de l'éditeur, pas encore implémenté.
- Clé de partie inchangée (`myconautes-run-v6`).

## Tests
- `err.js` : aucune erreur.
- `smoke.js` : OK (v0.9.72 test, 36 persos complets, 5 poses garçon/fille).
- Captures manuelles : éditeur (garçon/fille, 4 poses), combat réel avec héros personnalisé en vue de dos.
