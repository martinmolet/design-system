---
name: Footer
type: component
level: organisme
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=50-43"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=50-709"   # bloc Figma Specs
  componentKey: "8cf2521215555863fb133611a1945be9363d8026"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - layout/content/full
  - layout/content/s
  - layout/margin
  - layout/gutter
  - device/desktop-only
  - space/2xl
  - space/xl
  - space/l
  - space/m
  - space/xs
  - color/bg/surface
  - color/border/subtle
  - color/border/default
  - color/text/default
  - color/text/subtle
  - color/icon/default
  - border/width-default
  - radius/s
  - radius/full
  - control/touch-target
  - icon/size-m
related: [Header, Icon]
---

# Footer

> Pied de page de toutes les pages. **Un seul composant pour desktop et mobile**, sans variante : tout le contenu passe par des **slots natifs**.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Footer dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=64-1488&embed-host=truffe-ds" allowfullscreen></iframe>

## Principe d'automatisation
| Ce qui change | Piloté par | Desktop | Mobile |
|---|---|---|---|
| Largeur | `layout/content/full` | 1440 | 375 |
| Marges latérales | `layout/margin` | 108 | 16 |
| Largeur d'une colonne | `layout/content/s` | 288 (4 par ligne) | 343 (empilées) |
| Disposition | auto-layout en retour à la ligne (wrap) | côte à côte | empilé |
| Espace flexible du bas | `device/desktop-only` | visible | masqué |

**Laisser le Footer en mode Auto** et changer le mode Responsive de la frame.

## Anatomie
1. **Colonnes** — slot, 4 `_Footer/Colonne` par défaut.
2. **Séparateur** — `color/border/subtle`, hauteur `border/width-default`.
3. **Bas** — `Texte légal` (Caption), slots `Liens légaux`, `Réseaux`, `Stores`.

## Propriétés
| Propriété Figma | Type | Composant recommandé | Défaut |
|---|---|---|---|
| `Colonnes` | SLOT | `_Footer/Colonne` | 4 colonnes |
| `Liens légaux` | SLOT | `_Footer/Lien` | 3 liens |
| `Réseaux` | SLOT | `_Footer/Réseau` | 3 icônes |
| `Stores` | SLOT | `_Footer/Store` | 2 badges |
| `Texte légal` | TEXT | — | « Texte légal » |

## Utiliser les slots
1. Sélectionner le slot dans l'instance du Footer.
2. Ajouter un élément : le composant recommandé (*preferred instance*) est proposé en premier.
3. Retirer ou réordonner librement.
4. Remplacer tous les textes neutres (« Titre », « Label », « Texte légal ») et l'icône [Placeholder](../icon/icon.md).

## Sous-composants
| Composant | Propriétés | Usage |
|---|---|---|
| `_Footer/Colonne` | `Titre` (TEXT), `Liens` (SLOT, `_Footer/Lien` recommandé) | Colonne de liens, largeur `layout/content/s` |
| `_Footer/Lien` | `Label` (TEXT) | Lien texte, `Body/Regular`, `color/text/subtle` |
| `_Footer/Réseau` | `Icône` (INSTANCE_SWAP, [Placeholder](../icon/icon.md)) | Bouton icône, `control/touch-target` |
| `_Footer/Store` | `Label` (TEXT), `Icône` (INSTANCE_SWAP, Placeholder) | Emplacement de badge de store |

## Accessibilité
- Élément `<footer>` ; colonnes et liens légaux dans des `<nav>` avec libellé.
- `_Footer/Réseau` : libellé accessible obligatoire (nom du réseau).

## Écarts constatés
1. **Pas d'état Hover ni Focus** sur `_Footer/Lien` (version simplifiée pour le cours). À ajouter pour respecter Rules/04.
2. **Icônes de réseaux** : la bibliothèque Lucide n'a pas de logos de marques ; [Placeholder](../icon/icon.md) en attendant.
3. **Badges stores** : à remplacer par les badges officiels d'Apple et de Google.
