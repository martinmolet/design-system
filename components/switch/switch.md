---
name: Switch
type: component
level: atome
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-80"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-252"   # bloc Figma Specs
  componentKey: "487453bcd79166f4988351dcecff01b33ee7a6b6"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - switch/track-width
  - switch/track-height
  - switch/thumb
  - color/action/primary
  - color/action/disabled
  - color/border/strong
  - color/border/focus
  - color/bg/surface-raised
  - color/text/default
  - color/text/subtle
  - color/text/disabled
  - border/width-strong
  - radius/full
  - space/3xs
  - space/s
related: [Checkbox]
---

# Switch

> Interrupteur on/off à effet immédiat.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Switch dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-5847&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ Activer un réglage (Visible dans les recherches, acceptation automatique, service proposé).
## Quand ne pas l'utiliser
- ❌ Choix à valider par un bouton → [Checkbox](../checkbox/checkbox.md).

## Anatomie
1. Piste `switch/track-width` × `switch/track-height`, pastille `switch/thumb`.
2. Textes : Label (Body/Bold) et Description (Caption), masquables.

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Activé` | VARIANT | Non · Oui | Non |
| `State` | VARIANT | Default · Focus · Disabled | Default |
| `Label` | TEXT | — | Label |
| `Description` | TEXT | — | Description |
| `Afficher description` | BOOLEAN | true · false | true |
| `Afficher textes` | BOOLEAN | true · false | true |

## Usage
- Remplacer « Label » et « Description », ou masquer les textes.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Rôle switch, `aria-checked`.
- Piste de 24 px de haut : la zone cliquable doit inclure les textes.

## Écarts constatés
1. Pas d'état Hover.
2. Tokens `switch/*` propres au composant (collection Responsive).
