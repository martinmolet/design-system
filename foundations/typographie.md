---
title: Typographie
type: foundation
status: beta
tokens: tokens/styles/typography.json
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/737534"
---

# Typographie

## Familles
| Token | Police | Usage |
|---|---|---|
| `font/family/display` | Rubik | Titres |
| `font/family/body` | Nunito Sans | Texte courant, libellés |
| `font/family/mono` | IBM Plex Mono | Overline, code |

## Échelle
Chaque style de texte Figma, rendu avec ses valeurs desktop. D = Desktop, M = Mobile (taille / interligne en px).

<TypeScale />

::: details Valeurs en texte (agents IA, lecture sur GitHub)
| Style | Famille | Graisse | Taille D / M | Interligne D / M | Approche |
|---|---|---|---|---|---|
| `Display` | Rubik | Bold | 64 / 40 | 72 / 48 | -1 |
| `Heading/H1` | Rubik | Bold | 48 / 32 | 56 / 40 | -0.5 |
| `Heading/H2` | Rubik | Bold | 36 / 28 | 44 / 36 | 0 |
| `Heading/H3` | Rubik | SemiBold | 24 / 20 | 32 / 28 | 0 |
| `Body/Large` | Nunito Sans | Regular | 18 | 28 | 0 |
| `Body/Regular` | Nunito Sans | Regular | 16 | 24 | 0 |
| `Body/Bold` | Nunito Sans | Bold | 16 | 24 | 0 |
| `Label` | Nunito Sans | SemiBold | 14 | 20 | 0 |
| `Caption` | Nunito Sans | Regular | 14 / 12 | 20 / 16 | 0 |
| `Overline` | IBM Plex Mono | SemiBold | 14 / 12 | 20 / 16 | 2 |
| `Code` | IBM Plex Mono | Regular | 14 | 20 | 0 |

D = Desktop, M = Mobile (collection `Responsive`).
:::

## Tokens de taille et d'interligne
Tailles et interlignes des styles sont liés à ces variables `Responsive`.

<ResponsiveTokens prefix="font.size" />

<ResponsiveTokens prefix="font.line-height" visual="none" />

## À faire / À éviter
- ✅ Toujours appliquer un style de texte, jamais une taille libre.
- ❌ Utiliser Rubik pour du texte courant.
