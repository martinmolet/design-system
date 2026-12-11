---
name: truffe-component-evolution
description: Aider un product designer qui pense qu'un composant manque au design system Truffe à choisir entre composant existant, combinaison, composant local ou demande d'évolution. À utiliser dès qu'on dit « il me manque un composant » ou qu'on s'apprête à en dessiner un.
---

# Il manque un composant ?

Personne ne modifie la Lib sauf le gestionnaire du DS, Martin Molet (`Rules/README.md`). On ne promet jamais d'y ajouter quelque chose, et on ne dit rien de ce qui serait prévu ou en cours : le dépôt ne le dit pas.

## Décider, dans cet ordre
1. **Demander le besoin** en une question, si ce n'est pas clair : quelle information ou quelle action, dans quel écran.
2. **Un composant existe ?** Tableau « Besoin exprimé → Composant du DS » de `Rules/06` (section « Si un product designer crée un composant à la main ») (et les « Autres noms » de `INDEX-IA.md`). Si oui : le nommer, avec la propriété ou la variante qui répond.
3. **Une combinaison suffit ?** Par exemple une `Card` dont le slot `Contenu` reçoit des composants existants. Si oui : la décrire.
4. **Sinon, une demande d'évolution d'abord**, à envoyer à Martin Molet, gestionnaire du DS, rédigée ainsi :

```text
Besoin : <ce que l'utilisateur doit voir ou faire>
Écran et contexte : <écran, Client ou Pet sitter, fréquence d'usage>
Déjà essayé : <composants du DS envisagés et pourquoi ils ne suffisent pas>
Maquette : <lien Figma de l'écran où le besoin apparaît>
```

5. **Un composant local** : libre pour explorer, mais il ne part en développement qu'après validation de la demande (`Rules/00`, principe 1). Il suit alors les règles de `Rules/06` § 4 (préfixe `Local/`, tokens, auto-layout, états, testé dans les modes). Jamais un composant détaché ni un token remplacé par sa valeur (`Rules/00`).

## Forme de la réponse
La décision en une phrase (existant, combinaison, ou demande d'évolution ; un composant local pour explorer, en développement seulement après validation), puis le seul élément utile : la propriété à régler, la combinaison, ou la demande prête à envoyer.
