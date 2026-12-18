---
name: Badge
aliases: [statut, étiquette, tag, compteur]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=54-125"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-65"   # bloc Figma Specs
  componentKey: "f2e852d9cf96773547cf55398f19d0fec4523c8b"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/666bf5"
code:
  path: ""
tokens:
  - color/bg/subtle
  - color/bg/highlight
  - color/feedback/*
  - color/feedback/*-bg
  - color/text/default
  - color/text/on-accent
  - icon/size-s
  - radius/full
  - space/2xs
  - space/xs
related: [Chip, Callout]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Icônes des tons feedback colorées en `color/feedback/*` : pas de `color/icon/feedback-*` (Rules/01)."
---


# Badge

> Étiquette non cliquable : statut, caractéristique ou compteur.

## Aperçu
![Badge](/figma/badge.png)

## Anatomie
![Anatomie annotée : Badge](/figma/badge-anatomie.png)

1. Pilule `radius/full`, padding `space/xs` / `space/2xs`.
2. Icône optionnelle (`Icône gauche`), Label (style Label).

## En situation
Statut d’une réservation dans une carte.

![En situation](/figma/badge-en-situation.png)

## Quand l'utiliser
- ✅ Afficher un statut (Confirmée, Expire demain) ou une caractéristique (Vérifiée, Jardin clos).
- ❌ Filtre cliquable → [Chip](../chip/chip.md).
- ❌ Message long → [Callout](../callout/callout.md).

## À faire / À éviter
- ✅ **Un statut court et explicite.** Le libellé suffit à comprendre le statut, la couleur le renforce.

  ![À faire](/figma/badge-a-faire.png)

- ❌ **Un badge comme bouton.** Un Badge n’est pas cliquable. Pour une action, utiliser un Button ; pour un filtre, un Chip.

  ![À éviter](/figma/badge-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Ton` | VARIANT | Neutre · Marque · Succès · Attention · Erreur · Info | Neutre |
| `Label` | TEXT | — | Label |
| `Icône gauche` | BOOLEAN | true · false | false |
| `Icône` | INSTANCE_SWAP | — | [Placeholder](../icon/icon.md) |

- Choisir le Ton selon le sens : Succès, Attention, Erreur, Info, Marque, Neutre.
- Remplacer « Label » et, si l'icône est affichée, le [Placeholder](../icon/icon.md).
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Le ton ne doit pas être la seule information : le libellé doit être explicite.
