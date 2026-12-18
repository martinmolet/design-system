---
name: Field
aliases: [champ, input, saisie, formulaire, select, liste déroulante, textarea]
type: component
level: molécule
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=56-251"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-656"   # bloc Figma Specs
  componentKey: "a3c66655d095c28480c3587b218c257d6caa8214"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/14c8e3"
code:
  path: ""
tokens:
  - layout/content/s
  - control/height-m
  - color/bg/surface-raised
  - color/bg/subtle
  - color/border/default
  - color/border/focus
  - color/feedback/error
  - color/icon/subtle
  - color/icon/default
  - color/text/default
  - color/text/subtle
  - color/text/disabled
  - border/width-default
  - border/width-strong
  - icon/size-s
  - radius/m
  - space/2xs
  - space/xs
  - space/s
  - space/m
related: [Slider]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Compteur « 0 / 0 » non exposé en propriété (texte modifiable dans le calque)."
---


# Field

> Champ de formulaire : texte, liste déroulante ou zone de texte.

## Aperçu
![Field](/figma/field.png)

## Anatomie
![Anatomie annotée : Field](/figma/field-anatomie.png)

1. Label (style Label).
2. Champ : hauteur `control/height-m`, `radius/m`, padding `space/m`, icône gauche optionnelle, Valeur, chevron (Select).
3. Pied : Aide (Caption) et compteur (Zone de texte).

## En situation
Barre de recherche de l’accueil Client.

![En situation](/figma/field-en-situation.png)

## Quand l'utiliser
- ✅ Saisie dans un formulaire ou une barre de recherche (Service, Dates, Lieu, Présentation).
- ❌ Choix parmi peu d'options visibles → [Chip](../chip/chip.md) ou [Tabs](../tabs/tabs.md).

## À faire / À éviter
- ✅ **Une erreur qui explique.** Le message dit quoi corriger, pas seulement « erreur ».

  ![À faire](/figma/field-a-faire.png)

- ❌ **Une erreur vague.** « Champ invalide » ne dit pas quoi faire.

  ![À éviter](/figma/field-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Type` | VARIANT | Texte · Select · Zone de texte | Texte |
| `State` | VARIANT | Default · Focus · Error · Disabled | Default |
| `Label` | TEXT | — | Label |
| `Valeur` | TEXT | — | Valeur |
| `Aide` | TEXT | — | Aide |
| `Afficher aide` | BOOLEAN | true · false | true (masque tout le pied, aide et compteur, sans laisser d'espace) |
| `Icône gauche` | BOOLEAN | true · false | true |
| `Icône` | INSTANCE_SWAP | — | [Placeholder](../icon/icon.md) |

- Largeur `layout/content/s` par défaut ; passer en remplissage dans une colonne.
- Remplacer « Label », « Valeur », « Aide » et l'icône [Placeholder](../icon/icon.md) (ou désactiver `Icône gauche`).
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Label relié au champ (`for`/`id`).
- Error : message explicite dans l'aide, pas seulement la couleur.
