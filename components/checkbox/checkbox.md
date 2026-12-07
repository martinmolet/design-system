---
name: Checkbox
type: component
level: atome
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-35"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-185"   # bloc Figma Specs
  componentKey: "beaf3de243402aae9f7e63ebe92bf9d05d095a56"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/929af8"
code:
  path: ""
tokens:
  - icon/size-m
  - icon/size-s
  - color/action/primary
  - color/action/disabled
  - color/bg/surface-raised
  - color/bg/subtle
  - color/border/strong
  - color/border/default
  - color/border/focus
  - color/icon/on-action
  - color/text/default
  - color/text/disabled
  - border/width-strong
  - radius/s
  - space/xs
related: [Switch]
---

# Checkbox

> Case à cocher avec libellé, pour des choix multiples indépendants.

## Aperçu
![Checkbox](/figma/checkbox.png)

## Quand l'utiliser
- ✅ Options d'un filtre, préférences d'un profil (Ce que j'accepte).
## Quand ne pas l'utiliser
- ❌ Réglage à effet immédiat → [Switch](../switch/switch.md).

## À faire / À éviter
- ✅ **Des options indépendantes.** Chaque case se coche indépendamment des autres.

  ![À faire](/figma/checkbox-a-faire.png)

- ❌ **Un réglage immédiat.** Pour activer quelque chose tout de suite, utiliser un Switch.

  ![À éviter](/figma/checkbox-a-eviter.png)

## En situation
Filtres de la recherche.

![En situation](/figma/checkbox-en-situation.png)

## Anatomie
![Anatomie annotée : Checkbox](/figma/checkbox-anatomie.png)

1. Case `icon/size-m`, `radius/s`, contour `border/width-strong`.
2. Coché : fond `color/action/primary` + Icône/Check.
3. Label (Body/Regular).

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Coché` | VARIANT | Non · Oui | Non |
| `State` | VARIANT | Default · Hover · Focus · Disabled | Default |
| `Label` | TEXT | — | Label |
| `Afficher label` | BOOLEAN | true · false | true |

## Usage
- Remplacer « Label ».
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Tout le libellé est cliquable.
- Focus : contour `color/border/focus`.

## Écarts constatés
1. Pas d'état indéterminé ni Error.
