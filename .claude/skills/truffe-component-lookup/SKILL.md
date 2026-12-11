---
name: truffe-component-lookup
description: Trouver dans la fiche d'un composant du DS Truffe la seule section qui répond (propriétés, usage, tokens, accessibilité, construction dans Figma). À utiliser pour toute question sur un composant précis.
---

# Question sur un composant

Toutes les fiches ont les mêmes sections, dans le même ordre. On lit **la section qui correspond à la question**, par ses lignes données dans `INDEX-IA.md` (ou `python3 scripts/ds_lookup.py section <composant> <section>` avec une copie du dépôt et un terminal ; sinon, lire `INDEX-IA.md` sur GitHub : https://github.com/martinmolet/design-system/blob/main/INDEX-IA.md).

| La question porte sur… | Section à lire |
|---|---|
| Ce que c'est, à quoi il sert | La ligne « Rôle » de `INDEX-IA.md` suffit |
| Variantes, tailles, valeurs possibles, valeur par défaut | **Propriétés** |
| Sous-composant (`_Nom/…`) | **Propriétés** › Sous-composant |
| Quand l'utiliser ou prendre un autre composant | **Quand l'utiliser** |
| Bonne ou mauvaise pratique | **À faire / À éviter** |
| De quoi il est fait (calques, styles de texte) | **Anatomie** |
| Ce qui change entre desktop et mobile | **Anatomie** et **Propriétés** (et Spécifications › Principe d'automatisation s'il existe) |
| Couleurs, espacements, rayons, hauteurs | **Spécifications** › Tokens (puis `truffe-token` pour une valeur) |
| États (hover, focus, disabled) | **Spécifications** › États |
| Contraste, clavier, lecteur d'écran, cible tactile | **Accessibilité** (+ Spécifications › Contrastes s'il y en a) |
| Le poser dans un écran, le régler (IA ou humain) | **Propriétés**, puis Spécifications › Règles pour la génération par IA |
| Un écart connu entre Figma et la fiche | Frontmatter `ecarts` (lignes 1 à 30 de la fiche) |

## Règles
- Une section, parfois deux. Jamais la fiche entière, jamais une autre fiche pour comparer, sauf si la question compare deux composants.
- Citer les propriétés et valeurs **telles qu'écrites** (`Type=Primary`, `Size=M`), sans les traduire.
- Si la section contient « À compléter. », répondre que l'information n'est pas encore documentée.
- Le composant n'existe pas dans `INDEX-IA.md` : le dire, proposer le composant le plus proche (tableau de `Rules/06`) et une demande d'évolution. Ne pas en décrire un imaginaire.
