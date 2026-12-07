# Composants

- Chercher un composant existant dans `components/README.md` avant d'en créer un.
- Tout nouveau composant part de `components/_template/` et renseigne `figma.node` et `zeroheight.page`.
- Les propriétés et variantes reprennent celles du composant Figma, à l'identique, pour que design et code parlent la même langue.
- Les dimensions (hauteur, padding, gap, rayon) sont liées aux tokens `Responsive` : un composant ne se redessine pas pour le mobile.
- `Button` : un seul `Primary` par écran, pour que l'action principale reste évidente.
- Icônes : uniquement celles de la page Figma « Icônes » (Lucide, 24 px).
- Statuts : `draft` → `beta` → `stable` → `deprecated`. Ne pas utiliser un composant `deprecated`.
