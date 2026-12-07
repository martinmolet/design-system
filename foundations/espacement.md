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

## Espacements · `space/*`
Collection `Responsive`. Les valeurs en couleur changent en mobile.

<ResponsiveTokens prefix="space" />

## Rayons · `radius/*`

<ResponsiveTokens prefix="radius" visual="radius" />

## Bordures · `border/*`

<ResponsiveTokens prefix="border" visual="border" />

## Contrôles · `control/*`
Hauteurs des boutons, champs et chips, et taille minimale d'une zone cliquable.

<ResponsiveTokens prefix="control" visual="box" />

## Tailles propres à un composant
<ResponsiveTokens prefix="avatar" visual="square" />

<ResponsiveTokens prefix="switch" visual="none" />

## À faire / À éviter
- ✅ Utiliser les tokens en t-shirt (`space/m`) : ils s'adaptent au mobile.
- ❌ Utiliser les primitifs `space/16` dans un composant.
