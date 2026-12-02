# Myconautes 0.9.73 — Arrivée en forêt corrigée

Date : 02/12/2026.

## Correction
- **En sortant vers la forêt (ou en descendant dans la grotte), le personnage n'arrivait pas sur la porte** : il apparaissait au bord de la carte, partait 2-3 cases dans la forêt, puis revenait vers le panneau.
- Cause : pour trouver son point de départ, le jeu cherchait la case marchable la plus proche uniquement dans les 6 premières lignes/colonnes (taille des pièces de la maison). La forêt en fait 8 ou 9, la grotte 7.
- Le perso va maintenant directement du bord de la carte à la case d'entrée, à côté du panneau « Boutique ».

## Tests
- Trajet boutique → forêt sur 6 forêts (8 et 9 lignes) et forêt → grotte : aucun détour.
- `err.js` et `smoke.js` : OK.
- Clé de partie inchangée (`myconautes-run-v6`).
