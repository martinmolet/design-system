#!/usr/bin/env python3
"""Génère INDEX-IA.md : la carte du dépôt pour les agents IA.

Pour chaque fiche (composants, template, fondations, règles) : nom, autres noms,
chemin, et la plage de lignes de chaque section. Un agent lit INDEX-IA.md, puis
seulement les lignes de la section utile, au lieu de toute la documentation.

Usage :
  python3 scripts/build_index.py          # écrit INDEX-IA.md
  python3 scripts/build_index.py --check  # échoue si INDEX-IA.md n'est pas à jour (CI)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "INDEX-IA.md"


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    fm = {}
    if m:
        for line in m.group(1).splitlines():
            k = re.match(r"^(\w+):\s*(.*)$", line)
            if k:
                fm[k.group(1)] = k.group(2).split("  #")[0].strip()
    return fm


def historique(text):
    """Mises à jour listées dans le frontmatter : - { version: "1.2", date: …, type: correctif, note: "…" }."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    out = []
    for line in (m.group(1).splitlines() if m else []):
        v = re.search(r'version:\s*"?([\d.]+)"?', line) if line.lstrip().startswith("- {") else None
        if v:
            ty = re.search(r"type:\s*([\wéè]+)", line)
            out.append(f"{v.group(1)} · {ty.group(1) if ty else '?'}")
    return out


def sections(lines):
    """Titres ## et ### hors blocs de code, avec leur plage de lignes (1 = première ligne du fichier)."""
    heads, in_code = [], False
    for i, line in enumerate(lines, 1):
        if line.startswith("```"):
            in_code = not in_code
        if in_code:
            continue
        m = re.match(r"^(##|###) (.+)$", line)
        if m:
            heads.append([len(m.group(1)), m.group(2).strip(), i])
        d = re.match(r"^::: details (.+)$", line)  # bloc replié « Spécifications » = une section de niveau 2
        if d:
            heads.append([2, d.group(1).strip(), i])
    out = []
    for n, (lvl, title, start) in enumerate(heads):
        end = len(lines)
        for lvl2, _, start2 in heads[n + 1:]:
            if lvl2 <= lvl:
                end = start2 - 1
                break
        else:
            end = len(lines)
        # une sous-section se termine au titre suivant, quel que soit son niveau
        if lvl == 3 and n + 1 < len(heads):
            end = heads[n + 1][2] - 1
        while end > start and not lines[end - 1].strip():
            end -= 1
        title = re.sub(r"`", "", title)
        out.append((lvl, title, start, end))
    return out


def summary(text):
    m = re.search(r"^> (.+)$", text, re.M)
    if not m:
        return ""
    s = re.sub(r"\*\*|`", "", m.group(1))
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return s.strip()


def fmt_sections(secs):
    parts = []
    for lvl, title, a, b in secs:
        if title.startswith("Écarts"):
            continue
        label = f"{title} {a}-{b}"
        parts.append(("· " if lvl == 3 else "") + label)
    return " / ".join(parts)


def rel(p):
    return p.relative_to(ROOT).as_posix()


def build():
    rows_comp, rows_other, rows_ver = [], [], []
    files = sorted((ROOT / "components").glob("*/*.md")) + [ROOT / "templates/page/page.md"]
    for p in files:
        if "_template" in p.parts:
            continue
        text = p.read_text(encoding="utf-8")
        lines = text.splitlines()
        fm = frontmatter(text)
        aliases = fm.get("aliases", "").strip("[]")
        if fm.get("version"):
            h = historique(text)
            rows_ver.append(f"| {fm.get('name', p.stem)} | {fm['version'].strip(chr(34))} | {', '.join(h) if h else '—'} |")
        rows_comp.append(
            f"| **{fm.get('name', p.stem)}** | {aliases} | {summary(text)} | `{rel(p)}` | {fmt_sections(sections(lines))} |"
        )
    for folder in ("foundations", "Rules"):
        for p in sorted((ROOT / folder).glob("*.md")):
            text = p.read_text(encoding="utf-8")
            lines = text.splitlines()
            title = next((l[2:] for l in lines if l.startswith("# ")), p.stem)
            secs = fmt_sections(sections(lines)) or f"fichier court : lire en entier ({len(lines)} lignes)"
            rows_other.append(f"| **{title}** | `{rel(p)}` | {secs} |")

    return "\n".join([
        "# INDEX · carte du dépôt pour les agents IA",
        "",
        "Généré par `python3 scripts/build_index.py` : ne pas modifier à la main.",
        "Chaque section est donnée avec ses lignes (`début-fin`) : lire **seulement** ces lignes du fichier.",
        "Méthode de recherche : `.claude/skills/truffe-question/SKILL.md`.",
        "",
        "## Composants et template",
        "Sections communes à toutes les fiches : Aperçu, Anatomie, En situation, Quand l'utiliser, "
        "À faire / À éviter, Propriétés, Accessibilité, puis les Spécifications (tokens, contrastes, états, règles IA).",
        "",
        "| Composant | Autres noms | Rôle | Fichier | Sections (lignes) |",
        "|---|---|---|---|---|",
        *rows_comp,
        "",
        "## Versions des composants",
        "Version actuelle de chaque composant (identique à la fin de sa description dans Figma) et mises à jour "
        "depuis 1.1, avec leur type : correctif, évolution ou rupture. Sert à `ds-compliant` pour mesurer le retard d'un fichier.",
        "",
        "| Composant | Version | Mises à jour (version · type) |",
        "|---|---|---|",
        *rows_ver,
        "",
        "## Fondations et règles",
        "",
        "| Titre | Fichier | Sections (lignes) |",
        "|---|---|---|",
        *rows_other,
        "",
        "## Tokens",
        "- Valeur d'un token dans les 4 modes : `python3 scripts/ds_lookup.py token <nom>` "
        "(sinon `tokens/theme/client.json` → `tokens/light-dark/light.json` → `tokens/primitives/primitives.json`).",
        "- Quel token pour quel usage : `Rules/01-tokens.md` et le tableau de `foundations/couleur.md`.",
        "",
    ])


if __name__ == "__main__":
    content = build()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != content:
            sys.exit("INDEX-IA.md n'est pas à jour : lancer python3 scripts/build_index.py")
        print("INDEX-IA.md à jour")
    else:
        OUT.write_text(content, encoding="utf-8")
        print(f"INDEX-IA.md écrit ({content.count(chr(10))} lignes)")
