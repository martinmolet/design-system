---
name: Calendar
aliases: [calendrier, dates, disponibilités, date picker]
type: component
level: organisme
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-210"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-1293"   # bloc Figma Specs
  componentKey: "c99240732f726c9c77465e9cd249487ae88c860c"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/0692f1"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Boutons Précédent / Suivant non basés sur [Button](../button/button.md) (pas de variante icône seule)."
  - "Nombre de semaines fixe (5)."
---


# Calendar

> Calendrier mensuel avec états de jours.

## Aperçu
![Calendar](/figma/calendar.png)

## Anatomie
![Anatomie annotée : Calendar](/figma/calendar-anatomie.png)

1. En-tête : Mois (Heading/H3), boutons Précédent / Suivant (`control/height-s`).
2. Jours de la semaine (Caption).
3. 5 semaines de _Calendar/Jour (`control/height-m`, `radius/m`).

## En situation
Gestion des disponibilités côté Pet sitter.

![En situation](/figma/calendar-en-situation.png)

## Quand l'utiliser
- ✅ Choisir des jours (client) ou gérer ses disponibilités (pet sitter).
- ❌ Simple date → [Field](../field/field.md).

## À faire / À éviter
- ✅ **Toujours avec une légende.** Chaque état utilisé est expliqué par une Légende.

  ![À faire](/figma/calendar-a-faire.png)

- ❌ **Des couleurs sans explication.** Sans légende, l’utilisateur doit deviner le sens des couleurs.

  ![À éviter](/figma/calendar-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Mois` | TEXT | — | Mois |

### Sous-composant `_Calendar/Jour`
| Propriété | Type | Valeurs | Défaut |
|---|---|---|---|
| `État` | VARIANT | Default · Aujourd’hui · Sélectionné · Période · Passé · Disponible · Réservé · Indisponible · Non renseigné · Hors mois | Default |
| `Jour` | TEXT | — | 1 |

- Changer l'État et le numéro de chaque jour (Sélectionné, Période, Disponible…). Remplacer « Mois ».
- Associer une [Légende](../legende/legende.md) par état utilisé.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Grille `role="grid"`, navigation clavier, état de chaque jour annoncé (pas seulement la couleur).
