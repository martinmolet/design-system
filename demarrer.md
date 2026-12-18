# Construire un écran

Ce guide s'adresse aux product designers qui construisent l'écran eux-mêmes dans Figma ; pour le faire construire par un LLM, voir [Construire un écran avec un LLM](/demarrer-llm). La librairie Figma **« Lib »** n'est pas modifiable : on l'utilise telle quelle et on signale ce qui manque.

## 1. Partir du template
1. Posez une instance de [Template/Page](/templates/page/page) directement sur le canevas et renommez-la avec le nom de l'écran. Pas besoin de frame autour : l'instance est l'écran.
2. Choisissez ses **modes** dans le panneau de droite : Responsive (Desktop ou Mobile), Light & Dark Mode (Light ou Dark), Thème (Client ou Pet sitter).
3. Réglez le Header et le Footer depuis le panneau du template (propriétés exposées).
4. Construisez votre contenu **dans le slot « Contenu »**, avec des composants du DS.

::: tip Changer de support
Pour la version mobile, dupliquez l'écran et passez l'instance en mode **Mobile**. Les largeurs, marges et colonnes s'adaptent seules.
:::

## 2. Choisir le bon composant
| Je veux… | J'utilise |
|---|---|
| Déclencher une action | [Button](/components/button/button) |
| Afficher un statut | [Badge](/components/badge/badge) |
| Filtrer des résultats | [Chip](/components/chip/chip) |
| Choisir entre plusieurs vues | [Tabs](/components/tabs/tabs) |
| Saisir une information | [Field](/components/field/field), [Checkbox](/components/checkbox/checkbox), [Switch](/components/switch/switch), [Slider](/components/slider/slider) |
| Regrouper du contenu | [Card](/components/card/card) |
| Titrer une section | [Section header](/components/section-header/section-header) |
| Montrer une personne | [Avatar](/components/avatar/avatar) |
| Afficher une note | [Note](/components/note/note) |
| Détailler un prix | [Ligne de détail](/components/ligne-de-detail/ligne-de-detail) |
| Informer ou alerter | [Callout](/components/callout/callout) |
| Choisir des dates | [Calendar](/components/calendar/calendar) |
| Comparer des valeurs chiffrées | [Graphique en barres](/components/graphique-barres/graphique-barres) |
| Montrer la répartition d'un total | [Anneau](/components/anneau/anneau) |
| Suivre un objectif | [Progression](/components/progression/progression) |

Tous les composants : [vue d'ensemble](/components/).

## 3. Les règles d'or
- **Uniquement des composants du DS.** Rien de dessiné à la main.
- **Uniquement des tokens.** Aucune couleur ni valeur tapée en dur.
- **Remplacer les valeurs neutres** : « Label », « Titre », « AB », icône pointillée.
- **Un seul bouton Primary** par écran.
- **Largeurs en colonnes** : `layout/content/*`, jamais une largeur fixe.

## 4. Il me manque quelque chose
Si aucun composant ne répond à votre besoin :
1. Vérifiez le tableau ci-dessus : un composant existant fait peut-être l'affaire.
2. Sinon, faites une **demande d'évolution** au gestionnaire du DS, Martin Molet : le besoin, le contexte, une maquette.
3. Pour explorer, frames et composants faits main sont permis. Mais rien ne part en développement sans validation : une fois la demande validée, et en attendant que le DS la couvre, le composant local est préfixé `Local/` et prêt à rejoindre le DS (tokens, auto-layout, desktop et mobile). Détails dans la [règle de construction](/Rules/06-construction-ecrans).

## Checklist avant de partager
- [ ] L'écran part de Template/Page.
- [ ] Les modes sont réglés sur l'instance du template.
- [ ] Uniquement des composants du DS (ou `Local/` validés).
- [ ] Aucune couleur ni valeur en dur.
- [ ] Plus aucune valeur neutre.
- [ ] Un seul Primary.
