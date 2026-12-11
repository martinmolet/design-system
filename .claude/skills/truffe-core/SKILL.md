---
name: truffe-core
description: Base commune pour tout travail avec le design system Truffe (app de pet sitting, espaces Client et Pet sitter) : sources, ordre de priorité, règles d'or et skills à utiliser. À charger dès qu'une question ou une tâche concerne Truffe, surtout hors du dépôt (Claude.ai, agent Figma).
---

# Truffe · base commune

> Générée depuis `CLAUDE.md` par `scripts/build_skills.py` : ne pas modifier à la main.

**Où sont les fichiers.** Dans le dépôt https://github.com/martinmolet/design-system (branche `main`). Sans copie locale, lire les fichiers sur GitHub : toujours `INDEX-IA.md` d'abord, puis seulement la section utile.

**Quelle skill.**
- Une question → `truffe-question` (puis `truffe-component-lookup` ou `truffe-token`).
- Construire un écran → `truffe-screen-builder`, puis `truffe-figma-builder` dans Figma.
- Relire un écran → `truffe-audit`.
- « Il me manque un composant » → `truffe-component-evolution`.

Design system « Truffe » d'une application de pet sitting, avec deux espaces : Client et Pet sitter.
La source de vérité est le fichier Figma « Lib » (`ds.config.json → figma.libraryFileKey`).

## Avant de produire du design ou du code (écran, composant, code)
Lire `Rules/` dans l'ordre numérique, en commençant par `Rules/README.md` (qui peut modifier quoi), puis `foundations/themes.md` : tout écran combine un mode Thème, Light & Dark Mode et Responsive ; les couleurs ne viennent que de la collection Thème. Les règles de tokens, de composants et de construction d'écrans sont dans `Rules/` et ne sont pas répétées ici.

## Skills
Les skills de `.claude/skills/` disent où chercher et dans quel ordre, sans répéter les règles : `truffe-question` (une question), `truffe-component-lookup`, `truffe-token`, `truffe-screen-builder` et `truffe-figma-builder` (construire un écran), `truffe-audit` (relire un écran), `truffe-component-evolution` (un composant manque).

## Répondre à une question sur le DS
Pour une simple question, inutile de lire tout `Rules/`. Suivre `.claude/skills/truffe-question/SKILL.md` : partir de `INDEX-IA.md`, qui donne le fichier et les lignes de chaque section, et ne lire que la section utile. `python3 scripts/ds_lookup.py` fait la recherche (`find`, `section`, `token`).

## Ce qu'on ne peut pas deviner en lisant le dépôt
- `.claude/skills/truffe-core` est généré depuis ce fichier : après l'avoir modifié, lancer `python3 scripts/build_skills.py`.
- `INDEX-IA.md` est généré : après toute modification d'une fiche, des Rules ou des fondations, lancer `python3 scripts/build_index.py` (la CI échoue sinon).
- `tokens/` est généré depuis Figma : on modifie Figma, puis on lance `python3 scripts/build_tokens_from_figma.py`. Une modification à la main serait écrasée au prochain export.
- En cas de doute sur une valeur ou une propriété, vérifier dans Figma via le MCP Figma (`get_variable_defs`, `get_design_context` sur le `figma.node` du frontmatter).
- Ordre de priorité des sources : `Rules/`, puis Figma « Lib », puis `tokens/`, puis `components/` et `patterns/`, puis zeroheight (https://zeroheight.com/5030118b7/, lisible via le MCP zeroheight).
- Si Figma et une fiche divergent, Figma a raison : noter l'écart dans la liste `ecarts` du frontmatter de la fiche (non affichée sur le site).

## Conventions
- Documentation en français ; noms de tokens et de propriétés identiques à Figma.
- Chaque fiche commence par un frontmatter YAML (modèle : `components/_template/component.md`).
- Toute modification notable s'inscrit dans `CHANGELOG.md`, sous « Non publié », en une ligne datée (`AAAA-MM-JJ · …`), du point de vue de qui utilise le DS ; le détail va dans le message de commit. Le gestionnaire du DS décide quand publier une version.
