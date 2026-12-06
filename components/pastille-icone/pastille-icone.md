---
name: Pastille icône
type: component
level: atome
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-144"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-385"   # bloc Figma Specs
  componentKey: "f2adfc682268db74f0fdd97940cb1ae8dcd71b81"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - control/height-s
  - control/height-m
  - icon/size-s
  - icon/size-m
  - color/bg/subtle
  - color/bg/canvas
  - color/icon/brand
  - color/icon/default
  - radius/m
related: [Avatar, Card]
---

# Pastille icône

> Icône dans un carré coloré pour illustrer un service, une statistique ou une rubrique.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Pastille icône dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-5128&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ En tête d'une [Card](../card/card.md) de service ou de statistique.
## Quand ne pas l'utiliser
- ❌ Représenter une personne → [Avatar](../avatar/avatar.md).
- ❌ Bouton icône cliquable → [Button](../button/button.md).

## Anatomie
1. Carré `control/height-s` (M) ou `control/height-m` (L), `radius/m`.
2. Icône `icon/size-s` ou `icon/size-m`.

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Ton` | VARIANT | Marque · Neutre | Marque |
| `Size` | VARIANT | M · L | M |
| `Icône` | INSTANCE_SWAP | — | [Placeholder](../icon/icon.md) |

## Usage
- Remplacer l'icône [Placeholder](../icon/icon.md) via la propriété Icône.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Décorative : `aria-hidden` si le texte voisin suffit.

## Écarts constatés
Aucun.
