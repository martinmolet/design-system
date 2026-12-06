---
name: Callout
type: component
level: molécule
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-134"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-1065"   # bloc Figma Specs
  componentKey: "da2627e79595bbfe8d4ad815c2ea5aa8f5f41146"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - layout/content/m
  - color/feedback/*
  - color/feedback/*-bg
  - color/bg/subtle
  - color/icon/brand
  - color/text/default
  - color/text/subtle
  - icon/size-m
  - radius/m
  - space/3xs
  - space/s
  - space/m
related: [Badge]
---

# Callout

> Encart de message ou d'astuce dans la page.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Callout dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-1825&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ Astuce, information, confirmation ou alerte contextuelle.
## Quand ne pas l'utiliser
- ❌ Étiquette courte → [Badge](../badge/badge.md).

## Anatomie
1. Fond `color/feedback/*-bg` ou `color/bg/subtle`, `radius/m`, padding `space/m`.
2. Icône `icon/size-m`, Titre (Body/Bold, masquable), Texte (Body/Regular).

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Ton` | VARIANT | Info · Succès · Attention · Erreur · Marque | Info |
| `Titre` | TEXT | — | Titre |
| `Afficher titre` | BOOLEAN | true · false | true |
| `Texte` | TEXT | — | Texte |
| `Icône` | INSTANCE_SWAP | — | [Placeholder](../icon/icon.md) |

## Usage
- Largeur `layout/content/m` par défaut, ou remplissage.
- Remplacer « Titre », « Texte » et l'icône [Placeholder](../icon/icon.md).
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Erreur ou Attention : `role="alert"` si le message apparaît dynamiquement.

## Écarts constatés
1. Icônes colorées en `color/feedback/*` : pas de `color/icon/feedback-*`.
