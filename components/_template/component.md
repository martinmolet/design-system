---
name: ComponentName            # PascalCase, identique au composant Figma
type: component
status: draft                  # draft | beta | stable | deprecated
depuis: 0.1.0                  # version du DS où le composant est apparu ; son historique est dans CHANGELOG.md
figma:
  node: ""                     # https://www.figma.com/design/<fileKey>/…?node-id=…
  componentKey: ""
zeroheight:
  page: ""                     # URL de la page zeroheight
code:
  path: ""                     # chemin du composant dans le code
tokens:                        # tokens sémantiques utilisés
  - color/action/primary
related: []                    # composants liés
---

# ComponentName

> Une phrase : à quoi sert ce composant.

## Quand l'utiliser
- ✅ …
## Quand ne pas l'utiliser
- ❌ … → utiliser plutôt `AutreComposant`

## Anatomie
1. Conteneur
2. Libellé
3. Icône (optionnelle)

## Props / variantes
| Prop | Type | Valeurs | Défaut | Propriété Figma |
|---|---|---|---|---|
| `variant` | enum | `primary` \| `secondary` | `primary` | `variant` |
| `size` | enum | `sm` \| `md` \| `lg` | `md` | `size` |

## États
default · hover · focus · active · disabled · loading

## Accessibilité
- Rôle :
- Clavier :
- Lecteur d'écran :

## Contenu
- Règles de libellé :

## Exemple
```tsx
<ComponentName variant="primary">Libellé</ComponentName>
```
