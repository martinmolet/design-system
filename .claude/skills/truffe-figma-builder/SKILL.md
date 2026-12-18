---
name: truffe-figma-builder
description: Poser un écran Truffe dans Figma avec le MCP Figma, en vraies instances de la Lib, modes réglés sur le template et variables liées. À utiliser après truffe-screen-builder, chaque fois qu'on écrit dans un fichier Figma.
---

# Construire dans Figma avec la Lib Truffe

Pour l'API Figma, charger d'abord la skill `figma-use` : celle du plugin Figma si elle est installée, sinon celle que sert le MCP Figma (`get_figma_skill`, ou la ressource `skill://figma/figma-use/SKILL.md`). Sans aucune des deux, le dire et s'arrêter plutôt qu'écrire dans Figma à l'aveugle. Cette skill-ci n'ajoute que ce qui est propre à Truffe.

## Repères
- Lib : fichier `BmWPsJmZW8QbQfTTrdgGy2`, **jamais modifiée** (`Rules/README.md`). Le fichier de travail doit avoir la librairie « Lib » activée.
- Clé d'un composant : `figma.componentKey` dans le frontmatter de sa fiche (lignes 1 à 15). Template : `templates/page/page.md`.
- Collections à régler sur l'écran : `Thème` (Client / Pet sitter), `Light & Dark Mode` (Light / Dark), `Responsive` (Desktop / Mobile).

## Étapes
1. **Le template** : importer `Template/Page` par sa clé (`importComponentSetByKeyAsync`, sinon `importComponentByKeyAsync`), poser l'instance **directement sur la page**, la renommer avec le nom de l'écran. Pas de frame autour.
2. **Les modes, sur l'instance** : récupérer chaque collection de la Lib (`figma.teamLibrary.getAvailableLibraryVariableCollectionsAsync`, importer une de ses variables, puis `getVariableCollectionByIdAsync`), et `setExplicitVariableModeForCollection` sur l'instance. Le contenu reste en mode Auto.
3. **Header et Footer** : par les propriétés exposées du template (`setProperties`), sans les détacher.
4. **Le contenu** : dans le slot `Contenu` (`findAllWithCriteria({ types: ['SLOT'] })`). Uniquement des instances importées par clé, réglées par leurs propriétés ; les textes par `setProperties`.
5. **Les blocs de mise en page** (rangées, colonnes) : auto-layout, espacements et largeurs liés aux variables importées de la Lib (`space/*`, `layout/content/*`), couleurs liées à `Thème` uniquement.
6. **Vérifier** : capture d'écran ; aucun remplissage, contour ou espacement sans variable ; aucune valeur neutre restante (« Label », Placeholder) ; passer `Responsive` dans l'autre mode, regarder, remettre le mode demandé.

## Interdits
Détacher une instance ; recréer un composant de la Lib à la main ; une frame autour du template ; un écran dans un format non demandé ; toute écriture dans le fichier Lib.
