# Changelog

Ce qui change pour les personnes qui utilisent le DS, une ligne datée par changement. Le détail est dans les commits.
Les changements s'ajoutent sous « Non publié » avec leur date ; à la publication, la section prend un numéro de version : mineur (0.2.0) pour un ajout ou un changement de comportement, correctif (0.1.1) pour une correction.
Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) · versions [SemVer](https://semver.org/lang/fr/).

## [Non publié]

### Ajouté
- 2026-12-18 · Dossier `patterns/` pour les vrais patterns (blocs réutilisables : Recherche, Pet sitters recommandés), fiches à rédiger.
- 2026-12-18 · Desktop et mobile côte à côte : planches dans la Lib sous Header, Footer, les templates et les patterns ; visuel dans les fiches Header, Footer et Template/Page.

### Modifié
- 2026-12-18 · Les 24 composants passent de `beta` à `stable`, dans la Lib comme dans les fiches.
- 2026-12-18 · Vocabulaire aligné sur la Lib : `Template/Page` est un template, plus un pattern. Sa fiche passe de `patterns/page/` à `templates/page/` (nouvelle adresse sur le site : `/templates/page/page`), avec une section Templates dans la navigation.
- 2026-12-18 · Lib Figma : page PATTERNS (blocs réutilisables : Recherche, Pet sitters recommandés) et page TEMPLATES (Template/Page, Template/Recherche) ; les pages d'écrans ont été retirées. Page Welcome corrigée.

## [0.2.0] - 2026-12-18

### Ajouté
- 2026-12-18 · Page Welcome de la Lib : « Comment fonctionne ce fichier » (contenu du fichier, variables en trois couches, connexions avec GitHub, le site, VisuelsLib, zeroheight et les agents IA, construction, règles d'or).
- 2026-12-18 · Pages Fondations dans la Lib Figma (Couleurs, Typographie, Espacements, Grille, Élévation), miroir de la documentation : tokens dans leurs modes, styles de texte, échelles et grille, liés aux variables et aux styles.
- 2026-12-18 · Chaque variable de couleur (Thème) et de taille (Responsive) a une description dans Figma : où la poser, avec des exemples tirés de la Lib. Les variables encore inutilisées le disent. Textes dans `scripts/figma/descriptions-variables.json`.
- 2026-12-14 · Skill `ds-compliant` : un product designer vérifie qu'un écran ou un parcours respecte le DS (composants à jour, tokens, règles) et obtient un verdict avec les corrections. Les composants portent désormais une version (1.1), dans Figma et dans leur fiche.
- 2026-12-11 · Visuels de Graphique en barres, Anneau et Progression : anatomie annotée, à faire / à éviter, en situation. La CI bloque désormais une fiche sans aperçu ni anatomie.
- 2026-12-11 · Benchmark de 20 questions (`benchmark/`) et guide pour tester son LLM avec le DS.
- 2026-12-11 · Recherche rapide pour les agents IA : `INDEX-IA.md` (chaque fiche, ses autres noms et les lignes de chaque section), skills `truffe-core`, `truffe-question`, `truffe-component-lookup`, `truffe-token`, `truffe-screen-builder`, `truffe-figma-builder`, `truffe-audit`, `truffe-component-evolution` (emballables en ZIP par `scripts/build_skills.py --zip`), et `scripts/ds_lookup.py`. Les fiches ont un champ `aliases`. L’index s’appelle `INDEX-IA.md` pour ne pas entrer en conflit avec `index.md` sur Mac.
- 2026-12-08 · Schéma du lien entre Primitives, Light & Dark Mode et Thème dans Couleur et Thèmes & modes.
- 2026-12-08 · Tokens `color/data/*` pour les graphiques : 3 séries, une teinte atténuée de la série 1, piste et repères. La série 1 suit l'Espace.
- 2026-12-08 · Composants Graphique en barres, Anneau et Progression (variables `anneau/size`, `progression/height`, `progression/gauge-size`).
- 2026-12-08 · Page « Présentation » : à quoi sert le DS, ce qu'il contient, les équipes qui l'utilisent (organisation fictive), où trouver quoi. Bannière dans VisuelsLib.
- 2026-12-08 · Page « Construire un écran avec un LLM » : préparer le fichier, donner le lien du dépôt et de la maquette, prompt de départ, vérifications.
- 2026-12-07 · Style de grille exporté dans `tokens/styles/grids.json`.
- 2026-12-07 · Lien vers la documentation dans la description de chaque composant Figma (58 composants et icônes).

### Modifié
- 2026-12-11 · Principe 1 « Tout reste connecté au design system » : on ne détache jamais une instance (template, composant, icône) ni un token. En exploration, frames et composants faits main sont permis, mais rien ne part en développement sans validation de l’équipe design system ; le gestionnaire du DS, Martin Molet, est désormais nommé dans la doc.
- 2026-12-11 · Skills utilisables hors du dépôt : sans terminal, `truffe-question` et `truffe-component-lookup` renvoient à `INDEX-IA.md` sur GitHub ; `truffe-core` ne contient plus la maintenance du DS (réservée au gestionnaire) ; `truffe-figma-builder` dit où trouver `figma-use`.
- 2026-12-08 · Couleurs réorganisées : `Primitives` → `Light & Dark Mode` (une ligne par univers, sans scope) → `Thème` (Client / Pet sitter), seule collection de couleurs utilisée. Les noms `color/*` ne changent pas ; les modes Clair / Sombre s'appellent Light / Dark ; `brand/*` et `accent/*` disparaissent.
- 2026-12-08 · Icônes vectorisées : l'épaisseur du trait grandit avec la taille de l'icône (S, M, L), comme en code. La couleur se règle sur le remplissage du calque `Tracé` ; `color/icon/*` n'est plus proposé pour les contours.
- 2026-12-08 · Même structure pour toutes les fiches : Aperçu, Anatomie, En situation, Quand l'utiliser, À faire / À éviter, Propriétés, Accessibilité, puis « Spécifications » repliées. Les écarts constatés ne sont plus affichés (liste `ecarts` lue par l'IA).
- 2026-12-07 · Un écran est une instance de `Template/Page` posée directement sur le canevas, modes réglés sur l'instance, sans frame autour.
- 2026-12-07 · Les fiches indiquent la version du DS où le composant est apparu (`depuis`) au lieu d'un numéro propre ; l'historique est dans ce changelog. Icon passe en `beta` comme les autres.
- 2026-12-07 · README, accueil du site, `ds.config.json` et `integrations/figma.md` mis à jour (nom Truffe, 21 composants, pages Figma, VisuelsLib).

## [0.1.0] - 2026-12-07

### Ajouté
- 2026-12-04 · Tokens importés de la Lib : 4 collections (Primitives, Espace, Sémantique, Responsive), styles de texte et d'effet, script d'export `scripts/build_tokens_from_figma.py`.
- 2026-12-05 · Variables `layout/content/*` (largeurs en colonnes), `layout/column-width` et `device/*` (éléments propres au desktop ou au mobile).
- 2026-12-05 · Composants Button, Icon et Header ; icône `Icône/Placeholder`, valeur par défaut des composants.
- 2026-12-06 · Composants Footer, Avatar, Badge, Breadcrumb, Calendar, Callout, Card, Checkbox, Chip, Field, Légende, Ligne de détail, Note, Pastille icône, Section header, Slider, Switch, Tabs. Contenus variables par slots natifs.
- 2026-12-06 · Pattern `Template/Page` : Header, slot « Contenu » et Footer, point de départ de tout écran.
- 2026-12-06 · Règles de construction d'écrans pour l'IA et les product designers (`Rules/06`).
- 2026-12-06 · Site de documentation (GitHub Pages), généré depuis les fiches.
- 2026-12-07 · Fichier Figma VisuelsLib : aperçu, anatomie annotée, à faire / à éviter et mise en situation de chaque composant.
- 2026-12-07 · Documentation zeroheight reprise des fiches.
- 2026-12-07 · Fondations visuelles sur le site, calculées depuis `tokens/`.
- 2026-12-07 · Style de grille `Grille/Colonnes`, lié aux variables `layout/*` : 12 colonnes en desktop, 4 en mobile.
- 2026-12-07 · Règle : anticiper l'autre format (desktop ou mobile) sans le livrer.

### Modifié
- 2026-12-11 · Principe 1 « Tout reste connecté au design system » : on ne détache jamais une instance (template, composant, icône) ni un token. En exploration, frames et composants faits main sont permis, mais rien ne part en développement sans validation de l’équipe design system ; le gestionnaire du DS, Martin Molet, est désormais nommé dans la doc.
- 2026-12-08 · Couleurs réorganisées : `Primitives` → `Light & Dark Mode` (une ligne par univers, sans scope) → `Thème` (Client / Pet sitter), seule collection de couleurs utilisée. Les noms `color/*` ne changent pas ; les modes Clair / Sombre s'appellent Light / Dark ; `brand/*` et `accent/*` disparaissent.
- 2026-12-05 · Grille desktop : marges de 80 à 108 px, conteneur de 1280 à 1224 px (colonnes de 80 px).
- 2026-12-05 · Button : taille par défaut M, états Pressed et Focus (45 variantes), icône par défaut Placeholder.
- 2026-12-06 · Header : navigation en slot natif, autant de liens que nécessaire.
- 2026-12-06 · Composants corrigés après le test product designer : hauteur et largeur ajustées au contenu, textes qui passent à la ligne.
- 2026-12-07 · Lib allégée : un en-tête par page composant ; les mises en situation sont dans VisuelsLib.
- 2026-12-07 · `CLAUDE.md` réduit à un sommaire ; chaque règle n'est écrite qu'une fois, dans `Rules/`, avec sa raison.

### Retiré
- 2026-12-05 · Fondation Motion (reportée).

[Non publié]: https://github.com/martinmolet/design-system/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/martinmolet/design-system/releases/tag/v0.1.0
