---
name: Button
aliases: [bouton, CTA, action, lien bouton]
type: component
level: atome
status: stable
depuis: 0.1.0
version: "1.1"
historique: []
figma:
  node: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=16-139"
  spec: "https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=14-30"   # bloc Figma Specs
  componentKey: "85322da266f124c40e92da3157efc84b4875b15f"
zeroheight:
  page: "https://zeroheight.com/5030118b7/p/61973c"
code:
  path: ""
tokens:
  - color/action/primary
  - color/action/primary-hover
  - color/action/primary-pressed
  - color/action/disabled
  - color/bg/subtle
  - color/bg/subtle-pressed
  - color/border/strong
  - color/border/default
  - color/border/focus
  - color/text/on-action
  - color/text/default
  - color/text/brand
  - color/text/disabled
  - color/icon/on-action
  - color/icon/default
  - color/icon/brand
  - control/height-s
  - control/height-m
  - control/height-l
  - space/2xs
  - space/xs
  - space/m
  - space/l
  - space/xl
  - radius/full
  - border/width-strong
  - icon/size-s
  - icon/size-m
related: [Icon]
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts:
  - "Taille S sous la cible tactile. `control/height-s` vaut 36 px desktop / 40 px mobile, alors que Rules/04 exige `control/touch-target` (40 / 44). À trancher : agrandir la zone cliquable (padding invisible) ou relever `control/height-s`."
  - "Icône Disabled hors scope. Les icônes des variantes Disabled utilisent `color/text/disabled`, car aucun `color/icon/disabled` n'existe. Rules/01 réserve `color/icon/*` aux icônes : token à créer dans Figma."
  - "Ghost Hover / Pressed en Light · Client. `color/text/brand` sur `color/bg/subtle` (4,0:1) et sur `color/bg/subtle-pressed` (3,3:1) passe sous 4,5:1."
  - "Ghost Pressed invisible en Dark · Pet sitter. `color/bg/subtle-pressed` = `color/bg/subtle` (#052A20) : aucun retour visuel entre Hover et Pressed. Historique : le 2026-12-04, taille par défaut M ; états Pressed et Focus ajoutés ; icône par défaut `Plus` remplacée par `Placeholder` ; liaison de la propriété `Label` et des propriétés d'icône rétablie sur les 18 variantes Pressed et Focus (les surcharges n'y étaient pas transmises)."
---


# Button

> Déclenche une action. **Un seul `Primary` par écran.**

## Aperçu
![Button](/figma/button.png)

Hauteur, padding, radius et couleurs sont liés aux variables : le bouton suit automatiquement les modes **Desktop / Mobile**, **Light / Dark** et **Client / Pet sitter**, sans rien redessiner.

## Anatomie
![Anatomie annotée : Button](/figma/button-anatomie.png)

1. **Icône** (optionnelle) — instance de la page Icônes, `icon/size-s` (S, M) ou `icon/size-m` (L), couleur `color/icon/*` assortie au texte (voir « Tokens par type »).
2. **Label** — style `Label` en S, `Body/Bold` en M et L.
3. **Conteneur** — `radius/full`, fond ou contour selon le Type.

## En situation
Actions d’une carte de demande côté Pet sitter.

![En situation](/figma/button-en-situation.png)

## Quand l'utiliser
- ✅ `Primary` : l'action principale de l'écran (« Réserver », « Envoyer la demande »).
- ✅ `Secondary` : action alternative de même niveau (« Annuler », « Voir le profil »).
- ✅ `Ghost` : action tertiaire, peu prioritaire, ou dans une zone dense.
- ❌ Deux `Primary` côte à côte → passer l'un en `Secondary`.
- ❌ Pour naviguer vers une autre page dans un texte → utiliser un lien (`color/text/link`).
- ❌ Pour filtrer ou sélectionner une option → utiliser un **[Chip](../chip/chip.md)**.
- ❌ Pour afficher un statut non cliquable → utiliser un **[Badge](../badge/badge.md)**.

## À faire / À éviter
- ✅ **Un seul Primary.** L’action principale en Primary, l’alternative en Secondary.

  ![À faire](/figma/button-a-faire.png)

- ❌ **Deux Primary côte à côte.** Deux actions principales brouillent la hiérarchie.

  ![À éviter](/figma/button-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut | Prop code |
|---|---|---|---|---|
| `Type` | VARIANT | `Primary` · `Secondary` · `Ghost` | `Primary` | `variant` |
| `Size` | VARIANT | `M` · `S` · `L` | `M` | `size` |
| `State` | VARIANT | `Default` · `Hover` · `Pressed` · `Focus` · `Disabled` | `Default` | (états natifs `:hover`, `:active`, `:focus-visible` + `disabled`) |
| `Label` | TEXT | texte libre | « Label » | `children` |
| `Icône gauche` | BOOLEAN | `true` · `false` | `false` | `iconLeft` (présence) |
| `Icône` | INSTANCE_SWAP | composants de la page Icônes | `Placeholder` | `iconLeft` |

**Valeurs par défaut neutres.** Le label « Label » et l'icône `Icône/Placeholder` (carré pointillé) sont des valeurs de remplissage : **ils doivent toujours être remplacés** à l'usage. Un bouton livré avec « Label » ou le [Placeholder](../icon/icon.md) est une erreur.

## Accessibilité
- Rôle `button` ; activable au clavier (Entrée, Espace).
- Bouton icône seule : libellé accessible obligatoire.
- Zone cliquable ≥ `control/touch-target` (Rules/04). La taille S (36 / 40) est en dessous : prévoir une zone cliquable élargie.
- Le libellé commence par un verbe à l'infinitif (Rules/05) : « Réserver », pas « Réservation ».

::: details Spécifications
### Tokens par taille
| Size | Hauteur | Padding horizontal | Gap | Icône | Style texte |
|---|---|---|---|---|---|
| S | `control/height-s` (36 / 40 mobile) | `space/m` | `space/2xs` | `icon/size-s` | `Label` |
| M | `control/height-m` (44 / 48 mobile) | `space/l` | `space/xs` | `icon/size-s` | `Body/Bold` |
| L | `control/height-l` (56) | `space/xl` | `space/xs` | `icon/size-m` | `Body/Bold` |

Rayon : `radius/full` pour toutes les tailles.

### Tokens par type
| Type | Fond | Contour | Texte | Icône |
|---|---|---|---|---|
| Primary | `color/action/primary` → Hover `-hover` → Pressed `-pressed` | — | `color/text/on-action` | `color/icon/on-action` |
| Secondary | transparent → Hover `color/bg/subtle` → Pressed `color/bg/subtle-pressed` | `color/border/strong`, `border/width-strong` | `color/text/default` | `color/icon/default` |
| Ghost | transparent → Hover `color/bg/subtle` → Pressed `color/bg/subtle-pressed` | — | `color/text/brand` | `color/icon/brand` |

### Disabled
| Type | Fond | Contour | Texte | Icône |
|---|---|---|---|---|
| Primary | `color/action/disabled` | — | `color/text/disabled` | `color/text/disabled` ⚠️ |
| Secondary | transparent | `color/border/default`, `border/width-strong` | `color/text/disabled` | `color/text/disabled` ⚠️ |
| Ghost | transparent | — | `color/text/disabled` | `color/text/disabled` ⚠️ |

⚠️ Il n'existe pas encore de `color/icon/disabled` : les icônes Disabled utilisent `color/text/disabled`.

### Valeurs résolues
Lues dans `tokens/` (générés depuis Figma le 2026-12-04). Pour information seulement : le code utilise toujours les tokens, jamais ces valeurs.

| Token | Light · Client | Light · Pet sitter | Dark · Client | Dark · Pet sitter |
|---|---|---|---|---|
| `color/action/primary` | #6C4CF5 | #0D7556 | #9A80F8 | #2BD9A0 |
| `color/action/primary-hover` | #5A3BE0 | #0E5C45 | #B8A4FA | #72E8BE |
| `color/action/primary-pressed` | #4A2FBA | #0C4A38 | #D3C5FC | #A9F3D6 |
| `color/action/disabled` | #DCD6EB | #DCD6EB | #2A2155 | #2A2155 |
| `color/bg/subtle` | #E6DCFF | #D7FBEA | #241760 | #052A20 |
| `color/bg/subtle-pressed` | #D3C5FC | #A9F3D6 | #3A2591 | #052A20 |
| `color/border/strong` | #1E1640 | #1E1640 | #EEEAF7 | #EEEAF7 |
| `color/border/default` | #DCD6EB | #DCD6EB | #4A4170 | #4A4170 |
| `color/border/focus` | #7B5EF7 | #0E946C | #B8A4FA | #72E8BE |
| `color/text/on-action` | #FBF8FF | #FBF8FF | #140E2E | #140E2E |
| `color/text/default` | #1E1640 | #1E1640 | #FBF8FF | #FBF8FF |
| `color/text/brand` | #6C4CF5 | #0D7556 | #B8A4FA | #72E8BE |
| `color/text/disabled` | #9A93B8 | #9A93B8 | #5B5280 | #5B5280 |

### Contrastes (WCAG 2.2)
Seuils : 4,5:1 pour le texte (taille normale), 3:1 pour les contours et l'anneau de focus. Fond de page = `color/bg/canvas`.

| Paire | Light · Client | Light · Pet sitter | Dark · Client | Dark · Pet sitter |
|---|---|---|---|---|
| Primary · texte / fond | 5,0 ✅ | 5,4 ✅ | 6,0 ✅ | 10,2 ✅ |
| Primary Hover | 6,4 ✅ | 7,6 ✅ | 8,6 ✅ | 12,4 ✅ |
| Primary Pressed | 8,3 ✅ | 9,7 ✅ | 11,6 ✅ | 14,6 ✅ |
| Secondary · texte / canvas | 14,9 ✅ | 15,8 ✅ | 17,6 ✅ | 17,6 ✅ |
| Secondary · contour / canvas | 14,9 ✅ | 15,8 ✅ | 15,7 ✅ | 15,7 ✅ |
| Ghost · texte / canvas | 4,6 ✅ | 5,3 ✅ | 8,6 ✅ | 12,4 ✅ |
| Ghost Hover · texte / `bg/subtle` | **4,0 ❌** | 5,1 ✅ | 7,1 ✅ | 10,3 ✅ |
| Ghost Pressed · texte / `bg/subtle-pressed` | **3,3 ❌** | 4,5 ✅ | 5,2 ✅ | 10,3 ✅ |
| Focus · anneau / canvas | 3,9 ✅ | 3,6 ✅ | 8,6 ✅ | 12,4 ✅ |

Les états Disabled (≈ 2:1) sont exemptés par WCAG (composant inactif).

### États
`Default` · `Hover` · `Pressed` · `Focus` · `Disabled` — 3 types × 3 tailles × 5 états = **45 variantes**.

**Focus** : anneau extérieur (calque « Focus ring ») décalé de 2 px, trait `border/width-strong` en `color/border/focus`, rayon `radius/full`. Il suit la taille du bouton (contraintes Stretch). En code : `outline: var(--border-width-strong) solid var(--color-border-focus); outline-offset: 2px;` sur `:focus-visible`.

### Règles pour la génération par IA
1. N'utiliser que les valeurs de propriétés listées ci-dessus, avec leurs noms Figma exacts.
2. Toujours remplacer « Label » par un vrai libellé (verbe à l'infinitif) et le [Placeholder](../icon/icon.md) par une icône métier, ou désactiver `Icône gauche`.
3. Un seul `Primary` par écran ; les autres actions en `Secondary` ou `Ghost`.
4. Taille par défaut `M`. `S` uniquement dans une zone dense et jamais comme seule action tactile sur mobile (cible trop petite). `L` pour l'action finale d'un parcours.
5. Ne jamais surcharger une couleur, un rayon ou un padding : changer de `Type` ou de `Size`.
6. En code, ne pas créer de variante `disabled` visuelle : utiliser l'attribut `disabled`.
7. Ne pas utiliser `Ghost` sur un fond `color/bg/subtle` en Light · Client (contraste insuffisant).

### Exemple
```tsx
<Button variant="primary" size="m" iconLeft={<Icon name="calendrier" />}>Réserver</Button>
```
:::
