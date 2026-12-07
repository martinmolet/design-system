---
title: Thèmes & modes
type: foundation
status: beta
tokens: tokens/manifest.json
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/7953e7"
---

# Thèmes & modes

Le système combine **trois axes indépendants**, chacun porté par une collection de variables Figma. Un écran = 1 mode de chaque axe.

| Axe | Collection Figma | Modes | Ce qui change |
|---|---|---|---|
| Espace (marque) | `Espace` | **Client** · **Pet sitter** | Palettes `brand/*` et `accent/*` |
| Apparence | `Sémantique` | **Clair** · **Sombre** | Toutes les couleurs d'usage `color/*` |
| Support | `Responsive` | **Desktop** · **Mobile** | Espacements, hauteurs de contrôle, tailles de texte, grille |

## Espaces

<Palette source="espace" />

::: details Valeurs en texte
| Token | Client | Pet sitter |
|---|---|---|
| `brand/*` | violet | mint (décalé d'un cran vers le foncé à partir de 500) |
| `accent/*` | mint | yellow |

:::

## Chaîne de résolution
`Primitives` → `Espace` → `Sémantique` → `Responsive`.
Exemple : `color/action/primary` (Clair) → `brand/600` → Client : `color/violet/600` = `#6c4cf5` · Pet sitter : `color/mint/700` = `#0d7556`.

## Règle
Les composants ne référencent **que** `Sémantique` et `Responsive`. `brand/*`, `accent/*` et les primitifs ne s'utilisent jamais directement.
