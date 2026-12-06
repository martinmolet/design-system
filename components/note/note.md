---
name: Note
type: component
level: atome
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-151"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-443"   # bloc Figma Specs
  componentKey: "f5d4af4a09f07ef3ac3227519c812f679c1c8813"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - icon/size-s
  - color/icon/brand
  - color/text/default
  - color/text/subtle
  - space/2xs
related: [Avatar, Card]
---

# Note

> Note moyenne : étoile, valeur et détail.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Note dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-5004&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ Afficher la note d'un pet sitter avec le nombre d'avis.

## Anatomie
1. Icône/Étoile `icon/size-s` `color/icon/brand`.
2. Valeur (Body/Bold), Détail (Caption).

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Valeur` | TEXT | — | 0,0 |
| `Détail` | TEXT | — | Détail |
| `Afficher détail` | BOOLEAN | true · false | true |

## Usage
- Remplacer « 0,0 » et « Détail » (ex. « (48 avis) »).
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Texte alternatif complet : « Note 4,9 sur 5, 48 avis ».

## Écarts constatés
Aucun.
