# Composants

Un dossier par composant, en kebab-case (`button/`). Copier `_template/` pour en créer un.

| Fichier | Rôle |
|---|---|
| `<nom>.md` | Fiche : usage, anatomie, propriétés, tokens, états, accessibilité, liens Figma/zeroheight |
| `<nom>.figma.ts` | (à venir) mapping Figma Code Connect |

## Dans Figma
Chaque composant a sa page (ordre alphabétique) avec :
- la grille des variantes et ses étiquettes ;
- **Exposition · tous les modes** : toutes les variantes en **instances réelles** dans les 8 combinaisons Clair / Sombre × Client / Pet sitter × Desktop / Mobile (le fichier Lib n'étant pas modifiable par les utilisateurs, c'est la référence visuelle, inspectable) ;
- un **bloc Figma Specs** : visuel d'anatomie, propriétés, tokens, accessibilité, écarts, liens vers les composants cités, et un lien vers l'exposition (pas de capture de l'exposition dans la spec).

Le visuel d'anatomie est une capture : **le ré-exporter après toute modification du composant.**

## Index
| Composant | Niveau | Statut | Figma | zeroheight |
|---|---|---|---|---|
| [Avatar](avatar/avatar.md) | atome | beta | [54:27](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=54-27) | — |
| [Badge](badge/badge.md) | atome | beta | [54:125](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=54-125) | — |
| [Breadcrumb](breadcrumb/breadcrumb.md) | molécule | beta | [56:288](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=56-288) | — |
| [Button](button/button.md) | atome | beta | [16:139](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=16-139) | — |
| [Calendar](calendar/calendar.md) | organisme | beta | [57:210](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-210) | — |
| [Callout](callout/callout.md) | molécule | beta | [57:134](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-134) | — |
| [Card](card/card.md) | molécule | beta | [57:183](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-183) | — |
| [Checkbox](checkbox/checkbox.md) | atome | beta | [55:35](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-35) | — |
| [Chip](chip/chip.md) | atome | beta | [54:142](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=54-142) | — |
| [Field](field/field.md) | molécule | beta | [56:251](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=56-251) | — |
| [Footer](footer/footer.md) | organisme | beta | [50:43](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=50-43) | — |
| [Header](header/header.md) | organisme | beta | [42:93](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=42-93) | — |
| [Icon](icon/icon.md) | atome | stable | [page Icônes](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=0-1) | — |
| [Légende](legende/legende.md) | atome | beta | [57:38](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-38) | — |
| [Ligne de détail](ligne-de-detail/ligne-de-detail.md) | molécule | beta | [57:9](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-9) | — |
| [Note](note/note.md) | atome | beta | [55:151](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-151) | — |
| [Pastille icône](pastille-icone/pastille-icone.md) | atome | beta | [55:144](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-144) | — |
| [Section header](section-header/section-header.md) | molécule | beta | [57:142](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=57-142) | — |
| [Slider](slider/slider.md) | atome | beta | [55:157](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-157) | — |
| [Switch](switch/switch.md) | atome | beta | [55:80](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=55-80) | — |
| [Tabs](tabs/tabs.md) | molécule | beta | [56:269](https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib?node-id=56-269) | — |

Sous-composants (préfixe `_`) : documentés dans la fiche de leur composant parent.
