# Composants

- Chercher un composant existant dans `components/README.md` avant d'en créer un.
- Tout nouveau composant part de `components/_template/` et renseigne `figma.node` (`zeroheight.page` reste vide tant que la documentation zeroheight n'est pas lancée).
- Les propriétés et variantes reprennent **exactement** celles du composant Figma.
- Les dimensions (hauteur, padding, gap, rayon) sont liées aux tokens `Responsive` : un composant ne se redessine pas pour le mobile.
- `Button` : **un seul `Primary` par écran**.
- Icônes : uniquement celles de la page Figma « Icônes » (Lucide, 24 px).
- Statuts : `draft` → `beta` → `stable` → `deprecated`. Ne pas utiliser un composant `deprecated`.
