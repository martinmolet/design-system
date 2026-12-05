# Intégration zeroheight

> **Reporté** : la documentation zeroheight sera traitée plus tard. Les champs `zeroheight.page` restent vides d'ici là.

Styleguide : voir `ds.config.json → zeroheight.styleguideUrl`.

## Correspondance des pages
| Dossier du dépôt | Section zeroheight |
|---|---|
| `foundations/` | Foundations |
| `tokens/` | Tokens (Token Management, synchronisé) |
| `components/` | Components |
| `patterns/` | Patterns |
| `Rules/05-contenu.md` | Content |

## Synchronisation
- **Tokens** : connecter `tokens/` via Token Management de zeroheight (import JSON DTCG ou dépôt Git).
- **Visuels** : intégrer les frames Figma via le bloc Figma de zeroheight (URL de `figma.node`).
- **Texte** : le contenu des fiches `.md` fait foi ; recopier ou synchroniser vers la page indiquée dans `zeroheight.page`.
- Toute fiche publiée doit avoir `zeroheight.page` renseigné.
