---
name: truffe-question
description: Répondre à une question sur le design system Truffe (composant, token, règle, fondation, construction d'écran) en lisant le moins possible et sans erreur. À utiliser dès qu'on pose une question sur le DS, avant d'ouvrir une fiche.
---

# Répondre à une question sur le DS

But : la bonne réponse, sourcée, en lisant **une ou deux sections**, jamais toute la doc.

**Où lire.** Avec une copie du dépôt et un terminal, `python3 scripts/ds_lookup.py` fait la recherche. Sinon (Claude.ai, agent Figma), lire `INDEX-IA.md` sur GitHub (https://github.com/martinmolet/design-system/blob/main/INDEX-IA.md), puis la section utile par ses lignes.

## Méthode
1. **Repérer le sujet** de la question : un composant, un token, une règle, une fondation, un écran à construire.
2. **Ouvrir `INDEX-IA.md`** (ou lancer `python3 scripts/ds_lookup.py find <mot>`). Il donne le fichier et les lignes de chaque section. Les « Autres noms » servent à trouver le bon composant (bouton → Button, jauge → Progression).
3. **Lire seulement la section utile**, par ses lignes (ou `python3 scripts/ds_lookup.py section <composant> <section>`). Pour un composant, suivre `truffe-component-lookup` ; pour un token, `truffe-token`.
4. **S'arrêter dès que la réponse est trouvée.** Ne pas ouvrir d'autres fiches « pour vérifier ».
5. **Ne rien inventer.** Ne rien affirmer non plus sur ce qui est prévu ou en cours dans le DS (chantiers, priorités, chances qu'une demande soit acceptée) : le dépôt ne le dit pas. Si l'information n'est ni dans la section ni dans l'index, le dire en une phrase et indiquer où elle manque. Ne pas déduire une valeur d'un autre composant.

| Sujet | Où chercher |
|---|---|
| Un composant | `INDEX-IA.md` → la section de sa fiche (`truffe-component-lookup`) |
| Un token, une couleur, une taille | `truffe-token` (`ds_lookup.py token <nom>`, sinon les fichiers de `tokens/`) |
| Une règle (« a-t-on le droit de… ») | `INDEX-IA.md` → la section de `Rules/0x-….md` |
| Construire un écran | `Rules/06-construction-ecrans.md`, section utile ; méthode LLM : `demarrer-llm.md` |
| Quel composant pour un besoin | Tableau « Besoin exprimé → Composant du DS » de `Rules/06-construction-ecrans.md` (section « Si un product designer crée un composant à la main ») |

## Forme de la réponse
- **D'abord la réponse**, en 1 à 3 phrases ou un petit tableau. Pas d'introduction, pas de reformulation de la question.
- **Les noms exacts** de Figma : propriétés, valeurs, tokens, en `code`.
- **La source** en fin de réponse : `fichier lignes a-b`.
- **Une seule mise en garde**, et seulement si elle change la réponse (ex. « S est sous la cible tactile »).
- Si deux sources se contredisent : Figma « Lib » a raison ; le signaler au lieu de choisir.

## Exemple
Question : « Comment j'ajoute une icône à un bouton ? »
1. `INDEX-IA.md` → ligne Button → section Propriétés, avec ses lignes.
2. Lecture de ces seules lignes.
3. Réponse : « Active `Icône gauche`, puis choisis l'icône dans `Icône` (jamais le Placeholder). Source : `components/button/button.md` lignes a-b. »
