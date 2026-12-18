---
title: Présentation
---

# Présentation du design system

![Truffe · Design system](/figma/banniere-presentation.png)

Truffe est une application de pet sitting. Elle a deux espaces : les **Clients**, qui cherchent quelqu'un pour garder leur animal, et les **Pet sitters**, qui proposent leurs services et gèrent leurs gardes. Le design system Truffe rassemble ce qu'il faut pour concevoir ces deux espaces : composants, tokens, règles et documentation.

## À quoi il sert
- **Une seule application, deux espaces cohérents.** Client et Pet sitter partagent les mêmes composants ; seul le mode Thème change la couleur de marque.
- **Concevoir vite, sans redessiner.** Un écran part de `Template/Page` et se remplit avec des composants prêts. Desktop, mobile, clair et sombre s'obtiennent en changeant un mode.
- **Accessible par défaut.** Contrastes vérifiés, cibles tactiles, états de focus : chaque composant les intègre, pour que chaque écran en profite.
- **Design et code parlent la même langue.** Propriétés et tokens portent le même nom dans Figma et dans le code.
- **Lisible par l'IA.** Les fiches et les règles sont écrites pour qu'un agent IA construise un écran conforme, comme le ferait un product designer.

## Ce qu'il contient
| | |
|---|---|
| **Fondations** | Couleur, typographie, espacement, élévation, iconographie, grille. 4 collections de variables : Primitives, Light & Dark Mode, Thème (la seule collection de couleurs utilisée), Responsive. |
| **Composants** | 24 composants, dont Button (45 variantes) et 29 icônes Lucide. |
| **Patterns** | Blocs réutilisables faits de composants et déjà utilisés dans des écrans : Recherche, Pet sitters recommandés. |
| **Templates** | `Template/Page` et `Template/Recherche` : Header, contenu et Footer, point de départ de tout écran, remplis de composants et de patterns. |
| **Contextes** | 8 combinaisons par écran : Client ou Pet sitter × Light ou Dark × Desktop ou Mobile. |
| **Règles** | Principes, tokens, nommage, composants, accessibilité, contenu, construction d'écrans. |

## Qui l'utilise

::: info Organisation fictive
Truffe est un projet de démonstration. Les équipes ci-dessous illustrent comment une société de cette taille s'organiserait autour du design system.
:::

Truffe compte une quarantaine de personnes réparties en équipes produit, chacune responsable d'un parcours. Toutes consomment le design system ; une seule le maintient.

| Équipe | Ce qu'elle fait | Ce qu'elle utilise | Pourquoi |
|---|---|---|---|
| **Design system** (gestionnaire du DS : Martin Molet ; développeur front) | Maintient la Lib Figma, les tokens, les règles et cette documentation. Traite les demandes d'évolution. | Tout | Garantir une base commune, fiable pour les équipes et pour l'IA. |
| **Squad Recherche & réservation** · espace Client | Accueil, recherche, fiche pet sitter, choix des dates, réservation. | Field, Chip, Card, Calendar, Note, Button | Les parcours les plus visités : ils doivent être rapides à faire évoluer et identiques sur web et mobile. |
| **Squad Pet sitter** · espace Pet sitter | Tableau de bord, demandes, disponibilités, profil, revenus. | Tabs, Calendar, Légende, Switch, Ligne de détail, Badge, Graphique en barres, Anneau, Progression | Mêmes composants que le Client, en couleurs Pet sitter : rien à redessiner. |
| **Squad Confiance & paiement** | Avis, vérification d'identité, paiement, récapitulatifs. | Note, Badge, Callout, Ligne de détail | Les messages d'erreur, d'alerte et de confirmation doivent être les mêmes partout. |
| **Marketing & acquisition** | Pages d'atterrissage, campagnes, pages d'aide. | Template/Page, Header, Footer, Button, Pastille icône | Publier des pages fidèles à la marque sans mobiliser une squad. |
| **Développement web et mobile** | Intègre les écrans. | Tokens (`tokens/`, format W3C), propriétés « Prop code » des fiches | Des valeurs et des noms identiques à la maquette, sans interprétation. |
| **Contenu (UX writing)** | Libellés, messages, ton. | [Règles de contenu](/Rules/05-contenu) | Une seule voix dans les deux espaces. |
| **Qualité & accessibilité** | Recette des écrans. | Checklists, contrastes des fiches | Vérifier vite, avec des critères écrits. |

## Comment on travaille ensemble
- **Qui modifie quoi.** Seul le gestionnaire du DS, Martin Molet, modifie la Lib, les tokens, les fiches et les règles. Les autres équipes les utilisent tels quels ([détail](/Rules/)).
- **Il manque quelque chose ?** Une demande d'évolution au gestionnaire du DS : le besoin, le contexte, une maquette. On peut explorer librement, mais rien ne part en développement sans validation ; une fois la demande validée, un composant `Local/` est possible en attendant ([règle](/Rules/06-construction-ecrans)).
- **Statuts.** Chaque composant est `draft`, `beta`, `stable` ou `deprecated`. Un composant `deprecated` ne s'utilise plus.
- **Versions.** Chaque changement est noté dans les [nouveautés](/CHANGELOG), avec sa date. Une version regroupe plusieurs changements.

## Où trouver quoi
| Outil | Rôle |
|---|---|
| [Figma « Lib »](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib) | **Source de vérité** : variables, styles, composants, template. À activer comme librairie dans vos fichiers. |
| [Figma « VisuelsLib »](https://www.figma.com/design/QERs82hmX20XmHnvA3FxeP/VisuelsLib) | Visuels de documentation : aperçus, anatomies, à faire / à éviter, mises en situation. |
| Ce site | Fiches, fondations, règles. Généré depuis le dépôt à chaque modification. |
| [zeroheight](https://zeroheight.com/5030118b7/) | Même documentation, dans l'outil de l'équipe. |
| [Dépôt GitHub](https://github.com/martinmolet/design-system) | Version texte du DS : tokens, fiches et règles, lus aussi par les agents IA. |

## Par où commencer
- **Vous concevez dans Figma** : [Construire un écran](/demarrer).
- **Vous concevez avec un LLM** : [Construire un écran avec un LLM](/demarrer-llm).
- **Vous développez** : les [fondations](/foundations/themes), puis les tokens du [dépôt](https://github.com/martinmolet/design-system/tree/main/tokens).
