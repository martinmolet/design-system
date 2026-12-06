---
name: Ligne de détail
type: component
level: molécule
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-9"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-902"   # bloc Figma Specs
  componentKey: "c8d8c23104ae7e4930896c4b0f5ab055c9e024fe"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - layout/content/s
  - color/text/default
  - color/text/subtle
  - color/border/subtle
  - border/width-default
  - space/m
  - space/s
related: [Card]
---

# Ligne de détail

> Ligne libellé / valeur alignés aux deux bords.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Ligne de détail dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-4921&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ Détail d'un prix, récapitulatif de réservation.

## Anatomie
1. Label (Body/Regular) et Valeur (Body/Bold).
2. Type Total : bordure haute, Label en Body/Bold, Valeur en Heading/H3.

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Type` | VARIANT | Default · Total | Default |
| `Label` | TEXT | — | Label |
| `Valeur` | TEXT | — | Valeur |

## Usage
- Empiler des lignes Default puis une ligne Total.
- Largeur `layout/content/s` par défaut, ou remplissage.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- En code, préférer une liste de définitions (`dl`).

## Écarts constatés
Aucun.
