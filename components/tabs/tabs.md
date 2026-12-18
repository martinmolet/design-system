---
name: Tabs
aliases: [onglets, sélecteur segmenté, segmented control]
type: component
level: molécule
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=56-269"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-763"   # bloc Figma Specs
  componentKey: "a952fb8eb7d8982964c3b70c62bde9796acd00b7"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/2317b2"
code:
  path: ""
tokens:
  - color/bg/subtle
  - color/bg/surface-raised
  - color/text/default
  - color/text/subtle
  - control/height-s
  - radius/full
  - space/3xs
  - space/2xs
  - space/m
related: [Chip]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Pas d'état Hover ni Focus sur _Tabs/Onglet."
---


# Tabs

> Onglets ou sélecteur segmenté, contenu par slot natif.

## Aperçu
![Tabs](/figma/tabs.png)

## Anatomie
![Anatomie annotée : Tabs](/figma/tabs-anatomie.png)

1. Conteneur `color/bg/subtle`, `radius/full`, padding `space/3xs`.
2. Slot Onglets : instances de _Tabs/Onglet.

## En situation
Filtrer les demandes côté Pet sitter.

![En situation](/figma/tabs-en-situation.png)

## Quand l'utiliser
- ✅ Filtrer une liste (En attente, Acceptées, Refusées) ou choisir un statut (Disponible, Indisponible).
- ❌ Filtres multiples → [Chip](../chip/chip.md).

## À faire / À éviter
- ✅ **Un seul onglet actif.** L’onglet actif indique la vue affichée.

  ![À faire](/figma/tabs-a-faire.png)

- ❌ **Trop d’onglets.** Au-delà de 4 ou 5 onglets, préférer des Chips ou une liste.

  ![À éviter](/figma/tabs-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Onglets` | SLOT | — | _Tabs/Onglet recommandé |

### Sous-composant `_Tabs/Onglet`
| Propriété | Type | Valeurs | Défaut |
|---|---|---|---|
| `State` | VARIANT | Default · Selected | Default |
| `Label` | TEXT | — | Label |

- Ajouter autant de _Tabs/Onglet que nécessaire dans le slot (composant recommandé).
- Un seul onglet en State=Selected. Remplacer « Label ».
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Rôles tablist / tab, `aria-selected`, flèches clavier.
