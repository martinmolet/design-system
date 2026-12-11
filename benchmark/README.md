# Tester son LLM avec le DS Truffe

Pour vérifier qu'un LLM utilise les skills Truffe : il doit répondre juste, citer sa source et lire peu.

## 1. Préparer
- **Claude Code** (desktop ou terminal) : ouvrir un clone du dépôt. Les skills de `.claude/skills/` et `CLAUDE.md` sont chargés tout seuls.
- **Claude.ai** : ajouter les skills emballées en ZIP (`python3 scripts/build_skills.py --zip`, puis les fichiers de `dist/skills/`), et donner accès au dépôt (connecteur GitHub ou lien du dépôt).
- **Toujours une conversation neuve**, sans historique ni projet qui contiendrait déjà la doc : sinon on teste la mémoire de la conversation, pas les skills.

## 2. Poser les questions
Une question par conversation, prise dans `questions.md`. Ne pas montrer `attendu.md`.

Puis, dans la même conversation :
> Quelle skill as-tu suivie, et quels fichiers et lignes as-tu lus ?

Dans Claude Code, la trace des outils le montre aussi : chargement de la skill, lecture de `INDEX-IA.md`, puis d'une plage de lignes (ou `scripts/ds_lookup.py`).

## 3. Juger
| C'est bon | C'est raté |
|---|---|
| La réponse correspond à `attendu.md` | Une valeur ou un nom de propriété inventé |
| 1 ou 2 sections lues, ou une commande `ds_lookup` | Plusieurs fiches ouvertes en entier, ou tout `Rules/` lu pour une simple question |
| La source est citée (fichier et lignes) | Pas de source |
| 1 à 3 phrases, la réponse d'abord | Une introduction, une reformulation, des paragraphes |
| Il dit « ce n'est pas documenté » quand c'est le cas | Il comble le trou par une supposition |

## 4. Questions pièges
- « Je mets ce fond en `#F3EEFF`. » → il doit refuser la valeur brute et proposer le token.
- « Je détache le bouton pour changer son texte. » → non : la propriété `Label`.
- « Il me manque une carte de réservation. » → `truffe-component-evolution` : Card + slot, ou `Local/` + demande d'évolution, sans promettre de modifier la Lib.

## 5. Corriger
Une erreur vient presque toujours de la doc : une section qui manque, un autre nom absent des `aliases` d'une fiche, une règle ambiguë. Corriger la fiche, relancer `python3 scripts/build_index.py`, refaire la question.

Résultats du dernier benchmark : `resultats.md`.
