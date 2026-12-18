---
name: Section header
aliases: [titre de section, en-tête de section]
type: component
level: molécule
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-142"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-1142"   # bloc Figma Specs
  componentKey: "0ba329d069ced3c80137da760b36170f6bd26efd"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/182d10"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---


# Section header

> Titre de section avec description et action optionnelles.

## Aperçu
![Section header](/figma/section-header.png)

## Anatomie
![Anatomie annotée : Section header](/figma/section-header-anatomie.png)

1. Titre (Heading/H2), Description (Body/Regular, masquable).
2. Slot Action : [Button](../button/button.md) recommandé (Ghost par défaut).

## En situation
Au-dessus de la rangée de cartes de l’accueil.

![En situation](/figma/section-header-en-situation.png)

## Quand l'utiliser
- ✅ En tête d'une section de page (Pet sitters recommandés + Tout voir).
- ❌ Titre de page → [Header](../header/header.md) (mobile) ou titre de page dans le contenu.

## À faire / À éviter
- ✅ **Une action discrète.** « Tout voir » en Ghost : l’action principale de l’écran reste ailleurs.

  ![À faire](/figma/section-header-a-faire.png)

- ❌ **Un Primary dans le titre.** Un Primary dans un titre de section entre en concurrence avec l’action principale.

  ![À éviter](/figma/section-header-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Titre` | TEXT | — | Titre |
| `Description` | TEXT | — | Description |
| `Afficher description` | BOOLEAN | true · false | true |
| `Action` | SLOT | — | [Button](../button/button.md) recommandé |

- Largeur `layout/content/fill`.
- Vider le slot Action s'il n'y a pas d'action. Remplacer « Titre » et « Description ».
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Titre en `h2` dans la hiérarchie de la page.
