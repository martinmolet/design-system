# Composants

- Chercher un composant existant dans `components/README.md` avant d'en créer un.
- Une instance se règle par ses propriétés et ne se détache jamais ([principe 1](00-principes.md)).
- Tout nouveau composant part de `components/_template/` et renseigne `figma.node` et `zeroheight.page`. Il a aussi sa planche dans VisuelsLib (aperçu, anatomie annotée, à faire / à éviter, en situation) : une fiche sans visuels n'aide ni les équipes ni l'IA. La CI bloque une fiche sans aperçu ni anatomie.
- Chaque publication d'un composant change sa version : à la fin de sa description dans Figma (« Version 1.2 ») et dans le frontmatter de sa fiche (`version`), avec une ligne d'`historique` typée : **correctif** (sans effet visible), **évolution** (changement visible ou ajout), **rupture** (il faut reprendre ses écrans). C'est ce qui permet de dire à un product designer de combien de mises à jour il est en retard, et si c'est grave.
- Toutes les fiches ont la même structure, dans le même ordre, pour qu'on trouve l'information au même endroit partout : Aperçu, Anatomie, En situation, Quand l'utiliser, À faire / À éviter, Propriétés, Accessibilité, puis un bloc replié « Spécifications » (tokens détaillés, contrastes, exemple de code). Une section sans contenu reste présente avec « À compléter. ».
- Les propriétés et variantes reprennent celles du composant Figma, à l'identique, pour que design et code parlent la même langue.
- Les dimensions (hauteur, padding, gap, rayon) sont liées aux tokens `Responsive` : un composant ne se redessine pas pour le mobile.
- `Button` : un seul `Primary` par écran, pour que l'action principale reste évidente.
- Icônes : uniquement celles de la page Figma « Icônes » (Lucide, 24 px). Elles sont vectorisées pour que le trait grandisse avec l'icône ; leur couleur se règle sur le remplissage du calque `Tracé`, jamais sur un trait.
- Statuts : `draft` → `beta` → `stable` → `deprecated`. Ne pas utiliser un composant `deprecated`.
