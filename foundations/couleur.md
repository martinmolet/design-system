---
title: Couleur
type: foundation
status: beta
tokens: tokens/theme/
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/591252"
---

# Couleur

Toutes les couleurs viennent des variables Figma. Les visuels de cette page sont calculés depuis `tokens/` : ils changent dès que Figma change et que les tokens sont régénérés.

## Comment les collections s'enchaînent
Exemple avec la couleur du bouton principal. Gris : primitives ; jaune : Light & Dark Mode ; violet : Thème, la seule collection qu'on applique.

<CollectionsDiagram />

1. **Primitives** : les valeurs brutes (`color/violet/600`…). Personne ne les applique.
2. **Light & Dark Mode** : chaque couleur d'usage existe en deux lignes, une par univers (`…/client`, `…/pet-sitter`). Chaque ligne a deux valeurs, une primitive pour **Light** et une pour **Dark**.
3. **Thème** : un seul nom par couleur (`color/action/primary`). Le mode **Client** pointe vers la ligne client, le mode **Pet sitter** vers la ligne pet-sitter. C'est la seule collection qu'on applique aux calques.
4. **Sur le calque** : les deux modes réglés sur l'écran (Thème et Light & Dark Mode) choisissent l'une des quatre valeurs.

## Primitives
Palettes brutes de la collection `Primitives`. **Elles ne s'utilisent jamais directement** dans un composant.

<Palette />

## Light & Dark Mode
Chaque couleur d'usage y existe en deux lignes, une par univers (`…/client`, `…/pet-sitter`), avec une valeur Light et une valeur Dark vers les primitives. Cette collection n'a aucun scope : elle alimente `Thème` et ne s'applique jamais à un calque. Construction complète : [Thèmes & modes](themes.md).

## Collection Thème
Ce sont les seuls tokens de couleur à utiliser. Une ligne = une variable Figma de `Thème`, une colonne = une combinaison de modes (Light & Dark Mode × Thème), comme dans le panneau Variables de Figma. Sous chaque pastille : l'alias résolu. Les pastilles sous le nom indiquent où Figma autorise le token (scopes).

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

### Données · `color/data/*`
Pour les graphiques ([Graphique en barres](../components/graphique-barres/graphique-barres.md), [Anneau](../components/anneau/anneau.md), [Progression](../components/progression/progression.md)). La série 1 suit le Thème : violet côté Client, vert côté Pet sitter.

<ColorTokens group="color.data" />

| Token | Rôle | Contraste sur `color/bg/surface` (Light / Dark) |
|---|---|---|
| `series-1` | Série principale, valeur mise en avant | Client 5,1 / 7,8 · Pet sitter 5,5 / 11,3 |
| `series-2` | Deuxième série | 3,1 / 10,4 |
| `series-3` | Troisième série | 14,1 / 14,3 |
| `series-1-subtle` | Valeurs non mises en avant, segment secondaire | Client 2,1 / 2,5 · Pet sitter 1,5 / 2,1 |
| `track` | Fond d'une jauge ou d'une barre de progression | décoratif |
| `grid` | Axes et lignes de repère | décoratif |

Quatre séries au plus dans un même graphique : au-delà, l'œil ne les distingue plus ; passer à des barres ou à un tableau. `series-1-subtle` est sous 3:1 : la valeur doit toujours être écrite à côté.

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
| `color/data/*` | series-1, series-1-subtle, series-2, series-3, track, grid | Graphiques (scope `SHAPE_FILL`) |

Valeurs complètes : `tokens/theme/` (alias) et `tokens/light-dark/` (valeurs par univers).
:::
