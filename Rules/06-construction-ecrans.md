# Construction d'écrans (product designers)

Pour toute personne, ou toute IA, qui construit un écran ou un parcours avec le DS. On utilise la Lib sans la modifier (voir [qui modifie quoi](README.md)).

## 1. Partir du template
Chaque écran est une instance de `Template/Page` (page Figma « TEMPLATES », voir [la fiche](../templates/page/page.md)) posée directement sur le canevas : l'instance est l'écran, sans frame autour. Header, Footer, marges et grille y sont déjà réglés : on ne remplit que le slot « Contenu », et Header et Footer se règlent par leurs propriétés exposées.

Les modes Responsive (Desktop / Mobile), Light & Dark Mode (Light / Dark) et Thème (Client / Pet sitter) se choisissent sur cette instance ; tout ce qu'elle contient reste en mode Auto et suit. Une frame autour n'apporte rien et double l'endroit où régler les modes.

✅ Instance `Template/Page` renommée « Recherche · Mobile », en mode Mobile, contenu dans le slot.
❌ Frame vide créée pour accueillir le template ; Header et Footer recopiés à la main ; template détaché.

## 2. Anticiper l'autre format sans le livrer
On livre ce qui est demandé, et seulement ça : des écrans desktop si la demande porte sur le desktop, des écrans mobiles si elle porte sur le mobile, sans ajouter l'autre format. Mais l'équipe obtient l'autre version en changeant le mode Responsive de l'écran ; chaque écran est donc construit pour que ce changement de mode suffise le jour où l'autre format est demandé, dans un sens comme dans l'autre.
- Auto-layout partout, sans position absolue ni groupe.
- Largeurs en `layout/content/*` ou en remplissage ; espacements en `space/*` ; hauteurs en `control/*` ; textes avec les styles de texte (leurs tailles suivent `font/*`).
- Rangées de cartes ou de colonnes en auto-layout avec retour à la ligne : empilées en mobile, côte à côte en desktop.
- Éléments propres à un device : visibilité liée à `device/desktop-only` ou `device/mobile-only`.
- Aligner les blocs sur le style de grille `Grille/Colonnes` du template (12 colonnes en desktop, 4 en mobile).
- Pour vérifier, passer l'écran dans l'autre mode puis le remettre (ou utiliser une copie supprimée ensuite). Si quelque chose déborde ou reste étroit, corriger la construction. Cette vérification ne laisse pas d'écran supplémentaire dans le fichier.

✅ Rangée de 4 Card en `layout/content/s`, auto-layout horizontal avec retour à la ligne : 4 par ligne en desktop, empilées en mobile.
❌ Cartes de 288 px et padding de 108 px saisis à la main : l'écran ne change pas en mobile.
❌ Demande « écrans desktop » livrée avec des écrans mobiles en plus (ou l'inverse).
❌ Écran mobile construit en largeurs fixes de 343 px : en desktop, il reste une colonne étroite.

## 3. Composants du DS et tokens
Le contenu se construit avec les composants de [`components/`](../components/README.md) et les patterns de [`patterns/`](../patterns/README.md), et les valeurs avec les tokens ([01-tokens](01-tokens.md)). Les zones de contenu libre passent par les slots prévus (Card › Contenu, Tabs › Onglets, Section header › Action…). Les valeurs neutres (« Label », « Titre », « AB », icône Placeholder) sont des emplacements à remplacer.

### Si un product designer crée un composant à la main
L'IA, ou la personne qui relit, demande d'abord son utilité (quel besoin, quel contexte, quelle information ou action), puis oriente vers l'existant le plus proche :

| Besoin exprimé | Composant du DS |
|---|---|
| Déclencher une action | [Button](../components/button/button.md) |
| Afficher un statut ou une caractéristique | [Badge](../components/badge/badge.md) |
| Filtrer, sélectionner une option | [Chip](../components/chip/chip.md) |
| Choisir entre plusieurs vues ou statuts | [Tabs](../components/tabs/tabs.md) |
| Saisir une information | [Field](../components/field/field.md), [Checkbox](../components/checkbox/checkbox.md), [Switch](../components/switch/switch.md), [Slider](../components/slider/slider.md) |
| Regrouper du contenu | [Card](../components/card/card.md) (slot Contenu) |
| Titrer une section | [Section header](../components/section-header/section-header.md) |
| Représenter une personne ou un animal | [Avatar](../components/avatar/avatar.md) |
| Illustrer un service ou une statistique | [Pastille icône](../components/pastille-icone/pastille-icone.md) |
| Afficher une note | [Note](../components/note/note.md) |
| Détailler un prix, un récapitulatif | [Ligne de détail](../components/ligne-de-detail/ligne-de-detail.md) |
| Informer, alerter, donner une astuce | [Callout](../components/callout/callout.md) |
| Choisir des dates | [Calendar](../components/calendar/calendar.md) + [Légende](../components/legende/legende.md) |
| Situer la page | [Breadcrumb](../components/breadcrumb/breadcrumb.md) |
| Comparer des valeurs chiffrées | [Graphique en barres](../components/graphique-barres/graphique-barres.md) |
| Montrer la répartition d'un total | [Anneau](../components/anneau/anneau.md) |
| Suivre un objectif | [Progression](../components/progression/progression.md) |

Si rien ne convient, le besoin devient une demande d'évolution (besoin, contexte, maquette) adressée au gestionnaire du DS, Martin Molet, dès que le besoin apparaît. Un composant local peut servir à explorer, mais ne part en développement qu'après validation (section 4).

## 4. Composant local, en attendant le DS
En exploration, il est libre ([principe 1](00-principes.md)). Pour partir en développement, il faut la validation de la demande d'évolution par le gestionnaire du DS : elle évite de coder un composant que le DS couvre déjà ou traiterait autrement. Il est alors construit pour pouvoir rejoindre le DS sans être refait : mêmes exigences que l'écran (sections 2 et 3), testé aussi en Light / Dark et Client / Pet sitter, états prévus (Default, Hover, Focus, Disabled, et Error pour une saisie), propriétés nommées comme dans le DS (`Type`, `Size`, `State`, `Label`…) avec des valeurs par défaut neutres. Son nom commence par `Local/` et la demande d'évolution validée l'accompagne.

## Avant de partager un écran
- [ ] C'est une instance de `Template/Page`, modes réglés sur l'instance.
- [ ] Seuls les écrans demandés sont livrés, et ils passeraient dans l'autre format par un simple changement de mode.
- [ ] Composants du DS (ou `Local/` validés) et tokens uniquement ; rien d'exploratoire ne part en développement.
- [ ] Plus aucun « Label », « Titre » ou Placeholder ; un seul Button `Primary`.
