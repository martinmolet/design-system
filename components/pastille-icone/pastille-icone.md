---
name: Pastille icône
aliases: [pastille, icône colorée, illustration de service]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-144"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-385"   # bloc Figma Specs
  componentKey: "f2adfc682268db74f0fdd97940cb1ae8dcd71b81"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/67de72"
code:
  path: ""
tokens:
  - control/height-s
  - control/height-m
  - icon/size-s
  - icon/size-m
  - color/bg/subtle
  - color/bg/canvas
  - color/icon/brand
  - color/icon/default
  - radius/m
related: [Avatar, Card]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---


# Pastille icône

> Icône dans un carré coloré pour illustrer un service, une statistique ou une rubrique.

## Aperçu
![Pastille icône](/figma/pastille-icone.png)

## Anatomie
![Anatomie annotée : Pastille icône](/figma/pastille-icone-anatomie.png)

1. Carré `control/height-s` (M) ou `control/height-m` (L), `radius/m`.
2. Icône `icon/size-s` ou `icon/size-m`.

## En situation
Carte de service sur l’accueil Client.

![En situation](/figma/pastille-icone-en-situation.png)

## Quand l'utiliser
- ✅ En tête d'une [Card](../card/card.md) de service ou de statistique.
- ❌ Représenter une personne → [Avatar](../avatar/avatar.md).
- ❌ Bouton icône cliquable → [Button](../button/button.md).

## À faire / À éviter
- ✅ **Une icône qui illustre.** L’icône renforce le titre du service.

  ![À faire](/figma/pastille-icone-a-faire.png)

- ❌ **Laisser le Placeholder.** Le carré pointillé est une valeur par défaut à remplacer.

  ![À éviter](/figma/pastille-icone-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Ton` | VARIANT | Marque · Neutre | Marque |
| `Size` | VARIANT | M · L | M |
| `Icône` | INSTANCE_SWAP | — | [Placeholder](../icon/icon.md) |

- Remplacer l'icône [Placeholder](../icon/icon.md) via la propriété Icône.
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Décorative : `aria-hidden` si le texte voisin suffit.
