---
name: Footer
aliases: [pied de page]
type: component
level: organisme
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=50-43"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=50-709"   # bloc Figma Specs
  componentKey: "8cf2521215555863fb133611a1945be9363d8026"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/47e825"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Pas d'état Hover ni Focus sur `_Footer/Lien` (version simplifiée pour le cours). À ajouter pour respecter Rules/04."
  - "Icônes de réseaux : la bibliothèque Lucide n'a pas de logos de marques ; [Placeholder](../icon/icon.md) en attendant."
  - "Badges stores : à remplacer par les badges officiels d'Apple et de Google."
---


# Footer

> Pied de page de toutes les pages. **Un seul composant pour desktop et mobile**, sans variante : tout le contenu passe par des **slots natifs**.

## Aperçu
![Footer](/figma/footer.png)

Le même composant en desktop et en mobile : le mode Responsive de l'écran suffit, colonnes, liens et stores se réorganisent seuls.

![Footer en desktop et en mobile](/figma/footer-desktop-mobile.png)

## Anatomie
![Anatomie annotée : Footer](/figma/footer-anatomie.png)

1. **Colonnes** — slot, 4 `_Footer/Colonne` par défaut.
2. **Séparateur** — `color/border/subtle`, hauteur `border/width-default`.
3. **Bas** — `Texte légal` (Caption), slots `Liens légaux`, `Réseaux`, `Stores`.

## En situation
À compléter.

## Quand l'utiliser
- ✅ En bas de chaque écran, Client comme Pet sitter. Il est déjà dans [Template/Page](../../templates/page/page.md) : pas besoin de le poser à la main.

## À faire / À éviter
À compléter.

## Propriétés
| Propriété Figma | Type | Composant recommandé | Défaut |
|---|---|---|---|
| `Colonnes` | SLOT | `_Footer/Colonne` | 4 colonnes |
| `Liens légaux` | SLOT | `_Footer/Lien` | 3 liens |
| `Réseaux` | SLOT | `_Footer/Réseau` | 3 icônes |
| `Stores` | SLOT | `_Footer/Store` | 2 badges |
| `Texte légal` | TEXT | — | « Texte légal » |

### Utiliser les slots
1. Sélectionner le slot dans l'instance du Footer.
2. Ajouter un élément : le composant recommandé (*preferred instance*) est proposé en premier.
3. Retirer ou réordonner librement.
4. Remplacer tous les textes neutres (« Titre », « Label », « Texte légal ») et l'icône [Placeholder](../icon/icon.md).

### Utiliser les slots
1. Sélectionner le slot dans l'instance du Footer.
2. Ajouter un élément : le composant recommandé (*preferred instance*) est proposé en premier.
3. Retirer ou réordonner librement.
4. Remplacer tous les textes neutres (« Titre », « Label », « Texte légal ») et l'icône [Placeholder](../icon/icon.md).

### Sous-composants
| Composant | Propriétés | Usage |
|---|---|---|
| `_Footer/Colonne` | `Titre` (TEXT), `Liens` (SLOT, `_Footer/Lien` recommandé) | Colonne de liens, largeur `layout/content/s` |
| `_Footer/Lien` | `Label` (TEXT) | Lien texte, `Body/Regular`, `color/text/subtle` |
| `_Footer/Réseau` | `Icône` (INSTANCE_SWAP, [Placeholder](../icon/icon.md)) | Bouton icône, `control/touch-target` |
| `_Footer/Store` | `Label` (TEXT), `Icône` (INSTANCE_SWAP, Placeholder) | Emplacement de badge de store |

## Accessibilité
- Élément `<footer>` ; colonnes et liens légaux dans des `<nav>` avec libellé.
- `_Footer/Réseau` : libellé accessible obligatoire (nom du réseau).

::: details Spécifications
### Principe d'automatisation
| Ce qui change | Piloté par | Desktop | Mobile |
|---|---|---|---|
| Largeur | `layout/content/full` | 1440 | 375 |
| Marges latérales | `layout/margin` | 108 | 16 |
| Largeur d'une colonne | `layout/content/s` | 288 (4 par ligne) | 343 (empilées) |
| Disposition | auto-layout en retour à la ligne (wrap) | côte à côte | empilé |
| Espace flexible du bas | `device/desktop-only` | visible | masqué |

**Laisser le Footer en mode Auto** et changer le mode Responsive de la frame.
:::
