---
name: Callout
aliases: [encart, alerte, message, info, astuce, bannière]
type: component
level: molécule
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-134"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-1065"   # bloc Figma Specs
  componentKey: "da2627e79595bbfe8d4ad815c2ea5aa8f5f41146"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/738c79"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Icônes colorées en `color/feedback/*` : pas de `color/icon/feedback-*`."
---


# Callout

> Encart de message ou d'astuce dans la page.

## Aperçu
![Callout](/figma/callout.png)

## Anatomie
![Anatomie annotée : Callout](/figma/callout-anatomie.png)

1. Fond `color/feedback/*-bg` ou `color/bg/subtle`, `radius/m`, padding `space/m`.
2. Icône `icon/size-m`, Titre (Body/Bold, masquable), Texte (Body/Regular).

## En situation
Dans le panneau latéral des demandes.

![En situation](/figma/callout-en-situation.png)

## Quand l'utiliser
- ✅ Astuce, information, confirmation ou alerte contextuelle.
- ❌ Étiquette courte → [Badge](../badge/badge.md).

## À faire / À éviter
- ✅ **Le ton correspond au message.** Info pour une astuce, Succès pour une confirmation, Erreur pour un problème.

  ![À faire](/figma/callout-a-faire.png)

- ❌ **Alarmer pour rien.** Une simple astuce en ton Erreur inquiète inutilement.

  ![À éviter](/figma/callout-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Ton` | VARIANT | Info · Succès · Attention · Erreur · Marque | Info |
| `Titre` | TEXT | — | Titre |
| `Afficher titre` | BOOLEAN | true · false | true |
| `Texte` | TEXT | — | Texte |
| `Icône` | INSTANCE_SWAP | — | [Placeholder](../icon/icon.md) |

- Largeur `layout/content/m` par défaut, ou remplissage.
- Remplacer « Titre », « Texte » et l'icône [Placeholder](../icon/icon.md).
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- Erreur ou Attention : `role="alert"` si le message apparaît dynamiquement.
