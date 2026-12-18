#!/usr/bin/env python3
"""Recherche ciblée dans le design system, pour répondre vite sans lire toute la doc.

  python3 scripts/ds_lookup.py find bouton              → fiche(s) correspondante(s) et leurs sections
  python3 scripts/ds_lookup.py section button Propriétés → le texte de cette seule section
  python3 scripts/ds_lookup.py token color/action/primary → valeur dans les 4 modes et chaîne d'alias

Sans dépendance. Lit les fiches et tokens/ du dépôt.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from build_index import frontmatter, sections  # noqa: E402


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def fiches():
    files = sorted((ROOT / "components").glob("*/*.md")) + [ROOT / "templates/page/page.md"]
    for p in files:
        if "_template" in p.parts:
            continue
        text = p.read_text(encoding="utf-8")
        fm = frontmatter(text)
        names = [fm.get("name", p.stem), p.stem] + [a.strip() for a in fm.get("aliases", "").strip("[]").split(",") if a.strip()]
        yield p, fm, names, text


def cmd_find(query):
    q = norm(query)
    hits = [(p, fm, text) for p, fm, names, text in fiches() if any(q in norm(n) or norm(n) in q for n in names)]
    if not hits:
        print(f"Aucune fiche pour « {query} ». Voir INDEX-IA.md ; si le besoin n'est pas couvert, le dire.")
        return
    for p, fm, text in hits:
        print(f"{fm.get('name')} · {p.relative_to(ROOT)}")
        for lvl, title, a, b in sections(text.splitlines()):
            print(f"  {'  ' if lvl == 3 else ''}{title} : lignes {a}-{b}")


def cmd_section(slug, title):
    t = norm(title)
    for p, fm, names, text in fiches():
        if norm(slug) not in [norm(n) for n in names]:
            continue
        lines = text.splitlines()
        for lvl, head, a, b in sections(lines):
            if t in norm(head):
                print(f"[{p.relative_to(ROOT)} lignes {a}-{b}]")
                print("\n".join(lines[a - 1:b]))
                return
        print(f"Pas de section « {title} » dans {p.relative_to(ROOT)}.")
        return
    print(f"Aucune fiche « {slug} ».")


def flat(d, prefix=""):
    out = {}
    for k, v in d.items():
        if k.startswith("$"):
            continue
        key = f"{prefix}.{k}" if prefix else k
        if isinstance(v, dict) and "$value" in v:
            out[key] = v
        elif isinstance(v, dict):
            out.update(flat(v, key))
    return out


def load(rel):
    return flat(json.loads((ROOT / "tokens" / rel).read_text(encoding="utf-8")))


def cmd_token(name):
    key = name.strip().replace("/", ".")
    prim = load("primitives/primitives.json")
    theme = {"Client": load("theme/client.json"), "Pet sitter": load("theme/pet-sitter.json")}
    ld = {"Light": load("light-dark/light.json"), "Dark": load("light-dark/dark.json")}
    resp = {"Desktop": load("responsive/desktop.json"), "Mobile": load("responsive/mobile.json")}
    ref = lambda v: str(v)[1:-1] if str(v).startswith("{") else None

    if key in theme["Client"]:
        t = theme["Client"][key]
        scopes = t.get("$extensions", {}).get("com.figma", {}).get("scopes", [])
        print(f"{name} · collection Thème · scopes : {', '.join(scopes) or 'aucun'}")
        for th in theme:
            r1 = ref(theme[th][key]["$value"])
            for m in ld:
                r2 = ref(ld[m][r1]["$value"])
                print(f"  {th} · {m} : {prim[r2]['$value']}  ({r1.replace('.', '/')} → {r2.replace('.', '/')})")
        return
    if key in resp["Desktop"]:
        def val(mode):
            v = resp[mode][key]["$value"]
            r = ref(v)
            return prim[r]["$value"] if r and r in prim else v
        print(f"{name} · collection Responsive : Desktop {val('Desktop')} · Mobile {val('Mobile')}")
        return
    if key in prim:
        print(f"{name} est une primitive ({prim[key]['$value']}) : à ne jamais appliquer directement. Utiliser un token de Thème ou de Responsive.")
        return
    close = [k.replace(".", "/") for k in list(theme["Client"]) + list(resp["Desktop"]) if norm(key.split(".")[-1]) in norm(k)]
    print(f"Token « {name} » introuvable." + (f" Proches : {', '.join(close[:8])}" if close else ""))


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == "find":
        cmd_find(" ".join(a[1:]))
    elif len(a) >= 3 and a[0] == "section":
        cmd_section(a[1], " ".join(a[2:]))
    elif len(a) == 2 and a[0] == "token":
        cmd_token(a[1])
    else:
        print(__doc__)
