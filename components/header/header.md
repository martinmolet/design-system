---
name: Header
type: component
level: organisme
status: beta
version: 0.2.0
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=42-93"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=43-38"   # bloc Figma Specs
  componentKey: "4612919b52c47e35045562114a29dde285ed3a95"
zeroheight:
  page: ""
code:
  path: ""
tokens:
  - layout/content/full
  - layout/margin
  - device/desktop-only
  - device/mobile-only
  - space/m
  - space/l
  - space/xs
  - space/2xs
  - space/3xs
  - color/bg/surface
  - color/bg/brand
  - color/bg/accent
  - color/bg/highlight
  - color/border/subtle
  - color/border/brand
  - color/text/default
  - color/text/subtle
  - color/text/brand
  - color/text/on-accent
  - color/icon/default
  - color/icon/on-action
  - border/width-default
  - border/width-heavy
  - radius/full
  - control/height-s
  - control/touch-target
  - icon/size-s
  - icon/size-m
related: [Icon, _Header/Lien]
---

# Header

> En-tête de toutes les pages. **Un seul composant pour desktop et mobile** : il s'adapte tout seul au mode Responsive de la frame qui le contient.


## Aperçu
Instances réelles du composant (variantes du composant), en direct depuis Figma.

<iframe class="figma-embed" title="Header dans tous les modes" src="https://embed.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=42-93&embed-host=truffe-ds" allowfullscreen></iframe>

## Principe d'automatisation (hérité d'AVENIR)
Le composant ne choisit rien : ce sont les variables qui décident.

| Ce qui change | Piloté par | Desktop | Mobile |
|---|---|---|---|
| Largeur | `layout/content/full` | 1440 | 375 |
| Marges latérales | `layout/margin` | 108 | 16 |
| Navigation | `device/desktop-only` (visibilité) | visible | masquée |
| Espace flexible (pousse les actions à droite) | `device/mobile-only` | masqué | visible |
| Logo / titre (variante `Titre`) | `device/desktop-only` / `device/mobile-only` | logo | titre + retour |
| Couleurs (marque, avatar) | mode Espace | violet | vert (Pet sitter) |

**Règle d'usage : laisser le Header en mode Auto** et changer le mode Responsive de la **frame** (l'écran), jamais celui du composant.

## Quand l'utiliser
- ✅ En haut de chaque écran, Client comme Pet sitter.
## Quand ne pas l'utiliser
- ❌ Dans une modale ou un panneau latéral → en-tête de la modale (à venir).
- ❌ Pour une barre d'onglets en bas de l'écran mobile → composant dédié (à venir).

## Anatomie
1. **Titre mobile** — `Retour` (Icône/Chevron gauche) + `Titre` (style `Heading/H3`). Mobile, variante `Titre` uniquement.
2. **Logo** — marque (cercle `color/bg/brand`, Icône/Patte), nom (`Heading/H3`), **Badge Pro** optionnel (`Overline`, `color/bg/highlight`).
3. **Navigation** — slot natif Figma (desktop uniquement), 5 instances de `_Header/Lien` par défaut.
4. **Espace** — calque flexible, mobile uniquement.
5. **Actions** — `Notifications` (Icône/Notification) et `Avatar` (`control/touch-target`, `color/bg/accent`).

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Contenu mobile` | VARIANT | `Logo` · `Titre` | `Logo` |
| `Titre` | TEXT | texte libre | « Titre » |
| `Retour` | BOOLEAN | `true` · `false` | `true` |
| `Badge Pro` | BOOLEAN | `true` · `false` | `false` |
| `Notifications` | BOOLEAN | `true` · `false` | `true` |
| `Avatar` | BOOLEAN | `true` · `false` | `true` |
| `Navigation` | SLOT | instances de `_Header/Lien` (composant recommandé) | 5 liens |

`Contenu mobile` n'a d'effet qu'en mobile : en desktop, les deux variantes affichent logo + navigation.

Les libellés des liens (« Label ») se modifient directement dans chaque instance de `_Header/Lien`. **Ils doivent toujours être remplacés.**

## Utiliser le slot Navigation
La navigation est un **slot natif Figma** : on y met autant de liens que nécessaire.
1. Sélectionner le slot `Navigation` dans l'instance du Header.
2. Ajouter un lien : `_Header/Lien` est proposé en premier (composant recommandé, *preferred instance*).
3. Retirer ou réordonner les liens directement dans le slot.
4. Remplacer chaque « Label » et passer le lien de la page courante en `State=Actif`. **Un seul lien Actif.**

Le slot est masqué en mobile (`device/desktop-only`).

## Sous-composant `_Header/Lien`
| Propriété | Valeurs | Défaut |
|---|---|---|
| `Label` | texte | « Label » |
| `State` | `Default` (`color/text/subtle`) · `Actif` (`color/text/brand` + indicateur `color/border/brand`, hauteur `border/width-heavy`) | `Default` |

Un seul lien `Actif` par Header : celui de la page courante.

## Accessibilité
- Élément `<header>` contenant un `<nav>` ; le lien actif porte `aria-current="page"`.
- `Retour`, `Notifications` et `Avatar` sont des boutons icône : libellé accessible obligatoire.
- Avatar : zone cliquable = `control/touch-target` (40 / 44).

## Écarts constatés
1. **Pas d'état Hover ni Focus** sur `_Header/Lien` (absents des maquettes). À ajouter pour respecter Rules/04 (focus visible).
2. **Padding vertical** : `space/m` (16 / 12). Les maquettes mobiles utilisaient 8 px ; la barre mobile est donc un peu plus haute.
3. **Badge Pro manuel** : il dépend de l'espace (Pet sitter) mais reste une propriété. Il pourrait être automatisé par une variable booléenne dans la collection Espace, ce qui demande d'assouplir Rules/01 (seules Sémantique et Responsive sont autorisées).
4. **Avatar provisoire** : cercle + Icône/Utilisateur en attendant un composant Avatar.

## Exemple
```tsx
<Header mobileContent="title" title="Calendrier" showBack />
```
