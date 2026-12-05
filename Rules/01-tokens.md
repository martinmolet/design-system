# Tokens

- **TOUJOURS** utiliser un token des collections `Sémantique` ou `Responsive`, ou un style de texte / d'effet.
- **JAMAIS** de primitif (`color/violet/600`, `space/16`), de token d'espace (`brand/600`, `accent/400`) ni de valeur brute (`#6c4cf5`, `16px`) dans un composant ou un écran.
- Respecter les scopes : `color/text/*` pour le texte, `color/bg/*` et `color/action/*` pour les fonds, `color/border/*` pour les contours, `color/icon/*` pour les icônes.
- Contenu posé sur un fond d'action : `color/text/on-action` / `color/icon/on-action`. Sur `color/bg/accent` : `color/text/on-accent`.
- Si aucun token ne convient : le signaler, ne pas en inventer.

✅ `background: var(--color-action-primary); padding-inline: var(--space-l);`
❌ `background: #6c4cf5; padding-inline: 24px;`
