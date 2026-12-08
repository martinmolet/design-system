---
title: Construire un écran avec un LLM
---

# Construire un écran avec un LLM

Ce guide s'adresse aux product designers qui font construire un écran par un LLM (Claude ou un autre). Le LLM suit les mêmes règles que vous : il part de `Template/Page`, utilise les composants et les tokens du DS, et ne modifie pas la Lib. Votre rôle : lui donner le bon contexte, puis vérifier.

Pour construire l'écran vous-même dans Figma : [Construire un écran](/demarrer).

## Avant de commencer
- Un LLM **connecté à Figma** par le MCP Figma, avec le droit d'écrire dans vos fichiers.
- Un LLM qui peut **lire le dépôt GitHub** du DS (il est public, un lien suffit).
- Dans votre fichier Figma, la librairie **« Lib » activée** (Assets › Bibliothèques).

## 1. Préparer le fichier
1. Ouvrez le fichier où les écrans doivent être créés, ou créez-en un.
2. Placez-vous sur la page qui accueillera les écrans.
3. Copiez le **lien de cette page** (clic droit sur la page › Copier le lien). Le lien contient l'identifiant de la page : le LLM saura où poser les écrans.

## 2. Donner le contexte
Trois informations, toujours :
1. **Le lien du dépôt** : `https://github.com/martinmolet/design-system`. Le LLM y lit `CLAUDE.md`, puis les règles de `Rules/` dans l'ordre, puis les fiches des composants dont il a besoin.
2. **Le lien de la maquette** copié à l'étape 1.
3. **La demande** : quel écran, pour quel espace, sur quel support, avec quel contenu.

Plus le contenu est concret (noms, prix, dates, nombre d'éléments), moins le LLM invente. Une demande = un écran, ou un parcours court.

### Prompt de départ
À copier, puis compléter les parties entre chevrons :

```text
Lis le design system Truffe avant de commencer : https://github.com/martinmolet/design-system
(commence par CLAUDE.md, puis Rules/ dans l'ordre).

Construis cet écran dans ce fichier Figma : <lien de la page>
- Écran : <nom, ex. « Recherche de pet sitters »>
- Thème : <Client | Pet sitter>
- Support : <Desktop | Mobile>
- Apparence : <Light | Dark>
- Contenu : <ce que l'écran montre, avec des données réalistes>

Utilise uniquement la Lib, sans la modifier. Si un composant manque, dis-le-moi
au lieu de le dessiner. À la fin, vérifie l'écran avec la checklist de Rules/06
et montre-moi une capture.
```

## 3. Ce que fait le LLM
Si tout se passe bien, le LLM :
1. pose une instance de `Template/Page` sur la page, renommée avec le nom de l'écran, **sans frame autour** ;
2. règle les modes sur cette instance (Responsive, Light & Dark Mode, Thème) ;
3. remplit le slot « Contenu » avec des composants du DS, en auto-layout, avec des tokens ;
4. remplace toutes les valeurs neutres (« Label », « Titre », icône pointillée) ;
5. construit l'écran pour qu'il passe dans l'autre format par un simple changement de mode, **sans livrer l'autre format** ;
6. vous signale ce qui manque dans le DS, avec une demande d'évolution prête à envoyer.

## 4. Vérifier
Ouvrez l'écran dans Figma et passez la [checklist](#checklist). Les erreurs les plus fréquentes d'un LLM :

| Ce que vous voyez | Ce qu'il faut demander |
|---|---|
| Une frame autour du template | « Supprime la frame : l'instance de Template/Page est l'écran. » |
| Des couleurs ou des tailles sans variable | « Remplace les valeurs en dur par les tokens du DS. » |
| Un bloc dessiné à la main | « Quel besoin couvre ce bloc ? Utilise le composant du DS le plus proche, ou propose une demande d'évolution. » |
| Un écran mobile en plus, non demandé | « Supprime l'écran mobile : seul le desktop était demandé. » |
| Une mauvaise couleur de token (ex. une couleur de texte sur un fond) | « Vérifie que chaque token correspond à son usage (Rules/01). » |

Les scopes des variables limitent les choix dans l'interface de Figma, mais pas un LLM qui passe par l'API : c'est la relecture qui garantit le résultat.

## 5. Itérer
- Corrigez une chose à la fois, avec une phrase précise (voir le tableau ci-dessus).
- Pour l'autre format, demandez-le explicitement : « Duplique l'écran en mode Mobile et vérifie qu'il s'adapte. »
- Gardez la même conversation pour un même parcours : le LLM garde le contexte du DS.

## Checklist
- [ ] L'écran est une instance de `Template/Page`, sans frame autour, modes réglés sur l'instance.
- [ ] Seul le format demandé est livré.
- [ ] Uniquement des composants du DS (ou `Local/` signalés) et des tokens.
- [ ] Plus aucun « Label », « Titre » ou Placeholder ; un seul Button `Primary`.
- [ ] Rien n'a été modifié dans la Lib.
