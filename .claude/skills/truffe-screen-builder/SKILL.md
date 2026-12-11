---
name: truffe-screen-builder
description: Construire un écran ou un parcours avec le design system Truffe, dans Figma ou en prototype HTML. À utiliser dès qu'on demande de créer, maquetter ou prototyper un écran Client ou Pet sitter.
---

# Construire un écran avec Truffe

Les règles sont dans `Rules/06-construction-ecrans.md` : les lire avant de produire (lignes dans `INDEX-IA.md`). Cette skill donne l'ordre des étapes, pas les règles.

## Étapes
1. **La demande.** Il faut : l'écran, le Thème (Client ou Pet sitter), le support (Desktop ou Mobile), l'apparence (Light ou Dark), le contenu. S'il en manque, demander en une question ; ne pas inventer de contenu métier.
2. **Lire `Rules/06`** : sections 1 à 3 et la checklist « Avant de partager ».
3. **Lister les besoins** de l'écran (action, statut, saisie, données…) et trouver le composant de chacun dans le tableau « Besoin exprimé → Composant du DS » de `Rules/06` (section « Si un product designer crée un composant à la main »).
4. **Pour chaque composant retenu**, lire seulement ses **Propriétés** et ses **Règles pour la génération par IA** (`truffe-component-lookup`).
5. **Construire** :
   - Figma : suivre `truffe-figma-builder`.
   - Prototype HTML : variables CSS nommées comme les tokens (`var(--color-action-primary)`, `var(--space-m)`), valeurs prises dans `tokens/` pour les modes demandés (`truffe-token`). Même structure que `Template/Page` : Header, contenu, Footer.
6. **Vérifier** avec `truffe-audit` et la checklist de `Rules/06`. Corriger avant de livrer.
7. **Un besoin sans composant** : `truffe-component-evolution`.

## À ne pas faire
- Livrer un format non demandé (desktop demandé → pas d'écran mobile en plus).
- Dessiner à la main ce qu'un composant fait déjà.
- Une valeur sans token, une primitive, un token de `Light & Dark Mode`.
