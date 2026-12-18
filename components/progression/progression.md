---
name: Progression
aliases: [jauge, barre de progression, objectif, avancement, progress]
type: component
level: atome
status: stable
depuis: non publié
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=113-560"
  componentKey: "9e1a01ec989c87d1bd9e479f6a8bb20a45776cbc"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/8707da"
code:
  path: ""
tokens:
  - color/data/series-1
  - color/data/track
  - color/text/default
  - color/text/subtle
  - progression/height
  - progression/gauge-size
  - radius/full
  - space/xs
  - layout/content/s
related: [Graphique en barres, Anneau]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---

# Progression

> Avancement vers un objectif, en ligne ou en demi-cercle.

## Aperçu
![Progression](/figma/progression.png)

## Anatomie
![Anatomie annotée : Progression](/figma/progression-anatomie.png)

**Linéaire**
1. **En-tête** : `Label` (style `Body/Regular`) et `Valeur` (style `Body/Bold`), espacés de `space/xs`.
2. **Piste** : hauteur `progression/height` (8 px), `radius/full`, `color/data/track`.
3. **Remplissage** : `color/data/series-1`, largeur selon l'avancement.

**Demi-cercle**
4. **Visuel** : largeur `progression/gauge-size` (200 px) ; piste `color/data/track` et progression `color/data/series-1`, rayon intérieur 80 %.
5. **Centre** : `Valeur` (style `Heading/H3`) et `Label` (style `Caption`, `color/text/subtle`).

## En situation
Objectif de revenus du mois dans le tableau de bord Pet sitter : 75 %, soit 486 € sur 650 €.

![En situation](/figma/progression-en-situation.png)

## Quand l'utiliser
- ✅ Avancement vers un objectif chiffré : objectif de revenus, profil complété.
- ✅ `Demi-cercle` pour l'indicateur principal d'une carte ; `Linéaire` dans une liste ou pour plusieurs objectifs côte à côte.
- ❌ Comparer plusieurs valeurs → [Graphique en barres](../graphique-barres/graphique-barres.md).
- ❌ Répartition d'un total → [Anneau](../anneau/anneau.md).

## À faire / À éviter
- ✅ **La valeur écrite** : « 75 % », ou « 486 € sur 650 € » dans `Label`.

  ![À faire](/figma/progression-a-faire.png)

- ❌ **Changer la couleur du remplissage** selon le résultat : elle suit `color/data/series-1` ; un message d'état passe par un [Callout](../callout/callout.md).

  ![À éviter](/figma/progression-a-eviter.png)


## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Forme` | VARIANT | `Linéaire` · `Demi-cercle` | `Linéaire` |
| `Avancement` | VARIANT | `0 %` à `100 %`, par paliers de 10 | `60 %` |
| `Label` | TEXT | — | « Label » |
| `Valeur` | TEXT | — | « Valeur » |

- `Avancement` : le pourcentage réel arrondi à la dizaine ; la valeur exacte s'écrit dans `Valeur`.
- Largeur de la forme Linéaire : `layout/content/s` par défaut, en remplissage dans une carte.
- Valeurs par défaut neutres (« Valeur », « Label ») : **toujours les remplacer**.

## Accessibilité
- La valeur est écrite : l'avancement ne passe pas par la longueur seule.
- En code : `<progress>` ou `role="progressbar"` avec `aria-valuenow`, `aria-valuemin`, `aria-valuemax` et un libellé.

::: details Spécifications
### Tokens
| Élément | Token |
|---|---|
| Piste | `color/data/track` |
| Remplissage, arc de progression | `color/data/series-1` |
| Épaisseur (Linéaire) | `progression/height` |
| Largeur (Demi-cercle) | `progression/gauge-size` |
| Arrondi (Linéaire) | `radius/full` |
| Espace en-tête / piste | `space/xs` |
| Largeur par défaut (Linéaire) | `layout/content/s` |

### Règles pour la génération par IA
1. Choisir `Avancement` = pourcentage réel arrondi à la dizaine ; écrire la valeur exacte dans `Valeur`.
2. Ne pas redimensionner le remplissage ni changer sa couleur.
3. Remplacer « Valeur » et « Label ».
:::
