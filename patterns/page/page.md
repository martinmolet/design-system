---
name: Template/Page
type: pattern
status: beta
depuis: 0.1.0
components: [Header, Footer]
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=51-310"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=51-796"   # bloc Figma Specs
  componentKey: "a32e6c556c777c94e180947ac5c5b29a614f699b"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/24a384"
---

# Template/Page

## Aperçu
![Template/Page](/figma/page.png)

## Problème résolu
Chaque nouvel écran repartait de zéro pour placer le [Header](../../components/header/header.md), le [Footer](../../components/footer/footer.md) et les marges.

## Solution
Un composant **Template/Page** (page Figma « PATTERNS ») : [Header](../../components/header/header.md) en haut, **slot natif « Contenu » vide** au milieu, [Footer](../../components/footer/footer.md) en bas. Un seul template pour desktop et mobile.

| Zone | Construction | Tokens |
|---|---|---|
| [Header](../../components/header/header.md) | instance **exposée** du [Header](../../components/header/header.md) | — |
| Contenu | slot natif, vide par défaut | marges `layout/margin`, padding vertical `space/section`, espacement `space/2xl` |
| [Footer](../../components/footer/footer.md) | instance **exposée** du [Footer](../../components/footer/footer.md) | — |
| Fond / largeur | — | `color/bg/canvas` / `layout/content/full` |
| Grille | style **`Grille/Colonnes`** | `layout/columns`, `layout/margin`, `layout/gutter` (12 col. desktop, 4 col. mobile) |

## Anatomie
![Anatomie annotée : Template/Page](/figma/page-anatomie.png)

## Utilisation
1. Poser une instance de `Template/Page` directement sur le canevas et la renommer avec le nom de l'écran. Pas de frame autour.
2. Régler ses modes sur l'instance : Responsive (Desktop ou Mobile), Sémantique, Espace.
3. Régler le [Header](../../components/header/header.md) et le [Footer](../../components/footer/footer.md) depuis le panneau du template (propriétés exposées).
4. Remplir le slot `Contenu` à la main avec des composants du DS.

## Composants utilisés
[Header](../../components/header/header.md), [Footer](../../components/footer/footer.md).

## À faire / À éviter
- ✅ Ne poser dans `Contenu` que des composants du DS ou des blocs en auto-layout.
- ✅ Pour la largeur d'un bloc, utiliser `layout/content/*` (ex. `layout/content/l` pour un formulaire sur 6 colonnes).
- ❌ Modifier les marges ou l'espacement du slot : ils suivent déjà la grille.
- ❌ Détacher le template.
