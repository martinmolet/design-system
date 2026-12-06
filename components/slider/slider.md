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
Toutes les variantes du composant dans les 8 combinaisons de modes (Clair / Sombre × Client / Pet sitter × Desktop / Mobile). Image mise à jour depuis Figma à chaque publication du site.

![Slider dans tous les modes](/figma/slider.png)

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
