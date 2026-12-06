---
name: Card
type: component
level: molécule
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-183"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-1208"   # bloc Figma Specs
  componentKey: "a6258363df945ba48d5ce41fd384a2a038816d7b"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - layout/content/s
  - color/bg/surface-raised
  - color/bg/subtle
  - color/border/subtle
  - border/width-default
  - radius/l
  - space/l
  - space/m
related: [Avatar, Badge, Note, Ligne de détail, Pastille icône]
---

# Card

> Conteneur générique, contenu libre par slot natif.

## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Card dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=61-240&embed-host=truffe-ds" allowfullscreen></iframe>

::: info Accès
L'aperçu s'affiche si vous avez accès au fichier Figma « Lib ».
:::

## Quand l'utiliser
- ✅ Service, profil, statistique, demande, avis, panneau latéral.

## Anatomie
1. Fond `color/bg/surface-raised` (Élevée : Elevation/1, Contour : `color/border/subtle`) ou `color/bg/subtle` (Plate).
2. `radius/l`, padding `space/l`, espacement `space/m`.
3. Slot Contenu, vide par défaut.

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Style` | VARIANT | Élevée · Contour · Plate | Élevée |
| `Contenu` | SLOT | — | vide |

## Usage
- Largeur `layout/content/s` par défaut : choisir une autre largeur `layout/content/*` ou le remplissage selon la grille.
- Remplir le slot avec des composants du DS en auto-layout.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Si toute la carte est cliquable, un seul lien principal dans la carte.

## Écarts constatés
Aucun.
