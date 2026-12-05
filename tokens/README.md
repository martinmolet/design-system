# Tokens

Export des variables du fichier Figma **Lib** (source de vérité), au format **W3C DTCG**.
**Ne pas éditer à la main** : modifier Figma, puis régénérer avec `python3 scripts/build_tokens_from_figma.py`.

```
tokens/
├── manifest.json          ← collections Figma → fichiers, ordre de résolution
├── primitives/            ← collection « Primitives » (1 mode)
├── espace/                ← collection « Espace » : client.json · pet-sitter.json
├── semantique/            ← collection « Sémantique » : clair.json · sombre.json
├── responsive/            ← collection « Responsive » : desktop.json · mobile.json
└── styles/                ← styles Figma : typography.json · effects.json
```

- Les chemins reprennent les noms Figma (`color/action/primary` → `color.action.primary`).
- Les alias Figma deviennent des références DTCG (`{brand.600}`).
- `$extensions["com.figma"]` contient `variableId`, `collection`, `mode`, `scopes` et `codeSyntax` (variable CSS).
- Un thème complet = `primitives` + 1 fichier `espace/` + 1 fichier `semantique/` + 1 fichier `responsive/` + `styles/`.
