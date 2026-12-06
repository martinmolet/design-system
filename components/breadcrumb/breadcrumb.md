---
name: Breadcrumb
type: component
level: molécule
status: beta
version: 0.1.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=56-288"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-836"   # bloc Figma Specs
  componentKey: "80e01361c42a16405e984c5922b3c4cdd555cb9c"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - color/text/link
  - color/text/default
  - color/icon/subtle
  - icon/size-s
  - space/2xs
related: [Header]
---

# Breadcrumb

> Fil d'Ariane : situe la page dans l'arborescence.


## Aperçu
Instances réelles du composant dans les 8 combinaisons de modes, en direct depuis Figma.

<iframe class="figma-embed" title="Breadcrumb dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=63-428&embed-host=truffe-ds" allowfullscreen></iframe>

## Quand l'utiliser
- ✅ Pages de détail (fiche pet sitter depuis la recherche).
## Quand ne pas l'utiliser
- ❌ Navigation principale → [Header](../header/header.md).

## Anatomie
1. Slot Niveaux : instances de _Breadcrumb/Niveau (Caption, séparateur Icône/Chevron droite).

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Niveaux` | SLOT | — | _Breadcrumb/Niveau recommandé |

### Sous-composant `_Breadcrumb/Niveau`
| Propriété | Type | Valeurs | Défaut |
|---|---|---|---|
| `State` | VARIANT | Lien · Courant | Lien |
| `Label` | TEXT | — | Label |

## Usage
- Ajouter les niveaux dans le slot ; le dernier en State=Courant. Remplacer « Label ».
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- `nav` avec `aria-label="Fil d'Ariane"`, dernier niveau `aria-current="page"`.

## Écarts constatés
Aucun.
