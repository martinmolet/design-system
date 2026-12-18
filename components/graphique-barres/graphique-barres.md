---
name: Graphique en barres
aliases: [bar chart, histogramme, graphique, data viz, dataviz]
type: component
level: molécule
status: stable
depuis: non publié
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=113-322"
  componentKey: "18a39c9b5b790b306df9fb5b0d536856367860a4"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/10ac56"
code:
  path: ""
tokens:
  - color/data/series-1
  - color/data/series-1-subtle
  - color/text/default
  - color/text/subtle
  - space/2xs
  - space/s
  - radius/s
  - layout/content/m
related: [Anneau, Progression, Card]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---

# Graphique en barres

> Compare des valeurs dans le temps ou entre catégories. Une barre peut être mise en avant.

## Aperçu
![Graphique en barres](/figma/graphique-barres.png)

## Anatomie
![Anatomie annotée : Graphique en barres](/figma/graphique-barres-anatomie.png)

1. **Barres** : slot natif, instances de `_Graphique en barres/Barre`, espacées de `space/s` et alignées en bas.
2. **Valeur** au-dessus de chaque barre : style `Caption`, `color/text/subtle` ; style `Label`, `color/text/default` sur la barre mise en avant.
3. **Barre** : `color/data/series-1-subtle`, ou `color/data/series-1` si elle est mise en avant ; coins hauts `radius/s`.
4. **Libellé** sous chaque barre : style `Caption`.

## En situation
Revenus des six derniers mois dans une carte du tableau de bord Pet sitter, le mois en cours mis en avant.

![En situation](/figma/graphique-barres-en-situation.png)

## Quand l'utiliser
- ✅ Comparer plusieurs valeurs d'une même grandeur : revenus par mois, gardes par service.
- ✅ Faire ressortir une valeur (la période en cours, la plus haute).
- ❌ Répartition d'un total en parts → [Anneau](../anneau/anneau.md).
- ❌ Avancement vers un objectif → [Progression](../progression/progression.md).
- ❌ Une seule valeur → un chiffre clé dans une [Card](../card/card.md).

## À faire / À éviter
- ✅ **Une seule barre mise en avant** : la période en cours, ou la valeur à retenir.

  ![À faire](/figma/graphique-barres-a-faire.png)

- ✅ **La valeur écrite au-dessus de chaque barre.** La hauteur seule ne donne qu'un ordre de grandeur.
- ❌ **Plusieurs barres mises en avant.** Deux barres fortes, et l'œil ne sait plus où regarder.

  ![À éviter](/figma/graphique-barres-a-eviter.png)

- ❌ **Une couleur par barre.** Une même série garde la même couleur ; seule la mise en avant change.
- ❌ **Une barre redimensionnée à la main.** La hauteur passe par la propriété `Hauteur`, sinon les proportions deviennent fausses.

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Barres` | SLOT | instances de `_Graphique en barres/Barre` (recommandé) | 6 barres |

### Sous-composant `_Graphique en barres/Barre`
| Propriété | Type | Valeurs | Défaut |
|---|---|---|---|
| `State` | VARIANT | `Default` · `Mis en avant` | `Default` |
| `Hauteur` | VARIANT | `10 %` à `100 %`, par paliers de 10 | `10 %` |
| `Valeur` | TEXT | — | « Valeur » |
| `Libellé` | TEXT | — | « Label » |

- **Régler la hauteur** : valeur de la barre ÷ plus grande valeur du graphique, arrondie à la dizaine. La plus grande barre vaut `100 %`. Exemple : 486 € (le maximum) → `100 %` ; 312 € → 64 % → `60 %`.
- Ajouter, retirer ou réordonner les barres dans le slot ; chaque barre est en remplissage et elles se partagent la largeur.
- Largeur du graphique : `layout/content/m` par défaut, en remplissage dans une carte.
- Valeurs par défaut neutres (« Valeur », « Label ») : **toujours les remplacer**.

## Accessibilité
- Chaque barre porte sa valeur écrite : l'information ne passe pas par la hauteur ni par la couleur seules.
- La barre mise en avant se distingue aussi par le style de sa valeur et de son libellé (`Label`, `color/text/default`).
- En code : un titre pour le graphique, et une alternative lisible par les lecteurs d'écran (tableau des valeurs, ou `aria-label` sur chaque barre).

::: details Spécifications
### Tokens
| Élément | Token |
|---|---|
| Barre | `color/data/series-1-subtle` · mise en avant `color/data/series-1` |
| Coins hauts de la barre | `radius/s` |
| Valeur, Libellé | `color/text/subtle` · mise en avant `color/text/default` |
| Espace valeur / barre / libellé | `space/2xs` |
| Espace entre les barres | `space/s` |
| Largeur par défaut | `layout/content/m` |

### Hauteurs
La plus grande barre (`100 %`) mesure 120 px ; chaque palier vaut 12 px. Ce sont des proportions de données, pas des dimensions de mise en page : elles ne changent pas entre desktop et mobile.

### Règles pour la génération par IA
1. Partir des données : calculer la hauteur de chaque barre (valeur ÷ maximum, arrondie à 10 %) et l'appliquer par la propriété `Hauteur`.
2. Une seule barre en `Mis en avant`.
3. Remplacer « Valeur » et « Label » par les vraies valeurs et les vrais libellés.
4. Ne jamais redimensionner le calque « Barre » ni changer sa couleur.
:::
