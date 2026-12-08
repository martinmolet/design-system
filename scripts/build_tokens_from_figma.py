"""Génère les tokens DTCG (tokens/**) à partir d'un instantané des variables Figma.

Instantané : fichier Figma « Lib » (BmWPsJmZW8QbQfTTrdgGy2), lu le 2026-12-04 (color/bg/subtle-pressed ajouté le même jour) ; grille et layout/content/* mis à jour le 2026-12-05.
Les ID de variables Figma sont séquentiels dans l'ordre de déclaration ci-dessous.
Pour resynchroniser : relire les variables via le MCP Figma et mettre à jour les données.

Usage : python3 scripts/build_tokens_from_figma.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "tokens"

# ---------------------------------------------------------------- Primitives
SCALE = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]
PRIMITIVE_COLORS = {
    "violet": "f3eeff e6dcff d3c5fc b8a4fa 9a80f8 7b5ef7 6c4cf5 5a3be0 4a2fba 3a2591 241760",
    "ink": None,  # échelle spécifique ci-dessous
    "mint": "e8fcf5 d7fbea a9f3d6 72e8be 2bd9a0 12b886 0e946c 0d7556 0e5c45 0c4a38 052a20",
    "yellow": "fffbea fff3c4 ffe07a ffd23f f5c518 e0ac00 b88700 8f6600 6b4c00 4d3700 2e2100",
    "red": "fff1f1 ffe0e0 ffc2c2 ff9494 ff5c5c f03a3a d42222 b01a1a 8c1919 731a1a 3f0808",
}
INK = list(zip([0, 25, 50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950],
               "ffffff fdfbff fbf8ff eeeaf7 dcd6eb c4bae8 9a93b8 6e6690 5b5280 4a4170 2a2155 1e1640 140e2e".split()))
PRIMITIVE_FLOATS = [
    ("space", [0, 2, 4, 8, 12, 16, 20, 24, 32, 40, 48, 56, 64, 80, 96, 128], "dimension"),
    ("radius", [0, 4, 8, 12, 16, 24, 28, 999], "dimension"),
    ("size", [12, 16, 20, 24, 32, 36, 40, 44, 48, 52, 56, 64], "dimension"),
    ("font-size", [12, 14, 16, 18, 20, 24, 28, 32, 36, 40, 48, 64], "dimension"),
    ("line-height", [16, 20, 24, 28, 32, 36, 40, 44, 48, 56, 72], "dimension"),
    ("font-weight", [400, 600, 700], "fontWeight"),
    ("border-width", [1, 2, 3], "dimension"),
]
PRIMITIVE_FONTS = [("rubik", "Rubik"), ("nunito-sans", "Nunito Sans"), ("ibm-plex-mono", "IBM Plex Mono")]

# ---------------------------------------------------------------- Couleurs d'usage (Light | Dark)
# nom : scopes (dans Thème) : alias light : alias dark. brand/* et accent/* sont résolus par univers (table ESPACE).
SEMANTIC = """
color/bg/canvas|FRAME_FILL,SHAPE_FILL|brand/50|color/ink/950
color/bg/surface|FRAME_FILL,SHAPE_FILL|color/ink/25|color/ink/900
color/bg/surface-raised|FRAME_FILL,SHAPE_FILL|color/ink/0|color/ink/800
color/bg/subtle|FRAME_FILL,SHAPE_FILL|brand/100|brand/950
color/bg/inverse|FRAME_FILL,SHAPE_FILL|color/ink/900|color/ink/50
color/bg/brand|FRAME_FILL,SHAPE_FILL|brand/600|brand/600
color/bg/accent|FRAME_FILL,SHAPE_FILL|accent/400|accent/400
color/bg/highlight|FRAME_FILL,SHAPE_FILL|color/yellow/300|color/yellow/300
color/text/default|TEXT_FILL|color/ink/900|color/ink/50
color/text/subtle|TEXT_FILL|color/ink/600|color/ink/300
color/text/muted|TEXT_FILL|color/ink/500|color/ink/400
color/text/inverse|TEXT_FILL|color/ink/50|color/ink/900
color/text/brand|TEXT_FILL|brand/600|brand/300
color/text/on-action|TEXT_FILL|color/ink/50|color/ink/950
color/text/on-accent|TEXT_FILL|color/ink/900|color/ink/900
color/text/disabled|TEXT_FILL|color/ink/400|color/ink/600
color/text/link|TEXT_FILL|brand/600|brand/300
color/action/primary|FRAME_FILL,SHAPE_FILL|brand/600|brand/400
color/action/primary-hover|FRAME_FILL,SHAPE_FILL|brand/700|brand/300
color/action/primary-pressed|FRAME_FILL,SHAPE_FILL|brand/800|brand/200
color/action/secondary|FRAME_FILL,SHAPE_FILL|color/ink/900|color/ink/50
color/action/secondary-hover|FRAME_FILL,SHAPE_FILL|color/ink/800|color/ink/200
color/action/accent|FRAME_FILL,SHAPE_FILL|accent/400|accent/400
color/action/accent-hover|FRAME_FILL,SHAPE_FILL|accent/500|accent/300
color/action/disabled|FRAME_FILL,SHAPE_FILL|color/ink/200|color/ink/800
color/border/default|STROKE_COLOR|color/ink/200|color/ink/700
color/border/subtle|STROKE_COLOR|brand/100|color/ink/800
color/border/strong|STROKE_COLOR|color/ink/900|color/ink/100
color/border/brand|STROKE_COLOR|brand/600|brand/400
color/border/focus|STROKE_COLOR|brand/500|brand/300
color/icon/default|SHAPE_FILL|color/ink/900|color/ink/50
color/icon/subtle|SHAPE_FILL|color/ink/500|color/ink/400
color/icon/brand|SHAPE_FILL|brand/600|brand/300
color/icon/on-action|SHAPE_FILL|color/ink/50|color/ink/950
color/feedback/success|SHAPE_FILL,TEXT_FILL,STROKE_COLOR|color/mint/700|color/mint/300
color/feedback/success-bg|FRAME_FILL,SHAPE_FILL|color/mint/100|color/mint/900
color/feedback/warning|SHAPE_FILL,TEXT_FILL,STROKE_COLOR|color/yellow/700|color/yellow/300
color/feedback/warning-bg|FRAME_FILL,SHAPE_FILL|color/yellow/100|color/yellow/900
color/feedback/error|SHAPE_FILL,TEXT_FILL,STROKE_COLOR|color/red/600|color/red/400
color/feedback/error-bg|FRAME_FILL,SHAPE_FILL|color/red/100|color/red/900
color/feedback/info|SHAPE_FILL,TEXT_FILL,STROKE_COLOR|brand/600|brand/300
color/feedback/info-bg|FRAME_FILL,SHAPE_FILL|brand/100|brand/900
color/bg/subtle-pressed|FRAME_FILL,SHAPE_FILL|brand/200|brand/900|VariableID:26:8
color/data/series-1|SHAPE_FILL|brand/600|brand/300|VariableID:108:2
color/data/series-1-subtle|SHAPE_FILL|brand/300|brand/700|VariableID:108:3
color/data/series-2|SHAPE_FILL|color/yellow/600|color/yellow/400|VariableID:108:4
color/data/series-3|SHAPE_FILL|color/ink/800|color/ink/100|VariableID:108:5
color/data/track|SHAPE_FILL|color/ink/100|color/ink/800|VariableID:108:6
color/data/grid|SHAPE_FILL|color/ink/200|color/ink/700|VariableID:108:7
"""

# ---------------------------------------------------------------- Responsive (Desktop | Mobile)
# valeur : nombre brut ou alias vers un primitif
RESPONSIVE = """
layout/breakpoint|WIDTH_HEIGHT|1440|375
layout/container|WIDTH_HEIGHT|1224|343
layout/columns||12|4
layout/margin|GAP|108|space/16
layout/gutter|GAP|space/24|space/16
space/3xs|GAP|space/2|space/2
space/2xs|GAP|space/4|space/4
space/xs|GAP|space/8|space/8
space/s|GAP|space/12|space/8
space/m|GAP|space/16|space/12
space/l|GAP|space/24|space/16
space/xl|GAP|space/32|space/24
space/2xl|GAP|space/48|space/32
space/3xl|GAP|space/64|space/40
space/section|GAP|space/96|space/48
radius/none|CORNER_RADIUS|radius/0|radius/0
radius/s|CORNER_RADIUS|radius/4|radius/4
radius/m|CORNER_RADIUS|radius/8|radius/8
radius/l|CORNER_RADIUS|radius/16|radius/16
radius/xl|CORNER_RADIUS|radius/28|radius/24
radius/full|CORNER_RADIUS|radius/999|radius/999
border/width-default|STROKE_FLOAT|border-width/1|border-width/1
border/width-strong|STROKE_FLOAT|border-width/2|border-width/2
border/width-heavy|STROKE_FLOAT|border-width/3|border-width/3
control/height-s|WIDTH_HEIGHT|size/36|size/40
control/height-m|WIDTH_HEIGHT|size/44|size/48
control/height-l|WIDTH_HEIGHT|size/56|size/56
control/touch-target|WIDTH_HEIGHT|size/40|size/44
icon/size-s|WIDTH_HEIGHT|size/16|size/20
icon/size-m|WIDTH_HEIGHT|size/24|size/24
icon/size-l|WIDTH_HEIGHT|size/32|size/32
font/size/display|FONT_SIZE|font-size/64|font-size/40
font/size/h1|FONT_SIZE|font-size/48|font-size/32
font/size/h2|FONT_SIZE|font-size/36|font-size/28
font/size/h3|FONT_SIZE|font-size/24|font-size/20
font/size/body-lg|FONT_SIZE|font-size/18|font-size/18
font/size/body|FONT_SIZE|font-size/16|font-size/16
font/size/label|FONT_SIZE|font-size/14|font-size/14
font/size/caption|FONT_SIZE|font-size/14|font-size/12
font/line-height/display|LINE_HEIGHT|line-height/72|line-height/48
font/line-height/h1|LINE_HEIGHT|line-height/56|line-height/40
font/line-height/h2|LINE_HEIGHT|line-height/44|line-height/36
font/line-height/h3|LINE_HEIGHT|line-height/32|line-height/28
font/line-height/body-lg|LINE_HEIGHT|line-height/28|line-height/28
font/line-height/body|LINE_HEIGHT|line-height/24|line-height/24
font/line-height/label|LINE_HEIGHT|line-height/20|line-height/20
font/line-height/caption|LINE_HEIGHT|line-height/20|line-height/16
font/family/display|FONT_FAMILY|font-family/rubik|font-family/rubik
font/family/body|FONT_FAMILY|font-family/nunito-sans|font-family/nunito-sans
font/family/mono|FONT_FAMILY|font-family/ibm-plex-mono|font-family/ibm-plex-mono
font/weight/regular|FONT_WEIGHT|font-weight/400|font-weight/400
font/weight/semibold|FONT_WEIGHT|font-weight/600|font-weight/600
font/weight/bold|FONT_WEIGHT|font-weight/700|font-weight/700
layout/column-width|WIDTH_HEIGHT|80|73.75|VariableID:38:2
layout/content/xs|WIDTH_HEIGHT|184|163.5|VariableID:38:3
layout/content/s|WIDTH_HEIGHT|288|layout/container|VariableID:38:4
layout/content/m|WIDTH_HEIGHT|392|layout/container|VariableID:38:5
layout/content/l|WIDTH_HEIGHT|600|layout/container|VariableID:38:6
layout/content/xl|WIDTH_HEIGHT|808|layout/container|VariableID:38:7
layout/content/2xl|WIDTH_HEIGHT|1016|layout/container|VariableID:38:8
layout/content/fill|WIDTH_HEIGHT|layout/container|layout/container|VariableID:38:9
layout/content/full|WIDTH_HEIGHT|layout/breakpoint|layout/breakpoint|VariableID:38:10
device/name||Desktop|Mobile|VariableID:42:2
device/desktop-only||true|false|VariableID:42:3
device/mobile-only||false|true|VariableID:42:4
avatar/size-s|WIDTH_HEIGHT|size/32|size/32|VariableID:54:2
avatar/size-m|WIDTH_HEIGHT|size/48|size/48|VariableID:54:3
avatar/size-l|WIDTH_HEIGHT|size/64|size/64|VariableID:54:4
switch/track-width|WIDTH_HEIGHT|size/44|size/44|VariableID:54:5
switch/track-height|WIDTH_HEIGHT|size/24|size/24|VariableID:54:6
switch/thumb|WIDTH_HEIGHT|size/20|size/20|VariableID:54:7
anneau/size|WIDTH_HEIGHT|160|160|VariableID:113:167
progression/height|WIDTH_HEIGHT|8|8|VariableID:113:168
progression/gauge-size|WIDTH_HEIGHT|200|200|VariableID:113:169
"""

# ---------------------------------------------------------------- Espace (Client | Pet sitter)
# brand/accent par univers : client | pet-sitter (résolus dans Light & Dark Mode ; il n'y a plus de collection Espace)
ESPACE = """
brand/50|color/violet/50|color/mint/50
brand/100|color/violet/100|color/mint/100
brand/200|color/violet/200|color/mint/200
brand/300|color/violet/300|color/mint/300
brand/400|color/violet/400|color/mint/400
brand/500|color/violet/500|color/mint/600
brand/600|color/violet/600|color/mint/700
brand/700|color/violet/700|color/mint/800
brand/800|color/violet/800|color/mint/900
brand/900|color/violet/900|color/mint/950
brand/950|color/violet/950|color/mint/950
accent/100|color/mint/100|color/yellow/100
accent/300|color/mint/300|color/yellow/200
accent/400|color/mint/400|color/yellow/300
accent/500|color/mint/500|color/yellow/400
"""

# ---------------------------------------------------------------- Styles
TEXT_STYLES = [
    # nom, famille, taille, interlignage, graisse, approche (px), clé Figma
    ("Display", "display", "display", "display", "bold", -1, "abcedcc5d83816884e665ecba9920a3f84283704"),
    ("Heading/H1", "display", "h1", "h1", "bold", -0.5, "bdb60afc133735c7324641d54979007af7cbd1d7"),
    ("Heading/H2", "display", "h2", "h2", "bold", 0, "08978d8888e6792cabece1337fcadea070b344f5"),
    ("Heading/H3", "display", "h3", "h3", "semibold", 0, "8d809f7e0abd0d57162c3146369088b4a2e210b1"),
    ("Body/Large", "body", "body-lg", "body-lg", "regular", 0, "4e3f0e3c8437ae270cd353225c339f97c1fe0a0c"),
    ("Body/Regular", "body", "body", "body", "regular", 0, "69e3fb4eb359a4f8245d11fd216e2ecfa6ee7cc7"),
    ("Body/Bold", "body", "body", "body", "bold", 0, "5a9357869af6a2e5f9933509f0daf79e25d5db37"),
    ("Label", "body", "label", "label", "semibold", 0, "9a287f4a20e8c60af0b0f3300a973a3084633e62"),
    ("Caption", "body", "caption", "caption", "regular", 0, "d586eca77e4c5efff637e1f17b150f71d361766e"),
    ("Overline", "mono", "caption", "caption", "semibold", 2, "0db6fb76b36cc6a7e3f5aae2ce1ec14774e31c00"),
    ("Code", "mono", "label", "label", "regular", 0, "e75216c73ea3bffaba94291409fb56fd39f7deb2"),
]
SHADOW_COLOR = "#1e1640"  # color/ink/900
EFFECTS = [  # nom, y, flou, opacité
    ("Elevation/1", 1, 3, 0.18), ("Elevation/2", 4, 10, 0.18),
    ("Elevation/3", 10, 24, 0.22), ("Elevation/4", 20, 48, 0.28),
]

GRIDS = [  # nom, type, alignement, variables liées (colonnes, marge, gouttière), clé Figma
    ("Grille/Colonnes", "columns", "stretch", "layout/columns", "layout/margin", "layout/gutter",
     "e2900737ad31bbcdbe3ca7ea72c001f47b373f58"),
]

# ================================================================= Génération
def css_var(name):
    return "var(--" + name.replace("/", "-") + ")"


def ref(name):
    return "{" + name.replace("/", ".") + "}"


def put(doc, name, leaf):
    node = doc
    parts = name.split("/")
    for p in parts[:-1]:
        node = node.setdefault(p, {})
    node[parts[-1]] = leaf


class Collection:
    def __init__(self, name, cid, first_var_id, modes):
        self.name, self.cid, self.modes = name, cid, modes
        self.prefix, self.next = first_var_id
        self.docs = {m: {} for m in modes}

    def add(self, name, typ, values, scopes=(), vid=None, code=True):
        if vid is None:  # ID séquentiel ; sinon ID explicite (variable ajoutée plus tard)
            vid = f"VariableID:{self.prefix}:{self.next}"
            self.next += 1
        for mode, value in zip(self.modes, values):
            put(self.docs[mode], name, {
                "$value": value,
                "$type": typ,
                "$extensions": {"com.figma": {
                    "variableId": vid, "collection": self.name, "mode": mode,
                    "scopes": list(scopes), **({"codeSyntax": css_var(name)} if code else {})}},
            })


def typ_of(name):
    if name.startswith(("color", "brand", "accent")):
        return "color"
    if "family" in name:
        return "fontFamily"
    if "weight" in name:
        return "fontWeight"
    if name == "layout/columns":
        return "number"
    if name == "device/name":
        return "string"
    if name.startswith("device/"):
        return "boolean"
    return "dimension"


def value_of(name, raw):
    t0 = typ_of(name)
    if t0 == "string":
        return raw
    if t0 == "boolean":
        return raw == "true"
    if not raw[0].isdigit():
        return ref(raw)
    t = typ_of(name)
    return int(raw) if t == "number" else raw + "px"


def build():
    out = {}

    prim = Collection("Primitives", "VariableCollectionId:3:2", (3, 3), ["Valeur"])
    for fam, hexes in PRIMITIVE_COLORS.items():
        pairs = INK if fam == "ink" else zip(SCALE, hexes.split())
        for step, h in pairs:
            prim.add(f"color/{fam}/{step}", "color", ["#" + h])
    for group, steps, typ in PRIMITIVE_FLOATS:
        for s in steps:
            prim.add(f"{group}/{s}", typ, [s if typ == "fontWeight" else f"{s}px"])
    for key, family in PRIMITIVE_FONTS:
        prim.add(f"font-family/{key}", "fontFamily", [family])
    assert prim.next == 128, prim.next  # dernier ID primitif = 3:127
    out["primitives/primitives.json"] = prim.docs["Valeur"]

    # Light & Dark Mode : une ligne par univers (client, puis pet-sitter juste dessous), alias vers les primitives.
    # Aucun scope : ces tokens ne s'appliquent pas aux calques, ils alimentent la collection Thème.
    brand = {}
    for line in ESPACE.strip().splitlines():
        name, client, sitter = line.split("|")
        brand[name] = {"client": client, "pet-sitter": sitter}
    prim_of = lambda alias, uni: brand[alias][uni] if alias in brand else alias

    ld = Collection("Light & Dark Mode", "VariableCollectionId:3:128", (3, 129), ["Light", "Dark"])
    theme = Collection("Thème", "VariableCollectionId:4:2", (4, 3), ["Client", "Pet sitter"])
    for i, line in enumerate(SEMANTIC.strip().splitlines()):
        name, scopes, light, dark, *vid = line.split("|")
        ld.add(f"{name}/client", "color", [ref(prim_of(light, "client")), ref(prim_of(dark, "client"))],
               (), vid[0] if vid else None, code=False)
        ld.add(f"{name}/pet-sitter", "color", [ref(prim_of(light, "pet-sitter")), ref(prim_of(dark, "pet-sitter"))],
               (), f"VariableID:115:{167 + 2 * i}", code=False)
        theme.add(name, "color", [ref(f"{name}/client"), ref(f"{name}/pet-sitter")],
                  scopes.split(","), f"VariableID:115:{168 + 2 * i}")
    assert ld.next == 171, ld.next
    out["light-dark/light.json"] = ld.docs["Light"]
    out["light-dark/dark.json"] = ld.docs["Dark"]
    out["theme/client.json"] = theme.docs["Client"]
    out["theme/pet-sitter.json"] = theme.docs["Pet sitter"]

    resp = Collection("Responsive", "VariableCollectionId:3:171", (3, 172), ["Desktop", "Mobile"])
    for line in RESPONSIVE.strip().splitlines():
        name, scopes, desk, mob, *vid = line.split("|")
        resp.add(name, typ_of(name), [value_of(name, desk), value_of(name, mob)],
                 [s for s in scopes.split(",") if s], vid[0] if vid else None)
    assert resp.next == 225, resp.next
    out["responsive/desktop.json"] = resp.docs["Desktop"]
    out["responsive/mobile.json"] = resp.docs["Mobile"]

    typo = {}
    for name, fam, size, lh, weight, ls, key in TEXT_STYLES:
        put(typo, name, {
            "$type": "typography",
            "$value": {
                "fontFamily": ref(f"font/family/{fam}"),
                "fontSize": ref(f"font/size/{size}"),
                "fontWeight": ref(f"font/weight/{weight}"),
                "lineHeight": ref(f"font/line-height/{lh}"),
                "letterSpacing": f"{ls}px",
            },
            "$extensions": {"com.figma": {"styleName": name, "styleKey": key}},
        })
    out["styles/typography.json"] = {"typography": typo}

    shadows = {}
    for name, y, blur, alpha in EFFECTS:
        put(shadows, name.lower(), {
            "$type": "shadow",
            "$value": {"color": SHADOW_COLOR + format(round(alpha * 255), "02x"),
                       "offsetX": "0px", "offsetY": f"{y}px", "blur": f"{blur}px", "spread": "0px"},
            "$extensions": {"com.figma": {"styleName": name}},
        })
    out["styles/effects.json"] = shadows

    # Grilles : pas de type DTCG standard ; les valeurs suivent le mode Responsive par les variables liées.
    grids = {}
    for name, pattern, align, count, offset, gutter, key in GRIDS:
        put(grids, name.lower(), {
            "$type": "grid",
            "$value": {"pattern": pattern, "alignment": align,
                       "count": ref(count), "offset": ref(offset), "gutter": ref(gutter)},
            "$extensions": {"com.figma": {"styleName": name, "styleKey": key}},
        })
    out["styles/grids.json"] = grids

    manifest = {
        "$description": "Correspondance collections/modes Figma → fichiers de tokens. "
                        "Les composants n'utilisent que Thème (couleurs) et Responsive (dimensions). "
                        "Pour un écran : primitives + 1 mode Light & Dark Mode + 1 mode Thème + 1 mode Responsive + styles. "
                        "Light & Dark Mode et Thème sont deux jeux distincts : ne pas les fusionner dans un même arbre.",
        "source": {"figmaFileKey": "BmWPsJmZW8QbQfTTrdgGy2", "snapshot": "2026-12-08"},
        "resolutionOrder": ["Primitives", "Light & Dark Mode", "Thème", "Responsive", "Styles"],
        "collections": [
            {"name": "Primitives", "figmaId": prim.cid, "role": "Valeurs brutes, masquées",
             "modes": {"Valeur": "primitives/primitives.json"}},
            {"name": "Light & Dark Mode", "figmaId": ld.cid, "role": "Couleurs d'usage par univers, clair/sombre ; sans scope",
             "modes": {"Light": "light-dark/light.json", "Dark": "light-dark/dark.json"}},
            {"name": "Thème", "figmaId": theme.cid, "role": "Seule collection de couleurs appliquée aux calques ; un mode par univers",
             "modes": {"Client": "theme/client.json", "Pet sitter": "theme/pet-sitter.json"}},
            {"name": "Responsive", "figmaId": resp.cid, "role": "Espacements, tailles, typo selon le support",
             "modes": {"Desktop": "responsive/desktop.json", "Mobile": "responsive/mobile.json"}},
            {"name": "Styles", "files": ["styles/typography.json", "styles/effects.json", "styles/grids.json"]},
        ],
    }
    out["manifest.json"] = manifest

    for rel, doc in out.items():
        p = ROOT / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print("écrit", p.relative_to(ROOT.parent))


if __name__ == "__main__":
    build()
