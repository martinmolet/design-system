# Instructions pour les agents IA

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

## Maintenance du DS (gestionnaire du DS seulement)
Cette section ne sert qu'à qui maintient le dépôt ; elle n'est pas reprise dans la skill `truffe-core`.
- `.claude/skills/truffe-core` est généré depuis ce fichier (sans cette section) : après l'avoir modifié, lancer `python3 scripts/build_skills.py`.
- `INDEX-IA.md` est généré : après toute modification d'une fiche, des Rules ou des fondations, lancer `python3 scripts/build_index.py` (la CI échoue sinon).
- `tokens/` est généré depuis Figma : on modifie Figma, puis on lance `python3 scripts/build_tokens_from_figma.py`. Une modification à la main serait écrasée au prochain export.
- Nouveau composant : sa planche VisuelsLib se génère avec `scripts/figma/visuels-composant.js` (configuration dans `scripts/figma/visuels/<slug>.json`), puis les cadres vont dans `.vitepress/figma-images.json` et la fiche. `scripts/check_visuels.py` (CI) échoue s'il manque l'aperçu ou l'anatomie.
- Publication d'un composant : version à la fin de sa description Figma et dans la fiche (`version`, ligne d'`historique` typée, `Rules/03`). Pas encore automatisé.
- Un écart entre Figma et une fiche se note dans la liste `ecarts` du frontmatter de la fiche (non affichée sur le site).
- Chaque fiche commence par un frontmatter YAML (modèle : `components/_template/component.md`).
- Toute modification notable s'inscrit dans `CHANGELOG.md`, sous « Non publié », en une ligne datée (`AAAA-MM-JJ · …`), du point de vue de qui utilise le DS ; le détail va dans le message de commit. Le gestionnaire du DS décide quand publier une version.
