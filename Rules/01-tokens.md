# Tokens

Les valeurs passent par des tokens pour qu'un changement dans Figma (marque, mode sombre, mobile) se répercute partout sans retoucher les écrans.

- Un token ne se détache jamais pour être remplacé par sa valeur ([principe 1](00-principes.md)).
- Utiliser un token des collections `Thème` (`color/*`, seule source des couleurs) ou `Responsive` (`space/*`, `radius/*`, `control/*`, `icon/*`, `layout/*`, `font/*`), ou un style de texte ou d'effet.
- Ne pas utiliser de primitif (`color/violet/600`, `space/16`), de token d'espace (`brand/600`, `accent/400`) ni de valeur brute (`#6c4cf5`, `16px`) : ils ne changent pas avec les modes.
- Respecter les scopes : `color/text/*` pour le texte, `color/bg/*` et `color/action/*` pour les fonds, `color/border/*` pour les contours, `color/icon/*` pour les icônes, `color/data/*` pour les graphiques (et seulement pour eux : un fond de carte n'est pas une donnée).
- Contenu posé sur un fond d'action : `color/text/on-action` / `color/icon/on-action`. Sur `color/bg/accent` : `color/text/on-accent`.
- Largeurs de blocs : `layout/content/*` (exprimées en colonnes) ou remplissage, pas de largeur tapée.
- Si aucun token ne convient, le signaler plutôt que d'en inventer un.

✅ `background: var(--color-action-primary); padding-inline: var(--space-l);` · fond `color/bg/surface-raised`, largeur `layout/content/l`
❌ `background: #6c4cf5; padding-inline: 24px;` · `#F3EEFF`, largeur 600 px, texte en Nunito 16 sans style
