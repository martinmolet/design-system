// Planche de visuels d'un composant dans VisuelsLib (fichier QERs82hmX20XmHnvA3FxeP),
// sur le modèle de la planche Button : en-tête, aperçu, anatomie avec repères numérotés,
// à faire / à éviter, en situation. À exécuter avec le MCP Figma (use_figma), après avoir
// remplacé `__CFG__` ci-dessous par la configuration du composant
// (voir scripts/figma/visuels/*.json). Le script renvoie les identifiants des cadres
// « Visuel · … » à reporter dans .vitepress/figma-images.json.
const CFG = __CFG__

// Modèles pris sur la planche Button (styles, variables et polices déjà en place).
const SRC = { board: '8:929', head: '8:930', apercu: '8:934', anatCard: '8:947', anatRow: '8:962',
  faireCard: '8:7015', faireV: '8:7022', situV: '8:7093', situCard: '8:7090',
  rep: '15:1924', trait: '15:1926', point: '15:1927' }
const get = async (id) => { const n = await figma.getNodeByIdAsync(id); if (!n) throw new Error('Modèle introuvable : ' + id); return n }
const loadFonts = async (root) => {
  const texts = root.type === 'TEXT' ? [root] : root.findAllWithCriteria({ types: ['TEXT'] })
  const seen = new Set()
  for (const t of texts) for (const f of t.getRangeAllFontNames(0, t.characters.length)) {
    const k = f.family + '|' + f.style; if (!seen.has(k)) { seen.add(k); await figma.loadFontAsync(f) }
  }
}
const setText = async (node, value) => { await loadFonts(node); node.characters = value }
const textsOf = (n) => n.findAllWithCriteria({ types: ['TEXT'] })

// Page : créée si absente, placée avant Template/Page.
let page = figma.root.children.find(p => p.name === CFG.page)
if (!page) {
  page = figma.createPage(); page.name = CFG.page
  const tpl = figma.root.children.findIndex(p => p.name === 'Template/Page')
  if (tpl >= 0) figma.root.insertChild(tpl, page)
}
await figma.setCurrentPageAsync(page)
for (const old of page.children.filter(n => n.name === CFG.page + ' · Visuels')) old.remove()

// Instances de la Lib.
const keys = {}
const instanceOf = async (spec) => {
  let main
  if (spec.set) { const s = keys[spec.key] ||= await figma.importComponentSetByKeyAsync(spec.key); main = s.defaultVariant }
  else main = keys[spec.key] ||= await figma.importComponentByKeyAsync(spec.key)
  const inst = main.createInstance()
  await loadFonts(inst)
  if (spec.props) {
    const defs = inst.componentProperties, props = {}
    for (const [k, v] of Object.entries(spec.props)) {
      const full = Object.keys(defs).find(d => d === k || d.split('#')[0] === k)
      if (!full) throw new Error(`Propriété ${k} absente de ${main.name}`)
      props[full] = v
    }
    inst.setProperties(props)
    await loadFonts(inst)
  }
  // Sous-éléments : { "Calque > Sous-calque#index": { props: {...}, text: "...", visible: bool, arc: [début°, fin°] } }
  for (const [path, ch] of Object.entries(spec.children || {})) {
    let n = inst
    for (const name of path.split(' > ')) {
      const [base, idx] = name.split('#')
      const list = 'children' in n ? n.children.filter(c => c.name === base) : []
      n = list[Number(idx || 0)]
      if (!n) throw new Error(`Calque ${path} introuvable dans ${main.name}`)
    }
    if (ch.retirer) { n.remove(); continue }
    if (ch.visible !== undefined) n.visible = ch.visible
    if (ch.text !== undefined && n.type === 'TEXT') await setText(n, ch.text)
    if (ch.props && n.type === 'INSTANCE') {
      await loadFonts(n)
      const defs = n.componentProperties, props = {}
      for (const [k, v] of Object.entries(ch.props)) {
        const full = Object.keys(defs).find(d => d === k || d.split('#')[0] === k)
        if (!full) throw new Error(`Propriété ${k} absente de ${path}`)
        props[full] = v
      }
      n.setProperties(props)
    }
    if (ch.arc && n.type === 'ELLIPSE') {
      const r = d => (d - 90) * Math.PI / 180 // 0° = midi, sens horaire
      n.arcData = { startingAngle: r(ch.arc[0]), endingAngle: r(ch.arc[1]), innerRadius: n.arcData.innerRadius }
    }
    if (ch.fillVariable && 'fills' in n) {
      const v = await figma.variables.importVariableByKeyAsync(ch.fillVariable)
      n.fills = [figma.variables.setBoundVariableForPaint({ type: 'SOLID', color: { r: 0, g: 0, b: 0 } }, 'color', v)]
    }
  }
  // Slots : { "Contenu": { vider: true, items: [ ... ] } }
  for (const [name, sl] of Object.entries(spec.slots || {})) {
    const slot = inst.findAllWithCriteria({ types: ['SLOT'] }).find(s => s.name === name)
    if (!slot) throw new Error(`Slot ${name} absent de ${main.name}`)
    if (sl.vider) for (const c of [...slot.children]) c.remove()
    for (const it of sl.items || []) {
      const child = await build(it); slot.appendChild(child)
      if (it.remplir) child.layoutSizingHorizontal = 'FILL'
    }
  }
  if (spec.largeur === 'contenu' && inst.layoutMode !== 'NONE') inst.layoutSizingHorizontal = 'HUG'
  return inst
}
const build = async (spec) => {
  if (spec.key) return instanceOf(spec)
  const row = figma.createAutoLayout(spec.direction || 'VERTICAL', { name: spec.name || 'Frame', itemSpacing: spec.gap ?? 16 })
  row.fills = []
  for (const c of spec.items) row.appendChild(await build(c))
  return row
}
const shell = async (srcId, name) => {
  const s = (await get(srcId)).clone(); s.name = name
  for (const c of [...s.children]) c.remove()
  return s
}

// Modes : { "Thème": "Pet sitter" } réglés sur un cadre, collections de la Lib.
const setModes = async (node, modes) => {
  if (!modes) return
  const libs = await figma.teamLibrary.getAvailableLibraryVariableCollectionsAsync()
  for (const [colName, modeName] of Object.entries(modes)) {
    const lib = libs.find(l => l.libraryName === 'Lib' && l.name === colName)
    if (!lib) throw new Error('Collection ' + colName + ' introuvable dans la Lib')
    const [first] = await figma.teamLibrary.getVariablesInLibraryCollectionAsync(lib.key)
    const v = await figma.variables.importVariableByKeyAsync(first.key)
    const col = await figma.variables.getVariableCollectionByIdAsync(v.variableCollectionId)
    const mode = col.modes.find(m => m.name === modeName)
    if (!mode) throw new Error('Mode ' + modeName + ' absent de ' + colName)
    node.setExplicitVariableModeForCollection(col, mode.modeId)
  }
}

// Planche.
const srcBoard = await get(SRC.board)
const board = figma.createAutoLayout('VERTICAL', { name: CFG.page + ' · Visuels', itemSpacing: srcBoard.itemSpacing })
board.paddingTop = board.paddingBottom = srcBoard.paddingTop; board.paddingLeft = board.paddingRight = srcBoard.paddingLeft
board.fills = srcBoard.fills
page.appendChild(board); board.x = 0; board.y = 0

// En-tête.
const head = (await get(SRC.head)).clone(); board.appendChild(head)
const [kind, title, intro] = textsOf(head)
await setText(title, CFG.titre)
await setText(intro, CFG.intro + ' Visuels de documentation : ne pas utiliser ces cadres dans les maquettes.')

// Aperçu.
const apercu = await shell(SRC.apercu, 'Visuel · Aperçu'); board.appendChild(apercu)
apercu.appendChild(await build(CFG.apercu))

// Anatomie : texte, puis visuel avec repères.
const anatCard = (await get(SRC.anatCard)).clone(); board.appendChild(anatCard)
const rowModel = anatCard.findOne(n => n.type === 'FRAME' && n.children.length === 2 && n.children[0].type === 'TEXT' && n.children[0].characters === '1')
const list = rowModel.parent
for (const r of [...list.children]) if (r !== rowModel) r.remove()
for (let i = 0; i < CFG.anatomie.length; i++) {
  const r = i === 0 ? rowModel : rowModel.clone()
  if (i > 0) list.appendChild(r)
  await setText(r.children[0], String(i + 1)); await setText(r.children[1], CFG.anatomie[i].texte)
}

const M = 112 // marge autour du composant pour les repères
const anat = figma.createFrame(); anat.name = 'Visuel · Anatomie'; anat.fills = []
board.appendChild(anat)
const stage = figma.createAutoLayout('VERTICAL', { name: 'Composants', itemSpacing: 48 }); stage.fills = []
for (const s of CFG.anatomieVisuels) stage.appendChild(await build(s))
anat.appendChild(stage)
anat.resize(stage.width + 2 * M, stage.height + 2 * M); stage.x = M; stage.y = M
const repM = await get(SRC.rep), traitM = await get(SRC.trait), pointM = await get(SRC.point)
const abs = anat.absoluteTransform
for (let i = 0; i < CFG.anatomie.length; i++) {
  const a = CFG.anatomie[i]
  let n = stage.children[a.visuel || 0]
  for (const name of a.cible.split(' > ')) {
    const [base, idx] = name.split('#')
    const next = 'children' in n ? n.children.filter(c => c.name === base)[Number(idx || 0)] : null
    if (!next) throw new Error(`Cible d'anatomie ${a.cible} introuvable`)
    n = next
  }
  const bb = n.absoluteBoundingBox
  const tx = bb.x - abs[0][2] + bb.width * (a.fx ?? 0.5), ty = bb.y - abs[1][2] + bb.height * (a.fy ?? 0.5)
  const rep = repM.clone(), trait = traitM.clone(), pt = pointM.clone()
  for (const x of [trait, pt, rep]) anat.appendChild(x)
  rep.name = 'Repère ' + (i + 1); trait.name = 'Trait ' + (i + 1); pt.name = 'Point ' + (i + 1)
  await setText(rep.children[0], String(i + 1))
  pt.x = tx - 4; pt.y = ty - 4
  const side = a.cote || 'left'
  if (side === 'left' || side === 'right') {
    const rx = side === 'left' ? 14 : anat.width - 42
    rep.x = rx; rep.y = ty - 14
    const x0 = side === 'left' ? rx + 28 : tx, x1 = side === 'left' ? tx : rx
    trait.resize(Math.max(1, x1 - x0), 2); trait.x = x0; trait.y = ty - 1
  } else {
    const ry = side === 'top' ? 14 : anat.height - 42
    rep.x = tx - 14; rep.y = ry
    const y0 = side === 'top' ? ry + 28 : ty, y1 = side === 'top' ? ty : ry
    trait.resize(2, Math.max(1, y1 - y0)); trait.x = tx - 1; trait.y = y0
  }
}

// À faire / À éviter.
const faireCard = (await get(SRC.faireCard)).clone(); board.appendChild(faireCard)
const ft = textsOf(faireCard) // titre, ✓ titre, ✓ texte, ✕ titre, ✕ texte
await setText(ft[1], '✓ À faire : ' + CFG.aFaire.titre); await setText(ft[2], CFG.aFaire.texte)
await setText(ft[3], '✕ À éviter : ' + CFG.aEviter.titre); await setText(ft[4], CFG.aEviter.texte)
const faire = await shell(SRC.faireV, 'Visuel · À faire'); board.appendChild(faire)
faire.appendChild(await build(CFG.aFaire.visuel))
const eviter = await shell(SRC.faireV, 'Visuel · À éviter'); board.appendChild(eviter)
eviter.appendChild(await build(CFG.aEviter.visuel))

// En situation.
const situ = await shell(SRC.situV, 'Visuel · En situation'); board.appendChild(situ)
situ.appendChild(await build(CFG.situation.visuel))
await setModes(situ, CFG.situation.modes)
const situCard = (await get(SRC.situCard)).clone(); board.appendChild(situCard)
await setText(textsOf(situCard)[1], CFG.situation.texte)

return {
  page: page.id, board: board.id,
  images: { [CFG.slug + '-anatomie']: anat.id, [CFG.slug + '-a-faire']: faire.id, [CFG.slug + '-a-eviter']: eviter.id, [CFG.slug + '-en-situation']: situ.id },
  apercu: apercu.id
}
