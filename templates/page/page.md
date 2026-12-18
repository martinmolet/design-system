---
name: Template/Page
aliases: [template, gabarit, page, écran, layout]
type: template
status: beta
depuis: 0.1.0
version: "1.1"
historique: []
components: [Header, Footer]
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=51-310"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=51-796"   # bloc Figma Specs
  componentKey: "a32e6c556c777c94e180947ac5c5b29a614f699b"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/24a384"
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---

# Template/Page

> Le point de départ de tout écran : [Header](../../components/header/header.md) en haut, slot natif « Contenu » vide au milieu, [Footer](../../components/footer/footer.md) en bas. Un seul template pour desktop et mobile, pour ne plus replacer Header, Footer et marges à chaque écran.

## Aperçu
![Template/Page](/figma/page.png)

Un seul template pour les deux formats : le mode Responsive est réglé sur l'instance, et tout ce qu'elle contient suit.

![Template/Page en desktop et en mobile](/figma/page-desktop-mobile.png)

## Anatomie
![Anatomie annotée : Template/Page](/figma/page-anatomie.png)

| Zone | Construction | Tokens |
|---|---|---|
| [Header](../../components/header/header.md) | instance **exposée** du [Header](../../components/header/header.md) | — |
| Contenu | slot natif, vide par défaut | marges `layout/margin`, padding vertical `space/section`, espacement `space/2xl` |
| [Footer](../../components/footer/footer.md) | instance **exposée** du [Footer](../../components/footer/footer.md) | — |
| Fond / largeur | — | `color/bg/canvas` / `layout/content/full` |
| Grille | style **`Grille/Colonnes`** | `layout/columns`, `layout/margin`, `layout/gutter` (12 col. desktop, 4 col. mobile) |

## En situation
À compléter.

## Quand l'utiliser
- ✅ Pour chaque nouvel écran, Client comme Pet sitter : l'instance du template est l'écran.

## À faire / À éviter
- ✅ Ne poser dans `Contenu` que des composants du DS ou des blocs en auto-layout.
- ✅ Pour la largeur d'un bloc, utiliser `layout/content/*` (ex. `layout/content/l` pour un formulaire sur 6 colonnes).
- ❌ Modifier les marges ou l'espacement du slot : ils suivent déjà la grille.
- ❌ Détacher le template.

## Propriétés
| Propriété | Type | Défaut |
|---|---|---|
| `Contenu` | SLOT | vide |
| Propriétés du Header et du Footer | exposées | celles des composants |

### Utilisation
1. Poser une instance de `Template/Page` directement sur le canevas et la renommer avec le nom de l'écran. Pas de frame autour.
2. Régler ses modes sur l'instance : Responsive (Desktop ou Mobile), Light & Dark Mode, Thème.
3. Régler le [Header](../../components/header/header.md) et le [Footer](../../components/footer/footer.md) depuis le panneau du template (propriétés exposées).
4. Remplir le slot `Contenu` à la main avec des composants du DS.

## Accessibilité
À compléter.

::: details Spécifications
### Composants utilisés
[Header](../../components/header/header.md), [Footer](../../components/footer/footer.md).
:::
