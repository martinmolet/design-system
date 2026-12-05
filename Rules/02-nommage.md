# Nommage

Un même élément porte le même nom partout. Figma fait foi.

| Élément | Figma | Code (CSS) | Code (JS / DTCG) |
|---|---|---|---|
| Token | `color/text/default` | `var(--color-text-default)` | `color.text.default` |
| Token responsive | `font/size/body` | `var(--font-size-body)` | `font.size.body` |
| Style de texte | `Heading/H2` | classe ou mixin `heading-h2` | `typography.Heading.H2` |
| Composant | `Button` | `<Button />` | — |
| Variante | `Type=Primary, Size=M` | `variant="primary" size="m"` | — |
| Icône | `Icône/Chevron droite` | `<Icon name="chevron-droite" />` | — |

- Tokens : `catégorie/rôle/variante` en kebab-case anglais (`color/action/primary-hover`).
- Propriétés de composant Figma : PascalCase anglais (`Type`, `Size`, `State`) ; libellés UI en français (`Icône gauche`).
- La variable CSS d'un token est donnée par `$extensions["com.figma"].codeSyntax`.
