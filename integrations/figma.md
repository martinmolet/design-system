# Intégration Figma

Fichier source de vérité : [Lib](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib) (`BmWPsJmZW8QbQfTTrdgGy2`).

## Pages
| Page | Node | Contenu | Doc |
|---|---|---|---|
| Welcome | 49:2057 | Bannière et « Comment fonctionne ce fichier » : contenu, variables, connexions, construction, règles d'or | `presentation.md` |
| Icônes | 0:1 | 29 icônes Lucide (dont `Icône/Placeholder`) | `components/icon/` |
| Couleurs | 153:167 | Tokens de Thème dans les 4 combinaisons de modes, primitives | `foundations/couleur.md` |
| Typographie | 154:167 | Familles et styles de texte, Desktop et Mobile | `foundations/typographie.md` |
| Espacements | 154:298 | Espacements, rayons, bordures, contrôles, tailles | `foundations/espacement.md` |
| Grille | 154:696 | Grille et largeurs `layout/content/*`, Desktop et Mobile | `foundations/grille.md` |
| Élévation | 154:269 | Styles `Elevation/1` à `4` | `foundations/elevation.md` |
| Une page par composant (Avatar → Tabs) | voir `ds.config.json` | en-tête, variantes, bloc Specs | `components/<nom>/` |
| PATTERNS | 144:444 | Blocs réutilisables déjà utilisés dans des écrans : `Recherche`, `Pet sitters recommandés` | `patterns/` |
| TEMPLATES | 49:1337 | `Template/Page` et `Template/Recherche`, remplis de composants et de patterns (style de grille `Grille/Colonnes`) | `templates/page/` |

Les visuels de documentation sont dans un fichier à part, [VisuelsLib](https://www.figma.com/design/QERs82hmX20XmHnvA3FxeP/VisuelsLib), construit avec les instances de la Lib publiée.

## Variables → tokens
| Collection | Modes | Fichiers |
|---|---|---|
| Primitives | Valeur | `tokens/primitives/` |
| Light & Dark Mode | Light, Dark | `tokens/light-dark/` |
| Thème | Client, Pet sitter | `tokens/theme/` |
| Responsive | Desktop, Mobile | `tokens/responsive/` |
| Styles de texte (11), d'effet (4) et de grille (1) | — | `tokens/styles/` |

Resynchroniser : relire les variables avec le MCP Figma, mettre à jour les données de `scripts/build_tokens_from_figma.py`, puis l'exécuter. Les `variableId` Figma sont conservés dans `$extensions["com.figma"]`.
Les variables portent déjà leur `codeSyntax` WEB (`var(--…)`) : le code doit utiliser exactement ces noms.

## Composants → code
- La description du composant Figma = première phrase de sa fiche `.md`.
- Propriétés Figma (VARIANT, BOOLEAN, TEXT, INSTANCE_SWAP) = props du composant (tableau « Propriétés » de la fiche).
- À venir : **Code Connect** (`components/<nom>/<nom>.figma.ts`) pour que Dev Mode et l'IA génèrent le bon code.

## Pour l'IA
- Contexte d'un nœud : MCP Figma `get_design_context` avec l'URL `figma.node` du frontmatter.
- Valeurs de tokens : `get_variable_defs`.
