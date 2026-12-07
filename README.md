# Design System — Pet sitting

**Documentation en ligne : https://martinmolet.github.io/design-system/**

Source de vérité textuelle du design system, lisible par les humains **et** par l'IA.
**Le fichier Figma [Lib](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib) fait foi.** Ce dépôt en est le miroir documenté. Les fiches sont publiées dans **[zeroheight](https://zeroheight.com/5030118b7/)**, avec les visuels du fichier Figma VisuelsLib.

## Arborescence

```
DS/
├── README.md              ← vous êtes ici
├── CLAUDE.md              ← instructions pour les agents IA (point d'entrée IA)
├── AGENTS.md              ← alias de CLAUDE.md
├── ds.config.json         ← liens Figma (fichier, pages, collections) et zeroheight
├── CHANGELOG.md
├── Rules/                 ← règles strictes que l'IA doit appliquer
├── tokens/                ← variables Figma exportées (W3C DTCG), un fichier par mode
├── foundations/           ← thèmes, couleur, typo, espacement, élévation, icônes, grille
├── components/            ← une fiche par composant (+ _template)
├── patterns/              ← assemblages de composants (+ _template)
├── integrations/          ← synchronisation Figma & zeroheight
├── scripts/               ← génération des tokens
└── assets/                ← icônes, logos, illustrations (SVG)
```

## Le système en bref
- **3 axes de thème** : Espace (Client / Pet sitter) × Apparence (Clair / Sombre) × Support (Desktop / Mobile). Voir `foundations/themes.md`.
- **Polices** : Rubik (titres), Nunito Sans (texte), IBM Plex Mono (overline, code).
- **Composants** : Button (27 variantes), Icon (28 icônes Lucide).

## Flux de synchronisation

```
Figma « Lib » (variables, styles, composants)   ← source de vérité
   │  MCP Figma → scripts/build_tokens_from_figma.py → tokens/
   │  descriptions + propriétés des composants   → components/*.md
   ▼
Ce dépôt (miroir texte, lu par l'IA)
   │  tokens/ → Token Management · fiches .md → pages
   ▼
zeroheight (documentation publiée, visuels synchronisés depuis VisuelsLib)
```
