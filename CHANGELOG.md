# Changelog

Ce qui change pour les personnes qui utilisent le DS, une ligne par changement. Le détail est dans les commits.
Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) · versions [SemVer](https://semver.org/lang/fr/).

## [Non publié]

### Ajouté
- Tokens importés de la Lib : 4 collections (Primitives, Espace, Sémantique, Responsive), styles de texte et d'effet, script d'export `scripts/build_tokens_from_figma.py`.
- Variables `layout/content/*` (largeurs en colonnes), `layout/column-width` et `device/*` (éléments propres au desktop ou au mobile).
- Style de grille `Grille/Colonnes`, lié aux variables `layout/*` : 12 colonnes en desktop, 4 en mobile.
- 21 composants : Avatar, Badge, Breadcrumb, Button, Calendar, Callout, Card, Checkbox, Chip, Field, Footer, Header, Icon, Légende, Ligne de détail, Note, Pastille icône, Section header, Slider, Switch, Tabs. Contenus variables par slots natifs.
- Pattern `Template/Page` : Header, slot « Contenu » et Footer, point de départ de tout écran.
- Icône `Icône/Placeholder`, valeur par défaut des composants.
- Fichier Figma VisuelsLib : aperçu, anatomie annotée, à faire / à éviter et mise en situation de chaque composant.
- Site de documentation (GitHub Pages), généré depuis les fiches ; fondations visuelles calculées depuis `tokens/`.
- Documentation zeroheight reprise des fiches.
- Règles pour l'IA et les product designers (`Rules/`), dont la construction d'écrans : partir du template, anticiper l'autre format (desktop ou mobile) sans le livrer, composant local prêt pour le DS.

### Modifié
- Grille desktop : marges de 80 à 108 px, conteneur de 1280 à 1224 px (colonnes de 80 px).
- Button : taille par défaut M, états Pressed et Focus (45 variantes), icône par défaut Placeholder.
- Header : navigation en slot natif, autant de liens que nécessaire.
- Composants corrigés après le test product designer : hauteur et largeur ajustées au contenu, textes qui passent à la ligne.
- Lib allégée : un en-tête par page composant ; les mises en situation sont dans VisuelsLib.
- `CLAUDE.md` réduit à un sommaire ; chaque règle n'est écrite qu'une fois, dans `Rules/`, avec sa raison.

### Retiré
- Fondation Motion (reportée).
