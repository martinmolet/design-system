---
name: Slider
type: component
level: atome
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-157"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-498"   # bloc Figma Specs
  componentKey: "972da5128384075794f18733594460d489ba8d95"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - layout/content/s
  - icon/size-m
  - space/2xs
  - space/xs
  - color/action/primary
  - color/border/default
  - color/bg/surface-raised
  - color/text/subtle
  - border/width-strong
  - radius/full
related: [Field]
---

# Slider

> Curseur de plage à deux poignées (min et max).


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Slider dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-5726&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ Choisir une fourchette (prix par prestation).
## Quand ne pas l'utiliser
- ❌ Valeur précise → [Field](../field/field.md).

## Anatomie
1. Piste `space/2xs` de haut, plage `color/action/primary`.
2. Poignées `icon/size-m`, contour `border/width-strong`, Elevation/1.
3. Valeurs Min / Max (Caption).

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Min` | TEXT | — | Min |
| `Max` | TEXT | — | Max |
| `Afficher valeurs` | BOOLEAN | true · false | true |

## Usage
- Largeur `layout/content/s` par défaut, ou remplissage.
- Ajuster la position des poignées avec la largeur des calques Avant, Plage, Après.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Chaque poignée : rôle slider, valeurs `aria-valuemin|max|now`, pilotable au clavier.

## Écarts constatés
1. Position des poignées non pilotée par une propriété.
