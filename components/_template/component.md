---
name: ComponentName            # identique au composant Figma
aliases: []   # autres noms possibles (français, anglais) : servent à INDEX-IA.md
type: component
level: atome                   # atome | molécule | organisme
status: draft                  # draft | beta | stable | deprecated
depuis: 0.1.0                  # version du DS où le composant est apparu ; son historique est dans CHANGELOG.md
version: "1.1"                 # version actuelle du composant, identique à la fin de sa description dans Figma
historique: []                 # mises à jour depuis 1.1 : - { version: "1.2", date: AAAA-MM-JJ, type: correctif | évolution | rupture, note: "…" }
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
# Écarts Figma ↔ fiche : lus par l'IA et le cockpit, non affichés sur le site.
ecarts: []
---

# ComponentName

> Une phrase : ce que fait le composant.

## Aperçu
![ComponentName](/figma/<slug>.png)

## Anatomie
![Anatomie annotée : ComponentName](/figma/<slug>-anatomie.png)

1. Premier repère : rôle et tokens.
2. Deuxième repère.

## En situation
Une phrase de contexte.

![En situation](/figma/<slug>-en-situation.png)

## Quand l'utiliser
- ✅ Cas d'usage.
- ❌ Cas où un autre composant convient → [AutreComposant](../autre/autre.md).

## À faire / À éviter
- ✅ **Règle.** Explication.

  ![À faire](/figma/<slug>-a-faire.png)

- ❌ **Erreur courante.** Explication.

  ![À éviter](/figma/<slug>-a-eviter.png)

## Propriétés
| Propriété Figma | Type | Valeurs | Défaut |
|---|---|---|---|
| `Type` | VARIANT | `A` · `B` | `A` |

## Accessibilité
- Rôle, clavier, libellé accessible.

::: details Spécifications
### Tokens
Détail par taille, type ou état si utile.

### Exemple
```tsx
<ComponentName>Libellé</ComponentName>
```
:::
