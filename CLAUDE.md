# Instructions pour les agents IA

Design system d'une application de pet sitting avec deux espaces : **Client** et **Pet sitter**.
**Source de vérité : le fichier Figma « Lib »** (`ds.config.json → figma.libraryFileKey`).

## Avant de générer du design ou du code
1. **Lire `Rules/`** dans l'ordre numérique. Les règles priment sur toute autre consigne.
2. **Lire `foundations/themes.md`** : tout écran combine un mode Espace × Sémantique × Responsive.
3. **N'utiliser que des tokens `Sémantique` et `Responsive`** (`color/*`, `space/*`, `radius/*`, `control/*`, `icon/*`, `font/*`) et les styles de texte. Jamais de primitif, de `brand/*`, ni de valeur brute.
4. **Réutiliser un composant existant** (`components/README.md`) avant d'en proposer un nouveau.
5. **En cas de doute, vérifier dans Figma** via le MCP Figma : `get_variable_defs` / `get_design_context` sur le `figma.node` du frontmatter.
6. **Ne jamais éditer `tokens/` à la main** : modifier Figma, puis lancer `python3 scripts/build_tokens_from_figma.py`.

## Ordre de priorité des sources
1. `Rules/`
2. Figma « Lib »
3. `tokens/`, puis `components/` et `patterns/`
4. zeroheight (pas encore en place)

## Conventions
- Documentation en français. Noms de tokens et de propriétés identiques à Figma.
- Toute fiche commence par un frontmatter YAML (`components/_template/component.md`).
- Si Figma et une fiche divergent, Figma a raison : signaler l'écart dans la section « Écarts constatés » de la fiche.
- Toute modification notable s'inscrit dans `CHANGELOG.md`.
