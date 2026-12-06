---
name: Légende
type: component
level: atome
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-38"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-958"   # bloc Figma Specs
  componentKey: "7babaae610b05ae333c7445d3ca28416162d184e"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - icon/size-s
  - radius/s
  - space/xs
  - color/action/primary
  - color/bg/subtle
  - color/border/brand
  - color/action/disabled
  - color/feedback/success-bg
  - color/bg/highlight
  - color/feedback/error-bg
  - color/border/default
  - color/text/subtle
  - border/width-strong
related: [Calendar]
---

# Légende

> Pastille et libellé expliquant un code couleur.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Légende dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-4695&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ Sous un [Calendar](../calendar/calendar.md), pour expliquer les états des jours.
## Quand ne pas l'utiliser
- ❌ Statut d'un élément → [Badge](../badge/badge.md).

## Anatomie
1. Pastille `icon/size-s`, `radius/s`, couleurs identiques à _Calendar/Jour.
2. Label (Caption).

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `État` | VARIANT | Sélectionné · Période · Aujourd’hui · Passé · Disponible · Réservé · Indisponible · Non renseigné | Sélectionné |
| `Label` | TEXT | — | Label |

## Usage
- Une Légende par état utilisé dans le calendrier. Remplacer « Label ».
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Les états du calendrier doivent aussi être lisibles sans couleur (libellé, `aria-label`).

## Écarts constatés
Aucun.
