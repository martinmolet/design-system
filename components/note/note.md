---
name: Note
aliases: [avis, étoiles, notation, rating]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-151"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-443"   # bloc Figma Specs
  componentKey: "f5d4af4a09f07ef3ac3227519c812f679c1c8813"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/80c653"
code:
  path: ""
tokens:
  - icon/size-s
  - color/icon/brand
  - color/text/default
  - color/text/subtle
  - space/2xs
related: [Avatar, Card]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---


# Note

> Note moyenne : étoile, valeur et détail.

## Aperçu
![Note](/figma/note.png)

## Anatomie
![Anatomie annotée : Note](/figma/note-anatomie.png)

1. Icône/Étoile `icon/size-s` `color/icon/brand`.
2. Valeur (Body/Bold), Détail (Caption).

## En situation
Sous le nom d’un pet sitter.

![En situation](/figma/note-en-situation.png)

## Quand l'utiliser
- ✅ Afficher la note d'un pet sitter avec le nombre d'avis.

## À faire / À éviter
- ✅ **La note et le nombre d’avis.** Le nombre d’avis donne du poids à la note.

  ![À faire](/figma/note-a-faire.png)

- ❌ **Une note sans contexte.** Sans le nombre d’avis, un 5,0 peut venir d’un seul avis.

  ![À éviter](/figma/note-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Valeur` | TEXT | — | 0,0 |
| `Détail` | TEXT | — | Détail |
| `Afficher détail` | BOOLEAN | true · false | true |

- Remplacer « 0,0 » et « Détail » (ex. « (48 avis) »).
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Texte alternatif complet : « Note 4,9 sur 5, 48 avis ».
