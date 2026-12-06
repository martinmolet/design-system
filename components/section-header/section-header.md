---
name: Section header
type: component
level: molécule
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-142"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-1142"   # bloc Figma Specs
  componentKey: "0ba329d069ced3c80137da760b36170f6bd26efd"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - layout/content/fill
  - color/text/default
  - color/text/subtle
  - space/l
  - space/2xs
  - space/xs
related: [Button]
---

# Section header

> Titre de section avec description et action optionnelles.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Section header dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-5623&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ En tête d'une section de page (Pet sitters recommandés + Tout voir).
## Quand ne pas l'utiliser
- ❌ Titre de page → [Header](../header/header.md) (mobile) ou titre de page dans le contenu.

## Anatomie
1. Titre (Heading/H2), Description (Body/Regular, masquable).
2. Slot Action : [Button](../button/button.md) recommandé (Ghost par défaut).

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Titre` | TEXT | — | Titre |
| `Description` | TEXT | — | Description |
| `Afficher description` | BOOLEAN | true · false | true |
| `Action` | SLOT | — | [Button](../button/button.md) recommandé |

## Usage
- Largeur `layout/content/fill`.
- Vider le slot Action s'il n'y a pas d'action. Remplacer « Titre » et « Description ».
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Titre en `h2` dans la hiérarchie de la page.

## Écarts constatés
Aucun.
