# Construction d'écrans (product designers)

Règles pour toute personne, ou toute IA, qui construit un écran ou un parcours avec le DS. Le fichier Figma « Lib » n'est **pas modifiable** par les product designers : on utilise ce qu'il contient, on ne le change pas.

## 1. Toujours partir du template
- Chaque nouvelle page commence par une instance de **`Template/Page`** (page Figma « PATTERNS »). Voir [la fiche](../patterns/page/page.md).
- On ne modifie que le **slot « Contenu »**. Header et Footer se règlent par leurs propriétés exposées, jamais en détachant le template.
- Le mode **Responsive** (Desktop / Mobile), **Sémantique** (Clair / Sombre) et **Espace** (Client / Pet sitter) se choisit sur la **frame de l'écran**, pas sur les composants (laissés en mode Auto).

✅ Frame « Recherche · Mobile » en mode Mobile + `Template/Page` + contenu dans le slot.
❌ Header et Footer recopiés à la main, marges retapées, template détaché.

## 2. Toujours construire responsive, même si seul le desktop est demandé
Une demande « fais-moi le desktop » ne veut **pas** dire « desktop uniquement » : l'écran doit pouvoir passer en **Mobile** en changeant seulement le mode Responsive de la frame, **sans rien redessiner**.
- **Auto-layout partout**, aucune position absolue, aucun groupe.
- Chaque largeur de bloc liée à `layout/content/*` ou en **remplissage** (Fill) ; jamais une largeur fixe tapée.
- Espacements, paddings et gaps liés à `space/*` ; hauteurs à `control/*` ; textes avec les **styles de texte** (leurs tailles suivent `font/*`).
- Rangées de cartes ou de colonnes : auto-layout **avec retour à la ligne** (wrap), pour qu'elles s'empilent seules en mobile.
- Éléments propres à un device : visibilité liée à `device/desktop-only` ou `device/mobile-only`.
- Grille : laisser le style **`Grille/Colonnes`** de `Template/Page` (12 colonnes desktop, 4 en mobile) et aligner les blocs dessus.
- **Avant de livrer, tester** : dupliquer la frame, la passer en mode Mobile et vérifier que rien ne déborde ni ne se chevauche. Si c'est le cas, corriger la construction (pas la version mobile à la main).

✅ Rangée de 4 Card en `layout/content/s`, auto-layout horizontal avec retour à la ligne : 4 par ligne en desktop, empilées en mobile.
❌ Cartes de 288 px tapées à la main, padding de 108 px saisi en dur : l'écran ne change pas en mobile.

## 3. Uniquement des composants du DS
- Construire le contenu **exclusivement** avec les composants listés dans [`components/README.md`](../components/README.md) et les patterns de [`patterns/`](../patterns/README.md).
- **Ne rien inventer** : pas de nouveau bouton, badge, carte ou champ « maison ».
- Les zones de contenu libre passent par les **slots** prévus (Card › Contenu, Tabs › Onglets, Section header › Action…).
- Toujours remplacer les valeurs neutres : « Label », « Titre », « AB », icône Placeholder.

### Si un product designer crée un composant à la main
L'IA (ou la personne qui relit) doit :
1. **Demander son utilité** : quel besoin, dans quel contexte, quelle information ou action ?
2. **Orienter vers l'existant** le plus proche :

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

3. **Si rien ne convient** : le besoin devient une **demande d'évolution** adressée au gestionnaire du DS (besoin, contexte, maquette). En attendant, le composant local suit la section 5.

## 4. Tokens uniquement, zéro valeur en dur
- Couleurs : `color/*` uniquement. **Aucune couleur en dur** (hexa, RGB, opacité bricolée).
- Espacements, rayons, tailles : `space/*`, `radius/*`, `control/*`, `icon/*`, `layout/*`.
- Textes : styles de texte du DS (Heading/H1…, Body/…, Label, Caption…).
- Largeurs de blocs : `layout/content/*` (en colonnes), jamais une largeur fixe.

✅ Fond de bloc `color/bg/surface-raised`, largeur `layout/content/l`.
❌ `#F3EEFF`, largeur 600 px tapée, texte en Nunito 16 sans style.

## 5. Si un composant local est construit (en attendant le DS)
Il doit être **prêt à rejoindre le DS** :
- **Auto-layout** partout, aucune position absolue.
- **Tokens et styles** uniquement (section 4).
- **Toutes les versions responsive anticipées** : un seul composant qui fonctionne en Desktop **et** en Mobile grâce aux variables (`layout/content/*`, `space/*`, `device/desktop-only`, `device/mobile-only`). Le tester dans les deux modes.
- Tester aussi **Clair / Sombre** et **Client / Pet sitter**.
- **États** prévus : Default, Hover, Focus, Disabled (et Error si saisie).
- **Propriétés** nommées comme dans le DS (`Type`, `Size`, `State`, `Label`…), **valeurs par défaut neutres**, slots si le contenu varie.
- Préfixer son nom par `Local/` et le signaler au gestionnaire du DS avec la demande d'évolution.

## Checklist avant de partager un écran
- [ ] L'écran part de `Template/Page`.
- [ ] Le mode Responsive est réglé sur la frame.
- [ ] L'écran a été testé en mode **Mobile** (même si seul le desktop était demandé) : rien ne déborde, rien n'est à refaire.
- [ ] Largeurs en `layout/content/*` ou Fill, espacements en `space/*`, textes en styles.
- [ ] Uniquement des composants du DS (ou `Local/` signalés).
- [ ] Aucune couleur ni valeur en dur.
- [ ] Plus aucun « Label », « Titre » ou Placeholder.
- [ ] Un seul Button `Primary` par écran.
