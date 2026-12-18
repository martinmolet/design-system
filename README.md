# Truffe · Design system

**Documentation en ligne : https://martinmolet.github.io/design-system/**

Design system de l'application de pet sitting Truffe (espaces Client et Pet sitter). Ce dépôt en est la version texte, lisible par les humains et par l'IA.
**Le fichier Figma [Lib](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib) fait foi.** Ce dépôt en est le miroir documenté. Les fiches sont publiées dans **[zeroheight](https://zeroheight.com/5030118b7/)**, avec les visuels du fichier Figma VisuelsLib.

## Arborescence

```
DS/
├── README.md              ← vous êtes ici
├── CLAUDE.md              ← instructions pour les agents IA (point d'entrée IA)
├── AGENTS.md              ← alias de CLAUDE.md
├── ds.config.json         ← liens Figma (fichier, pages, collections) et zeroheight
├── CHANGELOG.md
├── Rules/                 ← règles du DS, lues par l'IA et les product designers
├── tokens/                ← variables et styles Figma exportés (W3C DTCG), un fichier par mode
├── foundations/           ← thèmes, couleur, typo, espacement, élévation, icônes, grille
├── components/            ← une fiche par composant (+ _template)
├── patterns/              ← blocs réutilisables faits de composants (Recherche…)
├── templates/             ← structures de page (Template/Page…), remplies de composants et de patterns
├── integrations/          ← synchronisation Figma & zeroheight
├── .vitepress/            ← site de documentation (GitHub Pages)
├── scripts/               ← génération des tokens
└── assets/                ← icônes, logos, illustrations (SVG)
```

## Le système en bref
- **3 axes** : Thème (Client / Pet sitter) × Light & Dark Mode (Light / Dark) × Responsive (Desktop / Mobile). Toutes les couleurs s'appliquent depuis la seule collection `Thème`. Voir `foundations/themes.md`.
- **Polices** : Rubik (titres), Nunito Sans (texte), IBM Plex Mono (overline, code).
- **24 composants** (dont Button : 45 variantes ; Icon : 29 icônes Lucide) et le template `Template/Page`, avec le style de grille `Grille/Colonnes`.
- **Visuels** de documentation dans le fichier Figma [VisuelsLib](https://www.figma.com/design/QERs82hmX20XmHnvA3FxeP/VisuelsLib).

## Flux de synchronisation

```
Figma « Lib » (variables, styles, composants)   ← source de vérité
   │  MCP Figma → scripts/build_tokens_from_figma.py → tokens/
   │  descriptions + propriétés des composants   → components/*.md
   ▼
Ce dépôt (miroir texte, lu par l'IA)
   │  à chaque commit : site GitHub Pages (fiches + tokens + images Figma)
   │  à la main via le MCP zeroheight : pages zeroheight
   ▼
Site de documentation · zeroheight (visuels synchronisés depuis VisuelsLib)
```
