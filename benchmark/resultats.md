# Résultats · benchmark du 2026-12-11

20 questions (`questions.md`), posées à des agents sans historique, en deux lots de 10, dans trois configurations :
- **A · skills ciblées** : CLAUDE.md, `INDEX-IA.md`, skills `truffe-*`, `scripts/ds_lookup.py`.
- **B · sans skill** : exploration libre (README, Rules, fiches, tokens), sans index ni skill.
- **C · tout lire d'abord** : tous les `Rules/` et `foundations/`, puis les fiches complètes des composants concernés.

| | A · skills ciblées | B · sans skill | C · tout lire d'abord |
|---|---|---|---|
| Réponses justes | 19 / 20, 1 incomplète | 20 / 20 | 20 / 20 |
| Lignes lues (environ) | **720** | 1 800 | 2 465 |
| Tokens consommés par les agents* | **183 400** | 191 700 | 207 700 |
| Source citée (fichier, lignes) | à chaque réponse | rarement | rarement |
| Longueur des réponses | courte, la réponse d'abord | détaillée | détaillée, avec des ajouts non demandés |

\* Total des deux lots, y compris le coût fixe de l'agent (instructions de base), identique dans les trois configurations : l'écart réel sur la recherche est donc bien plus fort que ces totaux ne le montrent. Les lignes lues donnent la mesure la plus juste.

## Ce que le benchmark a corrigé
- **Q15 (navigation du Header en mobile)** : en A, l'agent n'a lu que les Propriétés et a manqué la variante `Titre`. La skill `truffe-component-lookup` renvoie désormais vers **Anatomie et Propriétés** pour tout ce qui change entre desktop et mobile.
- **Arrondi du bouton** absent des tableaux de Spécifications : ajouté.
- **Tailles d'icônes** sans valeur en texte dans `foundations/iconographie.md` : ajoutées.
- **Tableau « besoin → composant »** de `Rules/06` : les skills le désignent maintenant par le nom de sa section.

## Trous de documentation relevés (non corrigés, à décider)
- Quel `Ton` de Badge pour un statut « Confirmé » : la fiche ne relie pas les statuts métier aux tons.
- `Rules/00-principes.md` et `Rules/05-contenu.md` encore « À compléter ».

## Refaire le benchmark
Mêmes questions, trois agents sans historique, consignes ci-dessus ; noter les réponses avec `attendu.md`.
