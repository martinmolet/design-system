---
name: Slider
aliases: [curseur, plage, range, min max]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-157"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-498"   # bloc Figma Specs
  componentKey: "972da5128384075794f18733594460d489ba8d95"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/636322"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Position des poignées non pilotée par une propriété."
---


# Slider

> Curseur de plage à deux poignées (min et max).

## Aperçu
![Slider](/figma/slider.png)

## Anatomie
![Anatomie annotée : Slider](/figma/slider-anatomie.png)

1. Piste `space/2xs` de haut, plage `color/action/primary`.
2. Poignées `icon/size-m`, contour `border/width-strong`, Elevation/1.
3. Valeurs Min / Max (Caption).

## En situation
Filtre de prix dans la recherche.

![En situation](/figma/slider-en-situation.png)

## Quand l'utiliser
- ✅ Choisir une fourchette (prix par prestation).
- ❌ Valeur précise → [Field](../field/field.md).

## À faire / À éviter
- ✅ **Afficher les valeurs.** Les valeurs min et max rendent la plage lisible.

  ![À faire](/figma/slider-a-faire.png)

- ❌ **Masquer les valeurs.** Sans valeurs, impossible de savoir quelle plage est choisie.

  ![À éviter](/figma/slider-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Min` | TEXT | — | Min |
| `Max` | TEXT | — | Max |
| `Afficher valeurs` | BOOLEAN | true · false | true |

- Largeur `layout/content/s` par défaut, ou remplissage.
- Ajuster la position des poignées avec la largeur des calques Avant, Plage, Après.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Chaque poignée : rôle slider, valeurs `aria-valuemin|max|now`, pilotable au clavier.
