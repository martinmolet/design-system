---
name: truffe-audit
description: Vérifier qu'un écran (Figma ou prototype) respecte le design system Truffe et ne rendre que les anomalies, chacune avec sa règle et sa correction. À utiliser quand on demande de relire, contrôler ou valider un écran, et avant de livrer un écran construit.
---

# Auditer un écran

On ne liste **que ce qui ne va pas**. Un écran conforme : une ligne, « Conforme au DS ».

## Ce qu'on contrôle
| # | Contrôle | Règle |
|---|---|---|
| 1 | Instance de `Template/Page`, sans frame autour, modes réglés sur l'instance | `Rules/06` § 1 |
| 2 | Uniquement des composants de la Lib, non détachés ; un composant local est préfixé `Local/` ; s'il part en développement, sa demande est validée | `Rules/00`, `Rules/06` § 4 |
| 3 | Aucune valeur en dur : chaque couleur vient de `Thème`, chaque espacement, rayon ou taille de `Responsive` ; aucune primitive, aucun token `…/client` ou `…/pet-sitter` ; aucun token détaché | `Rules/00`, `Rules/01` |
| 4 | Bon usage des variantes : un seul `Primary`, plus de « Label », « Titre » ou Placeholder, la bonne variante pour le besoin | fiche du composant › À faire / À éviter |
| 5 | Accessibilité : cible tactile, contraste, libellés | `Rules/04` |
| 6 | Responsive : l'écran tient dans l'autre mode `Responsive` sans débordement | `Rules/06` § 2 |

Dans Figma, faire ces contrôles par un script en lecture seule (liaisons de variables, `detachedInfo`, instances distantes ou locales) plutôt qu'à l'œil. Ne rien modifier pendant l'audit.

## Forme du rendu
| Élément | Problème | Règle (fichier, lignes) | Correction |
|---|---|---|---|

Trié du plus grave au moins grave. Pas de félicitations ni de liste de ce qui est conforme.
