# INDEX · carte du dépôt pour les agents IA

Généré par `python3 scripts/build_index.py` : ne pas modifier à la main.
Chaque section est donnée avec ses lignes (`début-fin`) : lire **seulement** ces lignes du fichier.
Méthode de recherche : `.claude/skills/truffe-question/SKILL.md`.

## Composants et template
Sections communes à toutes les fiches : Aperçu, Anatomie, En situation, Quand l'utiliser, À faire / À éviter, Propriétés, Accessibilité, puis les Spécifications (tokens, contrastes, états, règles IA).

| Composant | Autres noms | Rôle | Fichier | Sections (lignes) |
|---|---|---|---|---|
| **Anneau** | donut, camembert, répartition, graphique circulaire | Répartition d'un total en 4 parts au plus, avec sa légende. | `components/anneau/anneau.md` | Aperçu 38-39 / Anatomie 41-46 / En situation 48-51 / Quand l'utiliser 53-57 / À faire / À éviter 59-69 / Propriétés 71-88 / · Sous-composant _Anneau/Entrée 79-88 / Accessibilité 90-92 / Spécifications 94-112 / · Tokens 95-105 / · Règles pour la génération par IA 107-112 |
| **Avatar** | photo de profil, initiales, portrait | Représente une personne ou un animal par ses initiales ou une icône. | `components/avatar/avatar.md` | Aperçu 40-41 / Anatomie 43-47 / En situation 49-52 / Quand l'utiliser 54-56 / À faire / À éviter 58-65 / Propriétés 67-75 / Accessibilité 77-78 |
| **Badge** | statut, étiquette, tag, compteur | Étiquette non cliquable : statut, caractéristique ou compteur. | `components/badge/badge.md` | Aperçu 40-41 / Anatomie 43-47 / En situation 49-52 / Quand l'utiliser 54-57 / À faire / À éviter 59-66 / Propriétés 68-78 / Accessibilité 80-81 |
| **Breadcrumb** | fil d'Ariane, chemin, arborescence | Fil d'Ariane : situe la page dans l'arborescence. | `components/breadcrumb/breadcrumb.md` | Aperçu 34-35 / Anatomie 37-40 / En situation 42-45 / Quand l'utiliser 47-49 / À faire / À éviter 51-58 / Propriétés 60-72 / · Sous-composant _Breadcrumb/Niveau 65-72 / Accessibilité 74-75 |
| **Button** | bouton, CTA, action, lien bouton | Déclenche une action. Un seul Primary par écran. | `components/button/button.md` | Aperçu 61-64 / Anatomie 66-71 / En situation 73-76 / Quand l'utiliser 78-85 / À faire / À éviter 87-94 / Propriétés 96-106 / Accessibilité 108-112 / Spécifications 114-194 / · Tokens par taille 115-122 / · Tokens par type 124-129 / · Disabled 131-138 / · Valeurs résolues 140-157 / · Contrastes (WCAG 2.2) 159-174 / · États 176-179 / · Règles pour la génération par IA 181-188 / · Exemple 190-194 |
| **Calendar** | calendrier, dates, disponibilités, date picker | Calendrier mensuel avec états de jours. | `components/calendar/calendar.md` | Aperçu 43-44 / Anatomie 46-51 / En situation 53-56 / Quand l'utiliser 58-60 / À faire / À éviter 62-69 / Propriétés 71-84 / · Sous-composant _Calendar/Jour 76-84 / Accessibilité 86-87 |
| **Callout** | encart, alerte, message, info, astuce, bannière | Encart de message ou d'astuce dans la page. | `components/callout/callout.md` | Aperçu 42-43 / Anatomie 45-49 / En situation 51-54 / Quand l'utiliser 56-58 / À faire / À éviter 60-67 / Propriétés 69-80 / Accessibilité 82-83 |
| **Card** | carte, conteneur, bloc, tuile | Conteneur générique, contenu libre par slot natif. | `components/card/card.md` | Aperçu 37-38 / Anatomie 40-45 / En situation 47-50 / Quand l'utiliser 52-53 / À faire / À éviter 55-62 / Propriétés 64-72 / Accessibilité 74-75 |
| **Checkbox** | case à cocher, choix multiple | Case à cocher avec libellé, pour des choix multiples indépendants. | `components/checkbox/checkbox.md` | Aperçu 45-46 / Anatomie 48-53 / En situation 55-58 / Quand l'utiliser 60-62 / À faire / À éviter 64-71 / Propriétés 73-82 / Accessibilité 84-86 |
| **Chip** | filtre, puce, option, sélection | Option de filtre cliquable et sélectionnable. | `components/chip/chip.md` | Aperçu 43-44 / Anatomie 46-50 / En situation 52-55 / Quand l'utiliser 57-60 / À faire / À éviter 62-69 / Propriétés 71-78 / Accessibilité 80-82 |
| **Field** | champ, input, saisie, formulaire, select, liste déroulante, textarea | Champ de formulaire : texte, liste déroulante ou zone de texte. | `components/field/field.md` | Aperçu 50-51 / Anatomie 53-58 / En situation 60-63 / Quand l'utiliser 65-67 / À faire / À éviter 69-76 / Propriétés 78-92 / Accessibilité 94-96 |
| **Footer** | pied de page | Pied de page de toutes les pages. Un seul composant pour desktop et mobile, sans variante : tout le contenu passe par des slots natifs. | `components/footer/footer.md` | Aperçu 53-58 / Anatomie 60-65 / En situation 67-68 / Quand l'utiliser 70-71 / À faire / À éviter 73-74 / Propriétés 76-103 / · Utiliser les slots 85-89 / · Utiliser les slots 91-95 / · Sous-composants 97-103 / Accessibilité 105-107 / Spécifications 109-120 / · Principe d'automatisation 110-120 |
| **Graphique en barres** | bar chart, histogramme, graphique, data viz, dataviz | Compare des valeurs dans le temps ou entre catégories. Une barre peut être mise en avant. | `components/graphique-barres/graphique-barres.md` | Aperçu 35-36 / Anatomie 38-44 / En situation 46-49 / Quand l'utiliser 51-56 / À faire / À éviter 58-69 / Propriétés 71-87 / · Sous-composant _Graphique en barres/Barre 76-87 / Accessibilité 89-92 / Spécifications 94-113 / · Tokens 95-103 / · Hauteurs 105-106 / · Règles pour la génération par IA 108-113 |
| **Header** | en-tête, navigation, barre du haut, menu | En-tête de toutes les pages. Un seul composant pour desktop et mobile : il s'adapte tout seul au mode Responsive de l'écran. | `components/header/header.md` | Aperçu 61-66 / Anatomie 68-75 / En situation 77-78 / Quand l'utiliser 80-83 / À faire / À éviter 85-86 / Propriétés 88-118 / · Utiliser le slot Navigation 103-110 / · Sous-composant _Header/Lien 112-118 / Accessibilité 120-123 / Spécifications 125-144 / · Principe d'automatisation (hérité d'AVENIR) 126-138 / · Exemple 140-144 |
| **Icon** | icône, pictogramme, Lucide | Icônes Lucide, 24 px, vectorisées : le trait est converti en forme, remplie avec color/icon/default. Composants Figma nommés Icône/<Nom>. | `components/icon/icon.md` | Aperçu 24-25 / Anatomie 27-30 / En situation 32-33 / Quand l'utiliser 35-36 / À faire / À éviter 38-42 / Propriétés 44-45 / Accessibilité 47-48 / Spécifications 50-86 / · Nouvelle icône 51-52 / · Catalogue (29) 54-86 |
| **Légende** | légende, code couleur | Pastille et libellé expliquant un code couleur. | `components/legende/legende.md` | Aperçu 42-43 / Anatomie 45-49 / En situation 51-54 / Quand l'utiliser 56-58 / À faire / À éviter 60-63 / Propriétés 65-72 / Accessibilité 74-75 |
| **Ligne de détail** | récapitulatif, prix, total, libellé valeur | Ligne libellé / valeur alignés aux deux bords. | `components/ligne-de-detail/ligne-de-detail.md` | Aperçu 36-37 / Anatomie 39-43 / En situation 45-48 / Quand l'utiliser 50-51 / À faire / À éviter 53-60 / Propriétés 62-71 / Accessibilité 73-74 |
| **Note** | avis, étoiles, notation, rating | Note moyenne : étoile, valeur et détail. | `components/note/note.md` | Aperçu 34-35 / Anatomie 37-41 / En situation 43-46 / Quand l'utiliser 48-49 / À faire / À éviter 51-58 / Propriétés 60-68 / Accessibilité 70-71 |
| **Pastille icône** | pastille, icône colorée, illustration de service | Icône dans un carré coloré pour illustrer un service, une statistique ou une rubrique. | `components/pastille-icone/pastille-icone.md` | Aperçu 38-39 / Anatomie 41-45 / En situation 47-50 / Quand l'utiliser 52-55 / À faire / À éviter 57-64 / Propriétés 66-74 / Accessibilité 76-77 |
| **Progression** | jauge, barre de progression, objectif, avancement, progress | Avancement vers un objectif, en ligne ou en demi-cercle. | `components/progression/progression.md` | Aperçu 36-37 / Anatomie 39-49 / En situation 51-54 / Quand l'utiliser 56-60 / À faire / À éviter 62-69 / Propriétés 72-82 / Accessibilité 84-86 / Spécifications 88-104 / · Tokens 89-98 / · Règles pour la génération par IA 100-104 |
| **Section header** | titre de section, en-tête de section | Titre de section avec description et action optionnelles. | `components/section-header/section-header.md` | Aperçu 35-36 / Anatomie 38-42 / En situation 44-47 / Quand l'utiliser 49-51 / À faire / À éviter 53-60 / Propriétés 62-72 / Accessibilité 74-75 |
| **Slider** | curseur, plage, range, min max | Curseur de plage à deux poignées (min et max). | `components/slider/slider.md` | Aperçu 40-41 / Anatomie 43-48 / En situation 50-53 / Quand l'utiliser 55-57 / À faire / À éviter 59-66 / Propriétés 68-77 / Accessibilité 79-80 |
| **Switch** | interrupteur, toggle, on off | Interrupteur on/off à effet immédiat. | `components/switch/switch.md` | Aperçu 46-47 / Anatomie 49-53 / En situation 55-58 / Quand l'utiliser 60-62 / À faire / À éviter 64-71 / Propriétés 73-84 / Accessibilité 86-88 |
| **Tabs** | onglets, sélecteur segmenté, segmented control | Onglets ou sélecteur segmenté, contenu par slot natif. | `components/tabs/tabs.md` | Aperçu 39-40 / Anatomie 42-46 / En situation 48-51 / Quand l'utiliser 53-55 / À faire / À éviter 57-64 / Propriétés 66-79 / · Sous-composant _Tabs/Onglet 71-79 / Accessibilité 81-82 |
| **Template/Page** | template, gabarit, page, écran, layout | Le point de départ de tout écran : Header en haut, slot natif « Contenu » vide au milieu, Footer en bas. Un seul template pour desktop et mobile, pour ne plus replacer Header, Footer et marges à chaque écran. | `templates/page/page.md` | Aperçu 24-29 / Anatomie 31-40 / En situation 42-43 / Quand l'utiliser 45-46 / À faire / À éviter 48-52 / Propriétés 54-64 / · Utilisation 60-64 / Accessibilité 66-67 / Spécifications 69-72 / · Composants utilisés 70-72 |

## Versions des composants
Version actuelle de chaque composant (identique à la fin de sa description dans Figma) et mises à jour depuis 1.1, avec leur type : correctif, évolution ou rupture. Sert à `ds-compliant` pour mesurer le retard d'un fichier.

| Composant | Version | Mises à jour (version · type) |
|---|---|---|
| Anneau | 1.1 | — |
| Avatar | 1.1 | — |
| Badge | 1.1 | — |
| Breadcrumb | 1.1 | — |
| Button | 1.1 | — |
| Calendar | 1.1 | — |
| Callout | 1.1 | — |
| Card | 1.1 | — |
| Checkbox | 1.1 | — |
| Chip | 1.1 | — |
| Field | 1.1 | — |
| Footer | 1.1 | — |
| Graphique en barres | 1.1 | — |
| Header | 1.1 | — |
| Icon | 1.1 | — |
| Légende | 1.1 | — |
| Ligne de détail | 1.1 | — |
| Note | 1.1 | — |
| Pastille icône | 1.1 | — |
| Progression | 1.1 | — |
| Section header | 1.1 | — |
| Slider | 1.1 | — |
| Switch | 1.1 | — |
| Tabs | 1.1 | — |
| Template/Page | 1.1 | — |

## Fondations et règles

| Titre | Fichier | Sections (lignes) |
|---|---|---|
| **Couleur** | `foundations/couleur.md` | Comment les collections s'enchaînent 16-24 / Primitives 26-29 / Light & Dark Mode 31-32 / Collection Thème 34-69 / · Fonds · color/bg/* 37-38 / · Texte · color/text/* 40-41 / · Actions · color/action/* 43-44 / · Contours · color/border/* 46-47 / · Icônes · color/icon/* 49-50 / · Messages d'état · color/feedback/* 52-53 / · Données · color/data/* 55-69 / Scopes Figma 71-72 / À faire / À éviter 74-77 / Résumé en texte (agents IA, lecture sur GitHub) 79-91 |
| **Élévation** | `foundations/elevation.md` | fichier court : lire en entier (25 lignes) |
| **Espacement, rayons & bordures** | `foundations/espacement.md` | Espacements · space/* 14-17 / Rayons · radius/* 19-21 / Bordures · border/* 23-25 / Contrôles · control/* 27-30 / Tailles propres à un composant 32-35 / À faire / À éviter 37-39 |
| **Grille & layout** | `foundations/grille.md` | Grille 16-21 / · Style de grille Figma · Grille/Colonnes 20-21 / Valeurs en texte (agents IA, lecture sur GitHub) 23-38 / Largeurs de contenu 40-43 / Valeurs en texte 45-59 / Règles d'usage 61-64 / Variables de device 66-73 |
| **Iconographie** | `foundations/iconographie.md` | Tailles · icon/size-* 16-21 / Couleurs · color/icon/* 23-24 / Catalogue 26-29 |
| **Thèmes & modes** | `foundations/themes.md` | Une seule collection de couleurs à utiliser 22-23 / Construction 25-38 / Règle 40-41 |
| **Typographie** | `foundations/typographie.md` | Familles 14-19 / Échelle 21-24 / Valeurs en texte (agents IA, lecture sur GitHub) 26-42 / Tokens de taille et d'interligne 44-49 / À faire / À éviter 51-53 |
| **Principes** | `Rules/00-principes.md` | fichier court : lire en entier (10 lignes) |
| **Tokens** | `Rules/01-tokens.md` | fichier court : lire en entier (14 lignes) |
| **Nommage** | `Rules/02-nommage.md` | fichier court : lire en entier (16 lignes) |
| **Composants** | `Rules/03-composants.md` | fichier court : lire en entier (12 lignes) |
| **Accessibilité (WCAG 2.2 AA)** | `Rules/04-accessibilite.md` | fichier court : lire en entier (8 lignes) |
| **Contenu & microcopie** | `Rules/05-contenu.md` | fichier court : lire en entier (6 lignes) |
| **Construction d'écrans (product designers)** | `Rules/06-construction-ecrans.md` | 1. Partir du template 5-11 / 2. Anticiper l'autre format sans le livrer 13-25 / 3. Composants du DS et tokens 27-53 / · Si un product designer crée un composant à la main 30-53 / 4. Composant local, en attendant le DS 55-56 / Avant de partager un écran 58-62 |
| **Rules · règles du design system** | `Rules/README.md` | Qui modifie quoi 5-16 |

## Tokens
- Valeur d'un token dans les 4 modes : `python3 scripts/ds_lookup.py token <nom>` (sinon `tokens/theme/client.json` → `tokens/light-dark/light.json` → `tokens/primitives/primitives.json`).
- Quel token pour quel usage : `Rules/01-tokens.md` et le tableau de `foundations/couleur.md`.
