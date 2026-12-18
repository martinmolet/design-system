---
name: Ligne de détail
aliases: [récapitulatif, prix, total, libellé valeur]
type: component
level: molécule
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-9"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-902"   # bloc Figma Specs
  componentKey: "c8d8c23104ae7e4930896c4b0f5ab055c9e024fe"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/636e51"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---


# Ligne de détail

> Ligne libellé / valeur alignés aux deux bords.

## Aperçu
![Ligne de détail](/figma/ligne-de-detail.png)

## Anatomie
![Anatomie annotée : Ligne de détail](/figma/ligne-de-detail-anatomie.png)

1. Label (Body/Regular) et Valeur (Body/Bold).
2. Type Total : bordure haute, Label en Body/Bold, Valeur en Heading/H3.

## En situation
Détail du prix dans la carte de réservation.

![En situation](/figma/ligne-de-detail-en-situation.png)

## Quand l'utiliser
- ✅ Détail d'un prix, récapitulatif de réservation.

## À faire / À éviter
- ✅ **Finir par un total.** Les lignes de détail, puis une ligne Total.

  ![À faire](/figma/ligne-de-detail-a-faire.png)

- ❌ **Un total au milieu.** Le Total est toujours la dernière ligne.

  ![À éviter](/figma/ligne-de-detail-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Type` | VARIANT | Default · Total | Default |
| `Label` | TEXT | — | Label |
| `Valeur` | TEXT | — | Valeur |

- Empiler des lignes Default puis une ligne Total.
- Largeur `layout/content/s` par défaut, ou remplissage.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- En code, préférer une liste de définitions (`dl`).
