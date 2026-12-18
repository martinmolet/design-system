---
name: Légende
aliases: [légende, code couleur]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-38"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-958"   # bloc Figma Specs
  componentKey: "7babaae610b05ae333c7445d3ca28416162d184e"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/68b40f"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---


# Légende

> Pastille et libellé expliquant un code couleur.

## Aperçu
![Légende](/figma/legende.png)

## Anatomie
![Anatomie annotée : Légende](/figma/legende-anatomie.png)

1. Pastille `icon/size-s`, `radius/s`, couleurs identiques à _Calendar/Jour.
2. Label (Caption).

## En situation
Sous le calendrier des disponibilités.

![En situation](/figma/legende-en-situation.png)

## Quand l'utiliser
- ✅ Sous un [Calendar](../calendar/calendar.md), pour expliquer les états des jours.
- ❌ Statut d'un élément → [Badge](../badge/badge.md).

## À faire / À éviter
- ✅ **Une légende par état utilisé.** Sous le calendrier, dans le même ordre que les couleurs.

  ![À faire](/figma/legende-a-faire.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `État` | VARIANT | Sélectionné · Période · Aujourd’hui · Passé · Disponible · Réservé · Indisponible · Non renseigné | Sélectionné |
| `Label` | TEXT | — | Label |

- Une Légende par état utilisé dans le calendrier. Remplacer « Label ».
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Les états du calendrier doivent aussi être lisibles sans couleur (libellé, `aria-label`).
