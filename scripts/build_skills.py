#!/usr/bin/env python3
"""Pack de skills Truffe.

- Génère `.claude/skills/truffe-core/SKILL.md` à partir de CLAUDE.md (une seule source à maintenir).
- `--zip` : emballe chaque skill en ZIP dans dist/skills/ (import dans Claude.ai ou ailleurs).
- `--check` : échoue si truffe-core n'est pas à jour (CI).

Les skills lisent le dépôt : en local (Claude Code) ou sur GitHub (Claude.ai, agent Figma).
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / ".claude" / "skills"
CORE = SKILLS / "truffe-core" / "SKILL.md"
REPO = "https://github.com/martinmolet/design-system"


def core():
    body = (ROOT / "CLAUDE.md").read_text(encoding="utf-8").split("\n", 1)[1].lstrip()
    # La maintenance du dépôt ne concerne que le gestionnaire du DS : on ne la donne pas aux autres.
    body = body.split("## Maintenance du DS", 1)[0].rstrip() + "\n"
    return f"""---
name: truffe-core
description: Base commune pour tout travail avec le design system Truffe (app de pet sitting, espaces Client et Pet sitter) : sources, ordre de priorité, règles d'or et skills à utiliser. À charger dès qu'une question ou une tâche concerne Truffe, surtout hors du dépôt (Claude.ai, agent Figma).
---

# Truffe · base commune

> Générée depuis `CLAUDE.md` par `scripts/build_skills.py` : ne pas modifier à la main.

**Où sont les fichiers.** Dans le dépôt {REPO} (branche `main`). Sans copie locale, lire les fichiers sur GitHub : toujours `INDEX-IA.md` d'abord, puis seulement la section utile.

**Quelle skill.**
- Une question → `truffe-question` (puis `truffe-component-lookup` ou `truffe-token`).
- Construire un écran → `truffe-screen-builder`, puis `truffe-figma-builder` dans Figma.
- Relire un écran → `truffe-audit`.
- « Il me manque un composant » → `truffe-component-evolution`.

{body}"""


def write_core():
    CORE.parent.mkdir(parents=True, exist_ok=True)
    CORE.write_text(core(), encoding="utf-8")


def zips():
    out = ROOT / "dist" / "skills"
    out.mkdir(parents=True, exist_ok=True)
    made = []
    for d in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        z = out / f"{d.name}.zip"
        with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as f:
            for file in sorted(d.rglob("*")):
                if file.is_file():
                    f.write(file, f"{d.name}/{file.relative_to(d).as_posix()}")
        made.append(z)
    return made


if __name__ == "__main__":
    if "--check" in sys.argv:
        if not CORE.exists() or CORE.read_text(encoding="utf-8") != core():
            sys.exit("truffe-core n'est pas à jour : lancer python3 scripts/build_skills.py")
        print("truffe-core à jour")
        sys.exit(0)
    write_core()
    print("truffe-core généré depuis CLAUDE.md")
    if "--zip" in sys.argv:
        for z in zips():
            print(f"  {z.relative_to(ROOT)}")
