---
title: Espacement, rayons & bordures
type: foundation
status: beta
tokens: tokens/responsive/
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/19b958"
---

# Espacement, rayons & bordures

## Espacements (`space/*`, collection Responsive)
| Token | Desktop | Mobile |
|---|---|---|
| `space/3xs` | 2 | 2 |
| `space/2xs` | 4 | 4 |
| `space/xs` | 8 | 8 |
| `space/s` | 12 | 8 |
| `space/m` | 16 | 12 |
| `space/l` | 24 | 16 |
| `space/xl` | 32 | 24 |
| `space/2xl` | 48 | 32 |
| `space/3xl` | 64 | 40 |
| `space/section` | 96 | 48 |

## Rayons (`radius/*`)
`none` 0 · `s` 4 · `m` 8 · `l` 16 · `xl` 28 (24 mobile) · `full` 999

## Bordures (`border/*`)
`width-default` 1 · `width-strong` 2 · `width-heavy` 3

## Contrôles
| Token | Desktop | Mobile |
|---|---|---|
| `control/height-s` | 36 | 40 |
| `control/height-m` | 44 | 48 |
| `control/height-l` | 56 | 56 |
| `control/touch-target` | 40 | 44 |

## À faire / À éviter
- ✅ Utiliser les tokens en t-shirt (`space/m`) : ils s'adaptent au mobile.
- ❌ Utiliser les primitifs `space/16` dans un composant.
