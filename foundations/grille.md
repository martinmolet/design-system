---
title: Grille & layout
type: foundation
status: beta
tokens: tokens/responsive/
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/607af3"
---

# Grille & layout

Inspiré du DS AVENIR : **les largeurs de composants sont exprimées en nombre de colonnes**, et changent seules selon le mode Responsive. Le designer choisit un device (mode de l'écran), pas une taille de composant.

## Grille

<GridPreview />

### Style de grille Figma · `Grille/Colonnes`
Style de grille de la Lib, **dynamique** : nombre de colonnes, marges et gouttières sont liés à `layout/columns`, `layout/margin` et `layout/gutter`. Un écran en mode **Desktop** affiche 12 colonnes (marges 108, gouttière 24) ; en mode **Mobile**, 4 colonnes (16, 16). Il est appliqué à [`Template/Page`](../templates/page/page.md) : afficher les grilles (Ctrl/Cmd + G) pour aligner les blocs. Il s'applique aussi à n'importe quelle frame d'écran. Exporté dans `tokens/styles/grids.json`.

::: details Valeurs en texte (agents IA, lecture sur GitHub)
| Token | Desktop | Mobile |
|---|---|---|
| `layout/breakpoint` | 1440 | 375 |
| `layout/margin` | 108 | 16 |
| `layout/container` | 1224 | 343 |
| `layout/columns` | 12 | 4 |
| `layout/gutter` | 24 | 16 |
| `layout/column-width` | 80 | 73,75 |


:::

<ResponsiveTokens prefix="layout" visual="none" exclude="layout.content" />

Desktop : 12 colonnes de 80 px → toutes les largeurs tombent sur des valeurs rondes.

## Largeurs de contenu
Chaque largeur posée sur la grille desktop ; à droite, sa valeur mobile.

<GridPreview widths />

::: details Valeurs en texte
| Token | Desktop | Mobile |
|---|---|---|
| `layout/content/xs` | 184 (2 col.) | 163,5 (2 col., demi-largeur) |
| `layout/content/s` | 288 (3 col.) | 343 (pleine largeur) |
| `layout/content/m` | 392 (4 col.) | 343 |
| `layout/content/l` | 600 (6 col.) | 343 |
| `layout/content/xl` | 808 (8 col.) | 343 |
| `layout/content/2xl` | 1016 (10 col.) | 343 |
| `layout/content/fill` | 1224 (= `layout/container`) | 343 |
| `layout/content/full` | 1440 (= `layout/breakpoint`) | 375 |

:::

Formule desktop : `n × column-width + (n − 1) × gutter`.

## Règles d'usage
- Lier la **largeur** d'un composant ou d'un bloc à `layout/content/*`, jamais à une valeur fixe.
- Laisser les composants en mode **Auto** : ils héritent du mode Responsive de l'écran (l'instance `Template/Page`, ou la frame parente hors template). Changer le mode de l'écran, pas d'un composant.
- En mobile, tout passe en pleine largeur sauf `xs` (deux par ligne).

## Variables de device
| Token | Desktop | Mobile | Usage |
|---|---|---|---|
| `device/name` | Desktop | Mobile | À relier à une propriété de variante « Device » |
| `device/desktop-only` | true | false | Visibilité d'un calque desktop |
| `device/mobile-only` | false | true | Visibilité d'un calque mobile |

Exemple : le [Header](../components/header/header.md) affiche sa navigation via `device/desktop-only`.
