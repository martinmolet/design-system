---
name: Card
aliases: [carte, conteneur, bloc, tuile]
type: component
level: molécule
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-183"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-1208"   # bloc Figma Specs
  componentKey: "a6258363df945ba48d5ce41fd384a2a038816d7b"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/43fd44"
code:
  path: ""
tokens:
  - layout/content/s
  - color/bg/surface-raised
  - color/bg/subtle
  - color/border/subtle
  - border/width-default
  - radius/l
  - space/l
  - space/m
related: [Avatar, Badge, Note, Ligne de détail, Pastille icône]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---


# Card

> Conteneur générique, contenu libre par slot natif.

## Aperçu
![Card](/figma/card.png)

## Anatomie
![Anatomie annotée : Card](/figma/card-anatomie.png)

1. Fond `color/bg/surface-raised` (Élevée : Elevation/1, Contour : `color/border/subtle`) ou `color/bg/subtle` (Plate).
2. `radius/l`, padding `space/l`, espacement `space/m`.
3. Slot Contenu, vide par défaut.

## En situation
Extrait de l’écran d’accueil Client : une rangée de cartes en `layout/content/s`, 4 par ligne en desktop.

![En situation](/figma/card-en-situation.png)

## Quand l'utiliser
- ✅ Service, profil, statistique, demande, avis, panneau latéral.

## À faire / À éviter
- ✅ **Composer avec le DS.** Remplir le slot avec des composants du DS, et garder une largeur `layout/content/*` alignée sur la grille.

  ![À faire](/figma/card-a-faire.png)

- ❌ **Imbriquer des cartes.** Ne pas mettre une Card dans une Card : la hiérarchie devient illisible. Utiliser une Ligne de détail ou un séparateur.

  ![À éviter](/figma/card-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Style` | VARIANT | Élevée · Contour · Plate | Élevée |
| `Contenu` | SLOT | — | vide |

- Largeur `layout/content/s` par défaut : choisir une autre largeur `layout/content/*` ou le remplissage selon la grille.
- Remplir le slot avec des composants du DS en auto-layout.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Si toute la carte est cliquable, un seul lien principal dans la carte.
