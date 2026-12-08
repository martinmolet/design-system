---
title: Thèmes & modes
type: foundation
status: beta
tokens: tokens/manifest.json
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/7953e7"
---

# Thèmes & modes

Trois axes indépendants, chacun porté par une collection de variables Figma. Un écran = un mode de chaque axe, réglé sur l'instance de `Template/Page`.

| Axe | Collection Figma | Modes | Ce qui change |
|---|---|---|---|
| Univers | `Thème` | **Client** · **Pet sitter** | Couleur de marque et d'accent |
| Apparence | `Light & Dark Mode` | **Light** · **Dark** | Clair ou sombre |
| Support | `Responsive` | **Desktop** · **Mobile** | Espacements, hauteurs de contrôle, tailles de texte, grille |

## Une seule collection de couleurs à utiliser
Toutes les couleurs appliquées aux calques viennent de **`Thème`** (`color/bg/*`, `color/text/*`, `color/action/*`, `color/border/*`, `color/icon/*`, `color/feedback/*`, `color/data/*`). Un product designer, ou un LLM, ne pioche que là, avec les dimensions de `Responsive`. Les autres collections servent seulement à choisir les modes.

## Construction
`Primitives` → `Light & Dark Mode` → `Thème`.

<CollectionsDiagram />

| Collection | Contenu | Visible dans les sélecteurs |
|---|---|---|
| `Primitives` | Palettes brutes (`color/violet/*`, `color/mint/*`…) et valeurs numériques | Non (masquée, sans scope) |
| `Light & Dark Mode` | Chaque couleur d'usage en deux lignes, une par univers : `color/bg/brand/client`, puis `color/bg/brand/pet-sitter` juste dessous. Valeur Light et valeur Dark, vers les primitives. | Non (sans scope) |
| `Thème` | Les couleurs d'usage finales (`color/bg/brand`…) : le mode Client pointe vers la ligne `/client`, le mode Pet sitter vers la ligne `/pet-sitter`. | **Oui** : seule collection de couleurs utilisée |

Exemple : `color/action/primary` → mode Client : `color/action/primary/client` → Light : `color/violet/600` (`#6c4cf5`), Dark : `color/violet/400`. Mode Pet sitter : `color/action/primary/pet-sitter` → Light : `color/mint/700` (`#0d7556`).

`Light & Dark Mode` reste publiée, sans scope : ses variables ne s'appliquent pas aux calques, mais ses modes Light et Dark doivent rester réglables dans les fichiers des équipes.

## Règle
Les composants et les écrans n'utilisent que `Thème` (couleurs) et `Responsive` (dimensions). Jamais un token de `Light & Dark Mode`, ni une primitive.
