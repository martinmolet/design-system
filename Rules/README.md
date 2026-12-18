# Rules · règles du design system

Règles lues par les agents IA avant toute génération, et par les personnes qui construisent avec le DS. Chaque règle est écrite une seule fois, avec sa raison et un exemple ✅ / ❌. Les fichiers se lisent dans l'ordre numérique.

## Qui modifie quoi
Seul le gestionnaire du DS, Martin Molet, modifie le fichier Figma « Lib », `Rules/`, `tokens/`, `components/`, `patterns/` et `templates/` : ce sont les références partagées par toute l'équipe et par les agents IA. Les autres personnes utilisent ce qui existe ; si un besoin n'est pas couvert, elles formulent une demande d'évolution (besoin, contexte, maquette) auprès de lui ; rien de ce qui sort du DS ne part en développement sans sa validation. Un agent IA qui travaille pour un product designer ne modifie donc rien dans le DS et propose cette demande.

| Fichier | Sujet |
|---|---|
| `00-principes.md` | Principes du design system |
| `01-tokens.md` | Usage des tokens |
| `02-nommage.md` | Conventions de nommage (Figma ↔ code ↔ zeroheight) |
| `03-composants.md` | Création et usage des composants |
| `04-accessibilite.md` | Exigences WCAG |
| `05-contenu.md` | Voix, ton, microcopie |
| `06-construction-ecrans.md` | Construire un écran : template, responsive, composants du DS, composant local |
