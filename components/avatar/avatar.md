---
name: Avatar
aliases: [photo de profil, initiales, portrait]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=54-27"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-8"   # bloc Figma Specs
  componentKey: "44e09f7586bd3c5c7fc9a17d70431739faf04bf3"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/98f509"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Pas de variante photo : à ajouter quand des images seront disponibles."
  - "Tailles 40, 56, 72 et 120 px des maquettes ramenées à 3 tailles (32, 48, 64)."
---


# Avatar

> Représente une personne ou un animal par ses initiales ou une icône.

## Aperçu
![Avatar](/figma/avatar.png)

## Anatomie
![Anatomie annotée : Avatar](/figma/avatar-anatomie.png)

1. Cercle `color/bg/accent`, taille `avatar/size-s|m|l` (32, 48, 64).
2. Initiales (Caption, Label, Heading/H3 selon la taille) ou Icône/Utilisateur.

## En situation
Identité d’un pet sitter dans une carte.

![En situation](/figma/avatar-en-situation.png)

## Quand l'utiliser
- ✅ Identifier un client, un pet sitter ou un animal (liste, carte, profil, message).
- ❌ Illustrer un service ou une rubrique → [Pastille icône](../pastille-icone/pastille-icone.md).

## À faire / À éviter
- ✅ **Deux initiales.** Prénom et nom, en majuscules, 2 lettres maximum.

  ![À faire](/figma/avatar-a-faire.png)

- ❌ **Trop de lettres.** Au-delà de 2 lettres, le texte déborde et devient illisible.

  ![À éviter](/figma/avatar-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Type` | VARIANT | Initiales · Icône | Initiales |
| `Size` | VARIANT | S · M · L | S |
| `Initiales` | TEXT | — | AB |

- Remplacer « AB » par les vraies initiales (2 lettres).
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Si l'avatar est seul, fournir un texte alternatif (nom de la personne).
