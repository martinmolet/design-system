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
Les skills de `.claude/skills/` disent où chercher et dans quel ordre, sans répéter les règles : `truffe-question` (une question), `truffe-component-lookup`, `truffe-token`, `truffe-screen-builder` et `truffe-figma-builder` (construire un écran), `truffe-audit` (relire un écran), `truffe-component-evolution` (un composant manque), `ds-compliant` (un product designer vérifie son écran ou son parcours).

## Répondre à une question sur le DS
Pour une simple question, inutile de lire tout `Rules/`. Suivre `.claude/skills/truffe-question/SKILL.md` : partir de `INDEX-IA.md`, qui donne le fichier et les lignes de chaque section, et ne lire que la section utile. Avec une copie du dépôt et un terminal, `python3 scripts/ds_lookup.py` fait la recherche (`find`, `section`, `token`) ; sinon, lire `INDEX-IA.md` sur GitHub.

## Sources
- Ordre de priorité : `Rules/`, puis Figma « Lib », puis `tokens/`, puis `components/`, `templates/` et `patterns/`, puis zeroheight (https://zeroheight.com/5030118b7/, lisible via le MCP zeroheight).
- Noms de tokens et de propriétés identiques à Figma ; documentation en français.
- En cas de doute sur une valeur ou une propriété, vérifier dans Figma via le MCP Figma (`get_variable_defs`, `get_design_context` sur le `figma.node` du frontmatter).
- Si Figma et une fiche divergent, Figma a raison.

## Ce qu'un agent ne modifie pas
Un agent qui travaille pour un product designer ne détache rien (ni instance, ni token : principe 1 de `Rules/00-principes.md`) et ne modifie ni la Lib, ni `Rules/`, `tokens/`, `components/`, `templates/` ou `patterns/` (voir « Qui modifie quoi » dans `Rules/README.md`). S'il relève un manque ou un écart, il propose une demande d'évolution à Martin Molet, gestionnaire du DS (`truffe-component-evolution`), Un composant local peut servir à explorer, mais rien ne part en développement sans la validation de Martin Molet. Il n'affirme rien sur ce qui serait prévu ou en cours dans le DS.
