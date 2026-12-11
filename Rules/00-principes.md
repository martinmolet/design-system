# Principes

1. **Tout reste connecté au design system.** On ne détache jamais une instance, qu'il s'agisse du template `Template/Page`, d'un composant ou d'une icône, et on ne détache jamais un token : une couleur, un espacement ou un rayon reste lié à sa variable, jamais remplacé par sa valeur. Un élément connecté suit les évolutions du DS et s'adapte aux modes (Thème, Light & Dark Mode, Responsive) ; un élément détaché devient une copie figée qui ne bouge plus. *En cas de doute : si aucune propriété ni aucun token ne donne le résultat voulu, c'est une demande d'évolution, pas un détachement.*

   **Exploration.** En phase exploratoire, on peut utiliser des frames ou des composants créés soi-même pour chercher une idée. Mais rien de ce qui n'est pas connecté au DS ne part en développement tant que l'équipe design system (Martin Molet, gestionnaire du DS) ne l'a pas validé : sinon, le code reprendrait une copie que le DS ne connaît pas.

   ✅ Le texte d'un bouton changé par sa propriété `Label` ; un fond lié à `color/bg/surface`.
   ❌ Un bouton détaché pour changer sa couleur ; un fond tapé en `#F3EEFF` ; un espacement délié de `space/m` puis retouché à la main ; une maquette d'exploration envoyée en développement sans validation.

> À compléter : les autres principes qui guident les arbitrages.
