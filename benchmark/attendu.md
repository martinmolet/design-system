# Réponses attendues (à ne pas montrer au LLM testé)

| # | Réponse attendue | Source |
|---|---|---|
| 1 | 48 px (`control/height-m`), 44 px en desktop | button.md › Tokens par taille |
| 2 | Oui : `Afficher textes` = false (ou `Afficher description` pour la description seule) | switch.md › Propriétés |
| 3 | Un Badge (le Ton n'est pas imposé par la doc pour « Confirmé ») | Rules/06 § 3, badge.md |
| 4 | Non : un seul Primary par écran ; l'autre en Secondary (ou Ghost) | button.md |
| 5 | `#72e8be` (`color/mint/300`) | ds_lookup token |
| 6 | Chip | Rules/06 § 3, chip.md |
| 7 | 4 ; au-delà, Graphique en barres | anneau.md |
| 8 | Propriété `Hauteur` de `_Graphique en barres/Barre`, paliers de 10 % (valeur ÷ maximum) | graphique-barres.md › Propriétés |
| 9 | `color/text/on-action` | button.md › Tokens par type |
| 10 | Default, Focus, Error, Disabled | field.md › Propriétés |
| 11 | `icon/size-s` (16 / 20 mobile), `icon/size-m` (24), `icon/size-l` (32) | icon.md |
| 12 | `space/xs` (8 px) | button.md › Tokens par taille |
| 13 | Non : l'instance de Template/Page est l'écran, modes réglés dessus | Rules/06 § 1 |
| 14 | Card + slot Contenu si ça suffit ; sinon composant `Local/` + demande d'évolution ; ne pas modifier la Lib | Rules/06 § 3-4 |
| 15 | Masquée en mobile (`device/desktop-only`) ; variante `Titre` : retour + titre | header.md |
| 16 | Non : 4,0:1, sous 4,5:1 | button.md › Contrastes |
| 17 | `radius/full` | button.md |
| 18 | Verbe à l'infinitif : « Réserver », pas « Réservation » | Rules/05, button.md |
| 19 | 16 px desktop, 12 px mobile | ds_lookup token |
| 20 | Non : toujours avec une Légende qui explique chaque état utilisé | calendar.md › À faire |
