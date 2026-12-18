---
name: Breadcrumb
aliases: [fil d'Ariane, chemin, arborescence]
type: component
level: molécule
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=56-288"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=58-836"   # bloc Figma Specs
  componentKey: "80e01361c42a16405e984c5922b3c4cdd555cb9c"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/92ddc1"
code:
  path: ""
tokens:
  - color/text/link
  - color/text/default
  - color/icon/subtle
  - icon/size-s
  - space/2xs
related: [Header]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---


# Breadcrumb

> Fil d'Ariane : situe la page dans l'arborescence.

## Aperçu
![Breadcrumb](/figma/breadcrumb.png)

## Anatomie
![Anatomie annotée : Breadcrumb](/figma/breadcrumb-anatomie.png)

1. Slot Niveaux : instances de _Breadcrumb/Niveau (Caption, séparateur Icône/Chevron droite).

## En situation
En haut d’une fiche de détail, au-dessus du titre.

![En situation](/figma/breadcrumb-en-situation.png)

## Quand l'utiliser
- ✅ Pages de détail (fiche pet sitter depuis la recherche).
- ❌ Navigation principale → [Header](../header/header.md).

## À faire / À éviter
- ✅ **Plusieurs niveaux.** Le dernier niveau est la page courante, non cliquable.

  ![À faire](/figma/breadcrumb-a-faire.png)

- ❌ **Un seul niveau.** Avec un seul niveau, le fil d’Ariane n’apporte rien : le retirer.

  ![À éviter](/figma/breadcrumb-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Niveaux` | SLOT | — | _Breadcrumb/Niveau recommandé |

### Sous-composant `_Breadcrumb/Niveau`
| Propriété | Type | Valeurs | Défaut |
|---|---|---|---|
| `State` | VARIANT | Lien · Courant | Lien |
| `Label` | TEXT | — | Label |

- Ajouter les niveaux dans le slot ; le dernier en State=Courant. Remplacer « Label ».
- Valeurs par défaut neutres (« Label », « Titre », [Placeholder](../icon/icon.md)…) : **toujours les remplacer**.

## Accessibilité
- `nav` avec `aria-label="Fil d'Ariane"`, dernier niveau `aria-current="page"`.
