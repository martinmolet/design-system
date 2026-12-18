---
name: Anneau
aliases: [donut, camembert, répartition, graphique circulaire]
type: component
level: molécule
status: stable
depuis: non publié
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=113-365"
  componentKey: "ebcc50ebc7e8a8c9a3b11ce3cc3556ee9fa1ce10"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/950e36"
code:
  path: ""
tokens:
  - color/data/series-1
  - color/data/series-2
  - color/data/series-3
  - color/data/series-1-subtle
  - color/text/default
  - color/text/subtle
  - anneau/size
  - icon/size-s
  - space/xs
  - space/l
  - layout/content/s
related: [Graphique en barres, Progression, Légende]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---

# Anneau

> Répartition d'un total en 4 parts au plus, avec sa légende.

## Aperçu
![Anneau](/figma/anneau.png)

## Anatomie
![Anatomie annotée : Anneau](/figma/anneau-anatomie.png)

1. **Visuel** : anneau de `anneau/size` (160 px), 4 segments au plus, rayon intérieur 72 %. Couleurs dans l'ordre : `color/data/series-1`, `series-2`, `series-3`, `series-1-subtle`.
2. **Centre** : `Total` (style `Heading/H3`) et `Libellé` (style `Caption`, `color/text/subtle`).
3. **Légende** : slot natif, instances de `_Anneau/Entrée` (repère `icon/size-s`, libellé `Body/Regular`, valeur `Body/Bold`), espacées de `space/xs`. Séparée du visuel par `space/l`.

## En situation
Revenus du mois par service (promenades, visites à domicile, gardes de nuit) dans le tableau de bord Pet sitter.

![En situation](/figma/anneau-en-situation.png)

## Quand l'utiliser
- ✅ Montrer comment un total se répartit, en 2 à 4 parts.
- ❌ Plus de 4 parts → [Graphique en barres](../graphique-barres/graphique-barres.md).
- ❌ Évolution dans le temps → [Graphique en barres](../graphique-barres/graphique-barres.md).
- ❌ Avancement vers un objectif → [Progression](../progression/progression.md).

## À faire / À éviter
- ✅ **Parts dans l'ordre décroissant**, la plus grande en série 1, en partant du haut dans le sens des aiguilles d'une montre.
- ✅ **Légende affichée, avec les valeurs.** C'est elle qui donne les chiffres.

  ![À faire](/figma/anneau-a-faire.png)

- ❌ **Masquer la légende** quand le centre n'explique pas à lui seul chaque part.

  ![À éviter](/figma/anneau-a-eviter.png)

- ❌ **Deux segments de la même couleur** : on ne sait plus lequel correspond à quelle entrée de légende.

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Total` | TEXT | — | « Valeur » |
| `Libellé` | TEXT | — | « Label » |
| `Afficher légende` | BOOLEAN | `true` · `false` | `true` |
| `Légende` | SLOT | instances de `_Anneau/Entrée` (recommandé) | 4 entrées |

### Sous-composant `_Anneau/Entrée`
| Propriété | Type | Valeurs | Défaut |
|---|---|---|---|
| `Série` | VARIANT | `1` · `2` · `3` · `1 atténuée` | `1` |
| `Label` | TEXT | — | « Label » |
| `Valeur` | TEXT | — | « Valeur » |

- **Régler les segments** : sélectionner `Segment 1` à `Segment 4` dans l'instance et ajuster leur arc (poignées d'arc de Figma). Chaque part vaut son pourcentage × 360°, le premier segment part du haut. Masquer les segments inutilisés.
- Une entrée de légende par segment affiché, de la même série.
- Valeurs par défaut neutres (« Valeur », « Label ») : **toujours les remplacer**.

## Accessibilité
- La légende écrit chaque valeur : la couleur ne porte pas seule l'information.
- En code : `role="img"` et un `aria-label` qui résume la répartition, ou un tableau des valeurs.

::: details Spécifications
### Tokens
| Élément | Token |
|---|---|
| Segments 1 à 4 | `color/data/series-1` · `series-2` · `series-3` · `series-1-subtle` |
| Diamètre | `anneau/size` |
| Total | `Heading/H3`, `color/text/default` |
| Libellé | `Caption`, `color/text/subtle` |
| Repère de légende | `icon/size-s` |
| Espace entre les entrées | `space/xs` |
| Espace visuel / légende | `space/l` |
| Largeur par défaut | `layout/content/s` |

### Règles pour la génération par IA
1. Pas plus de 4 parts ; au-delà, utiliser le Graphique en barres.
2. Calculer l'arc de chaque segment à partir des données, dans l'ordre décroissant.
3. Une entrée de légende par segment, avec sa valeur.
4. Remplacer « Valeur » et « Label » dans le centre et la légende.
:::
