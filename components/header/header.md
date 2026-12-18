---
name: Header
aliases: [en-tête, navigation, barre du haut, menu]
type: component
level: organisme
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=42-93"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=43-38"   # bloc Figma Specs
  componentKey: "4612919b52c47e35045562114a29dde285ed3a95"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/60a424"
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Pas d'état Hover ni Focus sur `_Header/Lien` (absents des maquettes). À ajouter pour respecter Rules/04 (focus visible)."
  - "Padding vertical : `space/m` (16 / 12). Les maquettes mobiles utilisaient 8 px ; la barre mobile est donc un peu plus haute."
  - "Badge Pro manuel : il dépend de l'espace (Pet sitter) mais reste une propriété. Il pourrait être automatisé par une variable booléenne dans la collection Thème, ce qui demande d'assouplir Rules/01 (seules les couleurs de Thème et les dimensions de Responsive sont autorisées)."
  - "Avatar provisoire : cercle + Icône/Utilisateur en attendant un composant Avatar."
---


# Header

> En-tête de toutes les pages. **Un seul composant pour desktop et mobile** : il s'adapte tout seul au mode Responsive de l'écran.

## Aperçu
![Header](/figma/header.png)

Le même composant en desktop et en mobile : le mode Responsive de l'écran suffit, le menu et le contenu changent seuls (variables `device/*`).

![Header en desktop et en mobile](/figma/header-desktop-mobile.png)

## Anatomie
![Anatomie annotée : Header](/figma/header-anatomie.png)

1. **Titre mobile** — `Retour` (Icône/Chevron gauche) + `Titre` (style `Heading/H3`). Mobile, variante `Titre` uniquement.
2. **Logo** — marque (cercle `color/bg/brand`, Icône/Patte), nom (`Heading/H3`), **Badge Pro** optionnel (`Overline`, `color/bg/highlight`).
3. **Navigation** — slot natif Figma (desktop uniquement), 5 instances de `_Header/Lien` par défaut.
4. **Espace** — calque flexible, mobile uniquement.
5. **Actions** — `Notifications` (Icône/Notification) et `Avatar` (`control/touch-target`, `color/bg/accent`).

## En situation
À compléter.

## Quand l'utiliser
- ✅ En haut de chaque écran, Client comme Pet sitter. Il est déjà dans [Template/Page](../../templates/page/page.md) : pas besoin de le poser à la main.
- ❌ Dans une modale ou un panneau latéral → en-tête de la modale (à venir).
- ❌ Pour une barre d'onglets en bas de l'écran mobile → composant dédié (à venir).

## À faire / À éviter
À compléter.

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

### Utiliser le slot Navigation
La navigation est un **slot natif Figma** : on y met autant de liens que nécessaire.
1. Sélectionner le slot `Navigation` dans l'instance du Header.
2. Ajouter un lien : `_Header/Lien` est proposé en premier (composant recommandé, *preferred instance*).
3. Retirer ou réordonner les liens directement dans le slot.
4. Remplacer chaque « Label » et passer le lien de la page courante en `State=Actif`. **Un seul lien Actif.**

Le slot est masqué en mobile (`device/desktop-only`).

### Sous-composant `_Header/Lien`
| Propriété | Valeurs | Défaut |
|---|---|---|
| `Label` | texte | « Label » |
| `State` | `Default` (`color/text/subtle`) · `Actif` (`color/text/brand` + indicateur `color/border/brand`, hauteur `border/width-heavy`) | `Default` |

Un seul lien `Actif` par Header : celui de la page courante.

## Accessibilité
- Élément `<header>` contenant un `<nav>` ; le lien actif porte `aria-current="page"`.
- `Retour`, `Notifications` et `Avatar` sont des boutons icône : libellé accessible obligatoire.
- Avatar : zone cliquable = `control/touch-target` (40 / 44).

::: details Spécifications
### Principe d'automatisation (hérité d'AVENIR)
Le composant ne choisit rien : ce sont les variables qui décident.

| Ce qui change | Piloté par | Desktop | Mobile |
|---|---|---|---|
| Largeur | `layout/content/full` | 1440 | 375 |
| Marges latérales | `layout/margin` | 108 | 16 |
| Navigation | `device/desktop-only` (visibilité) | visible | masquée |
| Espace flexible (pousse les actions à droite) | `device/mobile-only` | masqué | visible |
| Logo / titre (variante `Titre`) | `device/desktop-only` / `device/mobile-only` | logo | titre + retour |
| Couleurs (marque, avatar) | mode Thème | violet | vert (Pet sitter) |

**Règle d'usage : laisser le Header en mode Auto** et changer le mode Responsive de la **frame** (l'écran), jamais celui du composant.

### Exemple
```tsx
<Header mobileContent="title" title="Calendrier" showBack />
```
:::
