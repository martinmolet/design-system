# Changelog

Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) — versions [SemVer](https://semver.org/lang/fr/).

## [Non publié]
### Modifié
- `Rules/06` § 2 « Anticiper l'autre format sans le livrer » : on livre seulement les écrans demandés (desktop ou mobile) ; leur construction doit permettre le passage dans l'autre format par les modes Figma, dans les deux sens, et la vérification ne laisse pas d'écran mobile dans le fichier.
- Instructions IA allégées : `CLAUDE.md` devient un sommaire (lecture de `Rules/`, ce qui ne se devine pas dans le dépôt, conventions) ; chaque règle n'est plus écrite qu'une fois, dans `Rules/`, avec sa raison ; majuscules et insistance retirées. La gouvernance passe dans `Rules/README.md` (« Qui modifie quoi ») ; `Rules/06` est resserré en 4 sections, les tokens renvoient à `Rules/01`.
### Ajouté
- Figma · style de grille **`Grille/Colonnes`**, dynamique : colonnes, marges et gouttières liées à `layout/columns`, `layout/margin`, `layout/gutter` (12 col. desktop, 4 col. mobile). Appliqué à `Template/Page`. Documenté dans Grille & layout.
- `Rules/06` : nouvelle section « Toujours construire responsive, même si seul le desktop est demandé » (auto-layout, `layout/content/*` ou Fill, `space/*`, styles de texte, wrap, test en mode Mobile avant de livrer) et points de checklist. CLAUDE.md mis à jour.
- **Fondations visuelles sur le site**, calculées depuis `tokens/` (aucune valeur saisie à la main) : nuanciers des primitives et des palettes d'espace, tableaux des tokens de couleur avec une colonne par combinaison de modes (Clair / Sombre × Client / Pet sitter), échelle typographique rendue, barres d'espacement, rayons, bordures, hauteurs de contrôle, grille desktop / mobile et largeurs `layout/content/*`, ombres d'élévation, tailles et catalogue d'icônes (SVG exportés de la Lib au build). Résumés texte conservés dans des blocs repliables pour les agents IA.
- Lib Figma · en-tête de page sur toutes les pages composants, Icônes et PATTERNS (niveau, statut, phrase d'usage, liens Documentation / GitHub / Visuels).
### Retiré
- Lib Figma · expositions « tous les modes » (mises en situation), anciens titres de page et instances libres du Header : ces visuels vivent dans VisuelsLib.
- **Documentation zeroheight** (styleguide « Truffe », en français) : Bienvenue, Règles, Fondations, 21 composants et le template de page, repris des fiches du dépôt. Chaque fiche composant affiche les visuels de VisuelsLib (aperçu, à faire / à éviter, en situation, anatomie annotée) et un encart « Source de vérité » qui renvoie vers la fiche GitHub et la Lib. Champs `zeroheight.page` renseignés, `ds.config.json` et `integrations/zeroheight.md` mis à jour.
- **VisuelsLib** : pages des 20 composants et du template ; anatomie annotée avec repères reliés à leur élément par un trait. Cadres « Visuel · … » sans fond (aperçu, anatomie, à faire, à éviter, en situation) : une image = un visuel, les textes restent en texte.
- Fiches : sections « À faire / À éviter » (une règle en texte + son visuel) et « En situation » (phrase + visuel) ; le site affiche les visuels sans fond.
- **Fichier Figma VisuelsLib** (source de tous les visuels, construits avec des instances de la Lib publiée). Pilote Card : aperçu, anatomie annotée, 8 combinaisons de modes, à faire / à éviter, en situation. Le site affiche l'aperçu (composant seul, configuration par défaut), l'anatomie, à faire / à éviter et en situation ; les 8 modes restent dans VisuelsLib.
- Lib · pilote Card : en-tête de page (nom, niveau, statut, phrase d'usage, liens Documentation / GitHub / Visuels), description du composant avec lien vers la doc, spec allégée renvoyant vers VisuelsLib ; exposition des modes retirée de la Lib.
- **Site de documentation** pour les humains (VitePress, publié sur GitHub Pages à chaque commit) : généré depuis les mêmes fiches que celles lues par l'IA. Page d'accueil, guide « Construire un écran », recherche, navigation Fondations / Composants / Patterns. Chaque fiche affiche une image du composant dans tous les modes, exportée depuis Figma (API images, jeton en secret GitHub `FIGMA`) à chaque publication : uniquement le composant, sans l'interface Figma.
- `Rules/06-construction-ecrans.md` : instructions de construction pour les product designers (partir de Template/Page, composants du DS uniquement avec table besoin → composant, tokens uniquement, composant local prêt pour le DS et responsive). CLAUDE.md : sections « Construire un écran » et « Gouvernance ».
- Figma · 17 composants génériques pour les maquettes test, chacun sur sa page avec bloc Figma Specs et fiche `components/<nom>/` : Avatar, Badge, Breadcrumb (slot Niveaux), Calendar (+ `_Calendar/Jour`), Callout, Card (slot Contenu), Checkbox, Chip, Field, Légende, Ligne de détail, Note, Pastille icône, Section header (slot Action), Slider, Switch, Tabs (slot Onglets).
- Figma · tokens Responsive `avatar/size-s|m|l` et `switch/track-width|track-height|thumb`.
- Figma · pattern **Template/Page** (page PATERNS) : Header et Footer exposés, slot natif « Contenu » vide. Fiche `patterns/page/page.md` et bloc Figma Specs.
- Figma · composant **Footer** (page Footer) : 4 slots natifs (Colonnes, Liens légaux, Réseaux, Stores) et sous-composants `_Footer/Colonne`, `_Footer/Lien`, `_Footer/Réseau`, `_Footer/Store`. Colonnes en `layout/content/s` qui s'empilent seules en mobile. Fiche `components/footer/footer.md` et bloc Figma Specs.
- Figma · composant **Header** (page Header, 2 variantes) et sous-composant `_Header/Lien` : adaptation desktop / mobile entièrement pilotée par les variables. Fiche `components/header/header.md` et bloc Figma Specs (43:38).
- Figma · variables `device/name`, `device/desktop-only`, `device/mobile-only` (collection Responsive).
- Figma · tokens `layout/column-width` et `layout/content/*` (xs · s · m · l · xl · 2xl · fill · full) : largeurs de composants en nombre de colonnes, inspirées d'AVENIR.
- Structure initiale du design system.
- Tokens importés du fichier Figma « Lib » (2026-12-04) : 4 collections, 235 variables, 11 styles de texte, 4 styles d'effet.
- Fiches Button et Icon ; fondations (thèmes, couleur, typographie, espacement, élévation, iconographie, grille).
- Script `scripts/build_tokens_from_figma.py`.
- Figma · Button : états **Pressed** et **Focus** (18 variantes, 45 au total).
- Figma · token `color/bg/subtle-pressed` (Clair `brand/200`, Sombre `brand/900`).
- Figma · icône `Icône/Placeholder` (30:28, Lucide « square-dashed ») : icône neutre par défaut des composants.
- button.md : valeurs résolues (4 combinaisons), contrastes WCAG, règles pour la génération par IA, alternatives Chip/Badge, règle de remplacement du label et de l'icône par défaut, 4 écarts constatés.
### Modifié
- Corrections issues du test « product designer » (2026-12-06) :
  - Card, Callout, Field, Ligne de détail, Section header, Slider : hauteur ajustée au contenu (elle était fixe et coupait le contenu) ; Chip et `_Tabs/Onglet` : largeur ajustée au contenu.
  - Section header, Callout, Field (Label), `_Footer/Colonne` (Titre) : les textes passent à la ligne.
  - Field : `Afficher aide` masque tout le pied, sans espace résiduel.
  - `_Footer/Store` : nouvelle propriété `Icône` (échange d'instance) pour remplacer le Placeholder.
- Figma · chaque page composant (et le Template/Page) reçoit une **Exposition · tous les modes** (8 combinaisons de modes). Blocs Specs : visuel d'anatomie, section « États et modes » renvoyant vers l'exposition en instances réelles (pas de capture, pour éviter le doublon), liens vers les composants cités hors de la page.
- Fiches `.md` : liens croisés vers les autres fiches.
- Figma · Header : la navigation devient un **slot natif** « Navigation » (composant recommandé `_Header/Lien`), autant de liens que nécessaire ; propriétés `Lien 4` et `Lien 5` retirées. Usage documenté dans la description du composant, le bloc Specs et header.md (0.2.0).
- Figma · grille desktop : `layout/margin` 80 → 108, `layout/container` 1280 → 1224 (colonnes rondes de 80 px). Les écrans liés à ces variables s'élargissent de marge.
- Script d'export : prise en compte des nouvelles variables Responsive.
- Figma · specs du Button : description, légende d'anatomie (anneau de focus), nouvelle section « États » (tokens par état et par type).
- Figma · Button : taille par défaut **M** (ordre des lignes M, S, L).
- Figma · Button : icône par défaut `Icône/Plus` → `Icône/Placeholder` ; couleurs d'icône reliées par variante (`color/icon/on-action`, `default`, `brand`).
- Figma · Button : propriétés `Label`, `Icône gauche` et `Icône` reliées sur les 18 variantes Pressed et Focus (elles ne l'étaient pas).
- button.md 0.3.0 : tokens Disabled corrigés par type (Secondary = contour `color/border/default`, Ghost = ni fond ni contour) ; ajout de `color/border/default` et `color/icon/*` au frontmatter.
- Figma · bloc Specs « Button » (14:30) mis à jour : 45 variantes, défauts M / Label / Placeholder, états Pressed et Focus, écarts constatés. Lien `figma.spec` de button.md pointé dessus.
- Template de fiche : noms de tokens avec `/` (`color/action/primary`) au lieu de points.
- icon.md et integrations/figma.md : 29 icônes, 45 variantes de Button.
### Retiré
- Figma · cadre « Button — Spécification » (16:3) supprimé ; lien `figma.spec` retiré de button.md.
- Fondation Motion (reportée). Documentation zeroheight reportée.
