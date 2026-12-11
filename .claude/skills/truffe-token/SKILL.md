---
name: truffe-token
description: Donner la valeur exacte d'un token du DS Truffe dans chaque mode, ou le bon token pour un usage, sans parcourir les fichiers JSON. À utiliser pour toute question de couleur, d'espacement, de taille, de rayon ou de typo.
---

# Question sur un token

## Valeur d'un token
Lancer `python3 scripts/ds_lookup.py token <nom>` (ex. `color/action/primary`, `space/m`, `control/height-m`).
- **Couleur (collection Thème)** : la valeur dans les 4 combinaisons Client / Pet sitter × Light / Dark, la chaîne d'alias et les scopes.
- **Dimension (collection Responsive)** : Desktop et Mobile.

Sans terminal : chercher le nom dans `tokens/theme/client.json`, suivre l'alias dans `tokens/light-dark/light.json` (ligne `…/client`), puis dans `tokens/primitives/primitives.json`. Ne pas lire les fichiers en entier : rechercher la clé.

## Quel token pour quel usage
- Couleurs : `Rules/01-tokens.md` (section « Règle ») et le tableau « Collection Thème » de `foundations/couleur.md`, par ses lignes dans `INDEX-IA.md`.
- Dimensions : `foundations/espacement.md`, section utile.
- Pour un composant donné : sa section **Spécifications › Tokens** (voir `truffe-component-lookup`).

## Règles
- Ne proposer que des tokens de **Thème** (couleurs) et de **Responsive** (dimensions). Jamais une primitive (`color/violet/600`), un token de `Light & Dark Mode` (`…/client`) ni une valeur brute.
- Le script répond « introuvable » : le dire, avec les noms proches qu'il propose. Ne pas inventer un nom de token.
- Une valeur en hexadécimal ou en px se donne **avec** le nom du token, jamais seule.
