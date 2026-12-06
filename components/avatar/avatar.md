---
name: Avatar
type: component
level: atome
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=54-27"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-8"   # bloc Figma Specs
  componentKey: "44e09f7586bd3c5c7fc9a17d70431739faf04bf3"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - avatar/size-s
  - avatar/size-m
  - avatar/size-l
  - color/bg/accent
  - color/text/on-accent
  - icon/size-s
  - icon/size-m
  - icon/size-l
  - radius/full
related: [Header, Card]
---

# Avatar

> Représente une personne ou un animal par ses initiales ou une icône.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Avatar dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-246&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ Identifier un client, un pet sitter ou un animal (liste, carte, profil, message).
## Quand ne pas l'utiliser
- ❌ Illustrer un service ou une rubrique → [Pastille icône](../pastille-icone/pastille-icone.md).

## Anatomie
1. Cercle `color/bg/accent`, taille `avatar/size-s|m|l` (32, 48, 64).
2. Initiales (Caption, Label, Heading/H3 selon la taille) ou Icône/Utilisateur.

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Type` | VARIANT | Initiales · Icône | Initiales |
| `Size` | VARIANT | S · M · L | S |
| `Initiales` | TEXT | — | AB |

## Usage
- Remplacer « AB » par les vraies initiales (2 lettres).
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Si l'avatar est seul, fournir un texte alternatif (nom de la personne).

## Écarts constatés
1. Pas de variante photo : à ajouter quand des images seront disponibles.
2. Tailles 40, 56, 72 et 120 px des maquettes ramenées à 3 tailles (32, 48, 64).
