---
name: Card
type: component
level: molécule
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-183"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-1208"   # bloc Figma Specs
  componentKey: "a6258363df945ba48d5ce41fd384a2a038816d7b"
zeroheight:
  page: ""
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
---

# Card

> Conteneur générique, contenu libre par slot natif.

## Aperçu
Les 3 styles dans les 8 combinaisons de modes (Clair / Sombre × Client / Pet sitter × Desktop / Mobile). Visuels issus du fichier Figma [VisuelsLib](https://www.figma.com/design/QERs82hmX20XmHnvA3FxeP/VisuelsLib?node-id=4-345), mis à jour à chaque publication du site.

![Card dans tous les modes](/figma/card.png)

## Quand l'utiliser
- ✅ Service, profil, statistique, demande, avis, panneau latéral.

## Anatomie
![Anatomie annotée de la Card](/figma/card-anatomie.png)

1. Fond `color/bg/surface-raised` (Élevée : Elevation/1, Contour : `color/border/subtle`) ou `color/bg/subtle` (Plate).
2. `radius/l`, padding `space/l`, espacement `space/m`.
3. Slot Contenu, vide par défaut.

## À faire / À éviter
![À faire et à éviter avec la Card](/figma/card-a-faire.png)

## En situation
![Card en situation sur l'accueil Client](/figma/card-en-situation.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Style` | VARIANT | Élevée · Contour · Plate | Élevée |
| `Contenu` | SLOT | — | vide |

## Usage
- Largeur `layout/content/s` par défaut : choisir une autre largeur `layout/content/*` ou le remplissage selon la grille.
- Remplir le slot avec des composants du DS en auto-layout.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Si toute la carte est cliquable, un seul lien principal dans la carte.

## Écarts constatés
Aucun.
