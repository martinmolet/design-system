---
name: Switch
aliases: [interrupteur, toggle, on off]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-80"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-252"   # bloc Figma Specs
  componentKey: "487453bcd79166f4988351dcecff01b33ee7a6b6"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/850bdd"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Pas d'état Hover."
  - "Tokens `switch/*` propres au composant (collection Responsive)."
---


# Switch

> Interrupteur on/off à effet immédiat.

## Aperçu
![Switch](/figma/switch.png)

## Anatomie
![Anatomie annotée : Switch](/figma/switch-anatomie.png)

1. Piste `switch/track-width` × `switch/track-height`, pastille `switch/thumb`.
2. Textes : Label (Body/Bold) et Description (Caption), masquables.

## En situation
Règles de réservation côté Pet sitter.

![En situation](/figma/switch-en-situation.png)

## Quand l'utiliser
- ✅ Activer un réglage (Visible dans les recherches, acceptation automatique, service proposé).
- ❌ Choix à valider par un bouton → [Checkbox](../checkbox/checkbox.md).

## À faire / À éviter
- ✅ **Un réglage immédiat.** Le changement s’applique tout de suite.

  ![À faire](/figma/switch-a-faire.png)

- ❌ **Un consentement à valider.** Accepter des conditions se fait avec une Checkbox et un bouton.

  ![À éviter](/figma/switch-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Activé` | VARIANT | Non · Oui | Non |
| `State` | VARIANT | Default · Focus · Disabled | Default |
| `Label` | TEXT | — | Label |
| `Description` | TEXT | — | Description |
| `Afficher description` | BOOLEAN | true · false | true |
| `Afficher textes` | BOOLEAN | true · false | true |

- Remplacer « Label » et « Description », ou masquer les textes.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Rôle switch, `aria-checked`.
- Piste de 24 px de haut : la zone cliquable doit inclure les textes.
