---
name: ds-compliant
description: Vérifier qu'un écran ou un parcours d'un product designer respecte le design system Truffe (composants de la Lib à jour, tokens, règles) et rendre un verdict avec les corrections. À utiliser quand un product designer demande « mon écran est-il DS compliant ? », veut vérifier son parcours avant de le partager ou de l'envoyer en développement, ou donne un lien Figma à contrôler.
---

# DS Compliant

Pour un product designer, sur ses écrans, dans son fichier. On vérifie le parcours, pas le DS.
**Lecture seule** : on ne modifie rien dans le fichier, sauf si le product designer le demande ensuite.

## Avant de commencer, demander
1. **Le lien Figma** du parcours : une page, une section ou un écran (avec `node-id`).
2. **Le statut** : *exploration* ou *prêt pour le développement*. En exploration, frames et composants faits main sont permis ([principe 1](https://github.com/martinmolet/design-system/blob/main/Rules/00-principes.md)) : ils sont signalés « à régler avant le développement », pas bloquants.

Prérequis : le connecteur Figma, et la skill `figma-use` (plugin Figma, ou `get_figma_skill` sur `skill://figma/figma-use/SKILL.md`).

## Méthode
1. `create_session` sur le fichier, puis lancer **`releve.js`** (à côté de ce fichier) avec `use_figma`, en remplaçant `__CFG__` par `{ "ids": ["<node-id>"] }`. Il rend, par écran : le template, les constats, les versions des composants utilisés et la couverture. Ne pas contrôler à l'œil ce que le relevé mesure.
2. Lire dans `INDEX-IA.md` (dépôt, ou sur GitHub) le tableau **« Versions des composants »** pour comparer les versions.
3. Classer chaque constat avec le barème ci-dessous, puis rendre le rapport.
4. Ce que le relevé ne mesure pas (contraste, cible tactile, passage dans l'autre mode Responsive) : le vérifier sur une capture si possible, sinon l'écrire dans « Non vérifié ».

## Barème
| Constat du relevé | Gravité | Règle |
|---|---|---|
| `detache`, `couleur-en-dur`, `couleur-hors-theme`, `dimension-en-dur` | **Bloquant** | Principe 1, `Rules/01` |
| `composant-hors-lib`, `composant-cree-dans-l-ecran`, `forme-dessinee`, `composant-local` non validé | **Bloquant** si prêt pour le développement ; sinon *à régler avant le développement* | Principe 1, `Rules/06` § 4 |
| Écran qui n'est pas une instance de `Template/Page`, template dans une frame, modes non réglés sur le template | **Majeur** | `Rules/06` § 1 |
| Plus d'un `primary` sur un écran ; `placeholder`, `texte-neutre` | **Majeur** | `Rules/03`, fiche du composant |
| `texte-sans-style`, `largeur-fixe`, `position-absolue`, `groupe` | **Majeur** | `Rules/06` § 2 |

`couleur-hors-theme` qui cite une collection d'un ancien nom (par ex. « Sémantique ») : le fichier n'a pas accepté la dernière publication de la Lib. Le dire ainsi.

**Versions** : pour chaque composant, compter les mises à jour de l'historique postérieures à la version lue dans le fichier.

| Retard | Gravité |
|---|---|
| Uniquement des correctifs | **Mineur** |
| Au moins une évolution | **Majeur** |
| Au moins une rupture, ou 3 mises à jour manquées ou plus | **Bloquant** |

Version absente dans le fichier : copie antérieure au suivi des versions (avant 1.1), **Majeur** : accepter les mises à jour de la Lib.

## Verdict
- **Non conforme** : au moins un bloquant.
- **Conforme avec réserves** : majeurs ou mineurs seulement.
- **Conforme** : rien à signaler.
- En exploration : « Exploration : N points à régler avant le développement ».

Couverture, à donner à côté du verdict, jamais à sa place : part des éléments qui sont des composants de la Lib (`elementsDS / (elementsDS + elementsHorsDS)`) et part des valeurs liées à un token (`valeursLiees / (valeursLiees + valeursEnDur)`).

## Rendu
1. Une ligne de verdict pour le parcours, puis une par écran, avec la couverture.
2. Le tableau, du plus grave au moins grave, constats identiques regroupés :

| Écran | Élément | Problème | Gravité | Règle | Correction |
|---|---|---|---|---|---|

3. **Composants à mettre à jour** : composant, version dans le fichier → version actuelle, mises à jour manquées.
4. **Non vérifié** : ce que le relevé ne mesure pas et qui n'a pas pu être vu.

Ton : on s'adresse au product designer. Chaque correction dit quoi faire dans Figma (« régler la propriété `Type` sur `Secondary` », « accepter les mises à jour de la Lib dans le panneau Assets »). Ne rien affirmer sur ce qui serait prévu dans le DS. Si un besoin n'est pas couvert, renvoyer vers `truffe-component-evolution` (demande à Martin Molet, gestionnaire du DS).
