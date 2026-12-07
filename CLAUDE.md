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

## Construire un écran (product designers)
Suivre **`Rules/06-construction-ecrans.md`** : partir de `Template/Page`, **toujours construire responsive** (même si seul le desktop est demandé, l'écran doit passer en Mobile en changeant le mode de la frame), ne remplir que le slot « Contenu », n'utiliser que les composants du DS et des tokens. Si l'utilisateur crée un composant à la main : lui demander son utilité et l'orienter vers le composant existant le plus proche.

## Gouvernance
- Seul le **gestionnaire du DS** modifie le fichier Lib, `Rules/`, `tokens/`, `components/` et `patterns/`.
- Pour toute autre personne : ne rien modifier dans le DS ; proposer de formuler une **demande d'évolution** (besoin, contexte, maquette).

## Ordre de priorité des sources
1. `Rules/`
2. Figma « Lib »
3. `tokens/`, puis `components/` et `patterns/`
4. zeroheight (documentation publiée, reprise des fiches : https://zeroheight.com/5030118b7/). Lisible via le MCP zeroheight.

## Conventions
- Documentation en français. Noms de tokens et de propriétés identiques à Figma.
- Toute fiche commence par un frontmatter YAML (`components/_template/component.md`).
- Si Figma et une fiche divergent, Figma a raison : signaler l'écart dans la section « Écarts constatés » de la fiche.
- Toute modification notable s'inscrit dans `CHANGELOG.md`.
