# Intégration Figma

Fichier source de vérité : [Lib](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib) (`BmWPsJmZW8QbQfTTrdgGy2`).

## Pages
| Page | Node | Contenu | Doc |
|---|---|---|---|
| Icônes | 0:1 | 29 icônes Lucide (dont `Icône/Placeholder`) | `components/icon/` |
| Button | 16:2 | 45 variantes | `components/button/` |
| Composants | 5:2 | (vide) | — |
| Écrans · Client | 5:3 | Maquettes espace client | `patterns/` (à venir) |
| Écrans · Pet sitter | 5:4 | Maquettes espace pet sitter | `patterns/` (à venir) |

## Variables → tokens
| Collection | Modes | Fichiers |
|---|---|---|
| Primitives | Valeur | `tokens/primitives/` |
| Espace | Client, Pet sitter | `tokens/espace/` |
| Sémantique | Clair, Sombre | `tokens/semantique/` |
| Responsive | Desktop, Mobile | `tokens/responsive/` |
| Styles de texte (11) et d'effet (4) | — | `tokens/styles/` |

Resynchroniser : relire les variables avec le MCP Figma, mettre à jour les données de `scripts/build_tokens_from_figma.py`, puis l'exécuter. Les `variableId` Figma sont conservés dans `$extensions["com.figma"]`.
Les variables portent déjà leur `codeSyntax` WEB (`var(--…)`) : le code doit utiliser exactement ces noms.

## Composants → code
- La description du composant Figma = première phrase de sa fiche `.md`.
- Propriétés Figma (VARIANT, BOOLEAN, TEXT, INSTANCE_SWAP) = props du composant (tableau « Propriétés » de la fiche).
- À venir : **Code Connect** (`components/<nom>/<nom>.figma.ts`) pour que Dev Mode et l'IA génèrent le bon code.

## Pour l'IA
- Contexte d'un nœud : MCP Figma `get_design_context` avec l'URL `figma.node` du frontmatter.
- Valeurs de tokens : `get_variable_defs`.
