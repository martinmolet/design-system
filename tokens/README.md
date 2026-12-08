# Tokens

Export des variables du fichier Figma **Lib** (source de vérité), au format **W3C DTCG**.
**Ne pas éditer à la main** : modifier Figma, puis régénérer avec `python3 scripts/build_tokens_from_figma.py`.

```
tokens/
├── manifest.json          ← collections Figma → fichiers, ordre de résolution
├── primitives/            ← collection « Primitives » (1 mode)
├── light-dark/            ← collection « Light & Dark Mode » : light.json · dark.json (une ligne par univers, sans scope)
├── theme/                 ← collection « Thème » : client.json · pet-sitter.json (les couleurs utilisées)
├── responsive/            ← collection « Responsive » : desktop.json · mobile.json
└── styles/                ← styles Figma : typography.json · effects.json
```

- Les chemins reprennent les noms Figma (`color/action/primary` → `color.action.primary`).
- Les alias Figma deviennent des références DTCG (`{color.bg.brand.client}`).
- `$extensions["com.figma"]` contient `variableId`, `collection`, `mode`, `scopes` et `codeSyntax` (variable CSS).
- Un écran = `primitives` + 1 fichier `light-dark/` + 1 fichier `theme/` + 1 fichier `responsive/` + `styles/`.
- `light-dark/` et `theme/` sont deux jeux distincts : `color.bg.brand` est un token dans `theme/` et un groupe (`client`, `pet-sitter`) dans `light-dark/`. Ne pas les fusionner dans un même arbre.
