---
name: Icon
aliases: [icône, pictogramme, Lucide]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=0-1"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/351b60"
tokens: [color/icon/default, color/icon/subtle, color/icon/brand, color/icon/on-action, icon/size-s, icon/size-m, icon/size-l]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Dans la Lib, des instances d'icônes sont colorées avec des tokens hors color/icon/* (color/text/inverse, color/text/on-accent, color/text/disabled, color/feedback/*, color/bg/highlight pour le remplissage de l'étoile). Rules/01 réserve color/icon/* aux icônes : tokens manquants à créer dans Figma (icon/inverse, icon/disabled, icon/feedback-*)."
---

# Icon

> Icônes **Lucide**, 24 px, vectorisées : le trait est converti en forme, remplie avec `color/icon/default`. Composants Figma nommés `Icône/<Nom>`.

## Aperçu
<IconGrid />

## Anatomie
1. **Tracé** : calque unique `Tracé`, issu du trait Lucide de 2 px sur une grille de 24 px, vectorisé. Il grandit avec l'icône : 1,33 px visuels en S, 2 px en M, 2,67 px en L, comme un SVG Lucide en code. `Icône/Étoile` garde en plus un calque `Remplissage` sous le tracé, pour l'étoile pleine des notes.
2. **Taille** : `icon/size-s` (16 / 20 mobile) · `icon/size-m` (24) · `icon/size-l` (32).
3. **Couleur** du remplissage : `color/icon/default` · `color/icon/subtle` · `color/icon/brand` · `color/icon/on-action`.

## En situation
À compléter.

## Quand l'utiliser
À compléter.

## À faire / À éviter
- ✅ Choisir l'icône par échange d'instance dans le composant parent.
- ❌ Recolorer une icône hors des tokens `color/icon/*`.
- ❌ Ajouter un trait (stroke) à une icône : la couleur passe par le remplissage.
- ❌ Laisser `Icône/Placeholder` (carré pointillé) dans un écran : c'est l'icône neutre par défaut des composants, à remplacer.

## Propriétés
Aucune propriété : chaque icône est un composant (`Icône/<Nom>`), choisi par la propriété d'échange d'instance (INSTANCE_SWAP) du composant qui l'accueille.

## Accessibilité
- Une icône seule (sans texte) doit avoir un libellé accessible.

::: details Spécifications
### Nouvelle icône
Issue de Lucide, 24 px. Vectoriser le trait (Contour du trait, puis Aplatir) en un calque `Tracé`, contraintes Mise à l'échelle, remplissage lié à `color/icon/default`. Une icône non vectorisée garde un trait de 2 px à toutes les tailles : trop gras en S, trop maigre en L.

### Catalogue (29)
| Figma | Nom code | Node |
|---|---|---|
| `Icône/Recherche` | `recherche` | [5-8](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-8) |
| `Icône/Calendrier` | `calendrier` | [5-14](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-14) |
| `Icône/Lieu` | `lieu` | [5-18](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-18) |
| `Icône/Étoile` | `etoile` | [5-21](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-21) |
| `Icône/Favori` | `favori` | [5-24](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-24) |
| `Icône/Check` | `check` | [5-27](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-27) |
| `Icône/Chevron gauche` | `chevron-gauche` | [5-30](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-30) |
| `Icône/Chevron droite` | `chevron-droite` | [5-33](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-33) |
| `Icône/Chevron bas` | `chevron-bas` | [5-36](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-36) |
| `Icône/Patte` | `patte` | [5-42](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-42) |
| `Icône/Maison` | `maison` | [5-46](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-46) |
| `Icône/Utilisateur` | `utilisateur` | [5-50](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-50) |
| `Icône/Notification` | `notification` | [5-54](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-54) |
| `Icône/Filtres` | `filtres` | [5-65](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-65) |
| `Icône/Horloge` | `horloge` | [5-69](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-69) |
| `Icône/Chien` | `chien` | [5-76](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-76) |
| `Icône/Message` | `message` | [5-79](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-79) |
| `Icône/Fermer` | `fermer` | [5-83](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-83) |
| `Icône/Plus` | `plus` | [5-87](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-87) |
| `Icône/Placeholder` | `placeholder` | [30-28](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=30-28) |
| `Icône/Réglages` | `reglages` | [5-91](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-91) |
| `Icône/Promenade` | `promenade` | [5-97](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-97) |
| `Icône/Nuit` | `nuit` | [5-100](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-100) |
| `Icône/Euro` | `euro` | [5-105](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-105) |
| `Icône/Demandes` | `demandes` | [5-109](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-109) |
| `Icône/Tableau de bord` | `tableau-de-bord` | [5-115](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-115) |
| `Icône/Vérifié` | `verifie` | [5-119](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-119) |
| `Icône/Menu` | `menu` | [5-124](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-124) |
| `Icône/Os` | `os` | [5-127](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=5-127) |
:::
