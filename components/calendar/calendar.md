---
name: Calendar
type: component
level: organisme
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-210"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-1293"   # bloc Figma Specs
  componentKey: "c99240732f726c9c77465e9cd249487ae88c860c"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - control/height-m
  - control/height-s
  - color/text/default
  - color/text/subtle
  - color/icon/default
  - color/border/default
  - border/width-default
  - icon/size-s
  - radius/full
  - radius/m
  - space/2xs
  - space/xs
related: [Légende]
---

# Calendar

> Calendrier mensuel avec états de jours.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Calendar dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=64-277&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ Choisir des jours (client) ou gérer ses disponibilités (pet sitter).
## Quand ne pas l'utiliser
- ❌ Simple date → [Field](../field/field.md).

## Anatomie
1. En-tête : Mois (Heading/H3), boutons Précédent / Suivant (`control/height-s`).
2. Jours de la semaine (Caption).
3. 5 semaines de _Calendar/Jour (`control/height-m`, `radius/m`).

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Mois` | TEXT | — | Mois |

### Sous-composant `_Calendar/Jour`
| Propriété | Type | Valeurs | Défaut |
|---|---|---|---|
| `État` | VARIANT | Default · Aujourd’hui · Sélectionné · Période · Passé · Disponible · Réservé · Indisponible · Non renseigné · Hors mois | Default |
| `Jour` | TEXT | — | 1 |

## Usage
- Changer l'État et le numéro de chaque jour (Sélectionné, Période, Disponible…). Remplacer « Mois ».
- Associer une [Légende](../legende/legende.md) par état utilisé.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Grille `role="grid"`, navigation clavier, état de chaque jour annoncé (pas seulement la couleur).

## Écarts constatés
1. Boutons Précédent / Suivant non basés sur [Button](../button/button.md) (pas de variante icône seule).
2. Nombre de semaines fixe (5).
