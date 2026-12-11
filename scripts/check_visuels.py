#!/usr/bin/env python3
"""Vérifie que chaque composant documenté a ses visuels, pour qu'aucun ne passe à la trappe.

Échoue (CI) si :
- une fiche de components/ n'a pas d'aperçu (`/figma/<slug>.png`) ou d'anatomie annotée
  (`/figma/<slug>-anatomie.png`, la planche à repères numérotés de VisuelsLib) ;
- une image `/figma/<nom>.png` citée dans la documentation n'est pas déclarée dans
  .vitepress/figma-images.json : le site publierait une image vide.

Les visuels se créent dans VisuelsLib avec scripts/figma/visuels-composant.js
(configuration dans scripts/figma/visuels/<slug>.json).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGES = json.loads((ROOT / ".vitepress" / "figma-images.json").read_text(encoding="utf-8"))["images"]
# Composants sans planche d'anatomie, avec la raison. Toute entrée ici est une décision du gestionnaire du DS.
SANS_ANATOMIE = {
    "icon": "à décider : les icônes sont décrites en texte (tracé, taille, couleur), sans planche VisuelsLib",
}

errors = []
for md in sorted((ROOT / "components").glob("*/*.md")):
    slug = md.parent.name
    if slug.startswith("_"):
        continue
    text = md.read_text(encoding="utf-8")
    if f"/figma/{slug}.png" not in text and slug not in SANS_ANATOMIE:
        errors.append(f"{md.relative_to(ROOT)} : aperçu /figma/{slug}.png absent")
    if f"/figma/{slug}-anatomie.png" not in text and slug not in SANS_ANATOMIE:
        errors.append(f"{md.relative_to(ROOT)} : anatomie annotée /figma/{slug}-anatomie.png absente")

for md in sorted(ROOT.rglob("*.md")):
    if any(part in {"node_modules", ".vitepress", "dist", ".git"} for part in md.parts):
        continue
    for name in re.findall(r"/figma/([\w-]+)\.(?:png|svg)", md.read_text(encoding="utf-8")):
        if name not in IMAGES:
            errors.append(f"{md.relative_to(ROOT)} : /figma/{name} n'est pas déclaré dans .vitepress/figma-images.json")

if errors:
    print("Visuels manquants :")
    print("\n".join(f"- {e}" for e in sorted(set(errors))))
    sys.exit(1)
print(f"Visuels complets ({len(IMAGES)} images déclarées)")
