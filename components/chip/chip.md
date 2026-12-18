---
name: Chip
aliases: [filtre, puce, option, sélection]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=54-142"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-132"   # bloc Figma Specs
  componentKey: "2b4b72b565741dfbdb194b459d34317b654e4f3d"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/90e283"
code:
  path: ""
tokens:
  - control/height-s
  - color/bg/surface-raised
  - color/bg/subtle
  - color/action/primary
  - color/border/default
  - color/border/focus
  - color/text/default
  - color/text/on-action
  - border/width-default
  - border/width-strong
  - radius/full
  - space/2xs
  - space/m
related: [Badge, Tabs]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Hauteur `control/height-s` sous la cible tactile de Rules/04."
---


# Chip

> Option de filtre cliquable et sélectionnable.

## Aperçu
![Chip](/figma/chip.png)

## Anatomie
![Anatomie annotée : Chip](/figma/chip-anatomie.png)

1. Hauteur `control/height-s`, padding `space/m`, pilule `radius/full`.
2. Label.

## En situation
Filtre par service dans la recherche.

![En situation](/figma/chip-en-situation.png)

## Quand l'utiliser
- ✅ Filtrer des résultats (type de service, note minimum). Plusieurs Chips peuvent être sélectionnés.
- ❌ Statut non cliquable → [Badge](../badge/badge.md).
- ❌ Choix exclusif entre vues → [Tabs](../tabs/tabs.md).

## À faire / À éviter
- ✅ **Filtrer une liste.** Plusieurs Chips peuvent être sélectionnés.

  ![À faire](/figma/chip-a-faire.png)

- ❌ **Afficher un statut.** Un statut non cliquable est un Badge, pas un Chip.

  ![À éviter](/figma/chip-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `State` | VARIANT | Default · Hover · Selected · Focus | Default |
| `Label` | TEXT | — | Label |

- Selected : fond `color/action/primary`. Remplacer « Label ».
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Rôle checkbox ou bouton à bascule (`aria-pressed`).
- Hauteur S (36 / 40) sous `control/touch-target` : prévoir une zone cliquable élargie.
