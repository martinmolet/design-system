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

Toutes les couleurs viennent des variables Figma. Les visuels de cette page sont calculés depuis `tokens/` : ils changent dès que Figma change et que les tokens sont régénérés.

## Primitives
Palettes brutes de la collection `Primitives`. **Elles ne s'utilisent jamais directement** dans un composant.

<Palette />

## Palettes d'espace
La collection `Espace` donne à `brand/*` et `accent/*` une palette différente selon l'espace : violet / mint pour **Client**, mint / yellow pour **Pet sitter**. Sous chaque teinte : la primitive utilisée.

<Palette source="espace" />

## Tokens sémantiques
Ce sont les seuls tokens de couleur à utiliser. Une ligne = une variable Figma, une colonne = une combinaison de modes (Apparence × Espace), comme dans le panneau Variables de Figma. Sous chaque pastille : l'alias résolu. Les pastilles sous le nom indiquent où Figma autorise le token (scopes).

### Fonds · `color/bg/*`
<ColorTokens group="color.bg" />

### Texte · `color/text/*`
<ColorTokens group="color.text" />

### Actions · `color/action/*`
<ColorTokens group="color.action" />

### Contours · `color/border/*`
<ColorTokens group="color.border" />

### Icônes · `color/icon/*`
<ColorTokens group="color.icon" />

### Messages d'état · `color/feedback/*`
<ColorTokens group="color.feedback" />

## Scopes Figma
Chaque token est limité à son usage (`TEXT_FILL` pour `color/text/*`, `STROKE_COLOR` pour `color/border/*`…) : un token de texte ne peut pas être appliqué à un fond.

## À faire / À éviter
- ✅ Texte sur `color/action/primary` → `color/text/on-action`.
- ✅ Message d'erreur → `color/feedback/error` sur `color/feedback/error-bg`.
- ❌ Utiliser `brand/600` ou `#6c4cf5` directement.

::: details Résumé en texte (agents IA, lecture sur GitHub)
| Groupe | Tokens | Usage |
|---|---|---|
| `color/bg/*` | canvas, surface, surface-raised, subtle, subtle-pressed, inverse, brand, accent, highlight | Fonds |
| `color/text/*` | default, subtle, muted, inverse, brand, on-action, on-accent, disabled, link | Texte |
| `color/action/*` | primary(-hover, -pressed), secondary(-hover), accent(-hover), disabled | Éléments interactifs |
| `color/border/*` | default, subtle, strong, brand, focus | Contours |
| `color/icon/*` | default, subtle, brand, on-action | Icônes |
| `color/feedback/*` | success, warning, error, info (+ `-bg`) | Messages d'état |

Valeurs complètes : `tokens/semantique/clair.json` et `sombre.json`.
:::
