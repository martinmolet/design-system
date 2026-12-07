---
title: Couleur
type: foundation
status: beta
tokens: tokens/semantique/
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/591252"
---

# Couleur

## Primitives
Palettes `color/violet`, `color/mint`, `color/yellow`, `color/red` (50 → 950) et `color/ink` (0 → 950, neutres teintés violet).

## Tokens sémantiques (collection `Sémantique`)
| Groupe | Tokens | Usage |
|---|---|---|
| `color/bg/*` | canvas, surface, surface-raised, subtle, subtle-pressed, inverse, brand, accent, highlight | Fonds |
| `color/text/*` | default, subtle, muted, inverse, brand, on-action, on-accent, disabled, link | Texte |
| `color/action/*` | primary(-hover, -pressed), secondary(-hover), accent(-hover), disabled | Éléments interactifs |
| `color/border/*` | default, subtle, strong, brand, focus | Contours |
| `color/icon/*` | default, subtle, brand, on-action | Icônes |
| `color/feedback/*` | success, warning, error, info (+ `-bg`) | Messages d'état |

## Scopes Figma
Chaque token est limité à son usage (`TEXT_FILL` pour `color/text/*`, `STROKE_COLOR` pour `color/border/*`…) : un token de texte ne peut pas être appliqué à un fond.

## À faire / À éviter
- ✅ Texte sur `color/action/primary` → `color/text/on-action`.
- ✅ Message d'erreur → `color/feedback/error` sur `color/feedback/error-bg`.
- ❌ Utiliser `brand/600` ou `#6c4cf5` directement.
