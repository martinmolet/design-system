// Relevé DS Compliant, en LECTURE SEULE : ne modifie rien dans le fichier.
// À exécuter avec le MCP Figma (use_figma) sur le fichier du product designer, après avoir
// remplacé `__CFG__` ci-dessous par { "ids": ["<node-id d'une page, section ou écran>", …] }.
// Renvoie, par écran, les constats bruts ; la skill les classe par gravité.
const CFG = __CFG__

const cols = {}, vars = {}
const collectionOf = async (id) => {
  if (!(id in vars)) {
    const v = await figma.variables.getVariableByIdAsync(id)
    if (!v) { vars[id] = null } else {
      cols[v.variableCollectionId] ??= (await figma.variables.getVariableCollectionByIdAsync(v.variableCollectionId))?.name ?? '?'
      vars[id] = { name: v.name, collection: cols[v.variableCollectionId] }
    }
  }
  return vars[id]
}
const nearestInstance = (n) => { for (let p = n.parent; p; p = p.parent) if (p.type === 'INSTANCE') return p; return null }
const versionOf = (main) => {
  const owner = main.parent?.type === 'COMPONENT_SET' ? main.parent : main
  const m = /Version (\d+(?:\.\d+)*)\s*$/.exec(owner.description || '')
  return { name: owner.name, version: m ? m[1] : null }
}
const PLACEHOLDERS = new Set(['Label', 'Titre', 'AB', 'Valeur', 'Description', 'Texte'])

async function screen(root) {
  const out = { id: root.id, name: root.name, template: null, constats: [], versions: {},
    couverture: { elementsDS: 0, elementsHorsDS: 0, valeursLiees: 0, valeursEnDur: 0 } }
  const add = (type, node, detail) => out.constats.push({ type, id: node.id, nom: node.name, detail })

  // L'écran : une instance de Template/Page posée sur le canevas, modes réglés dessus.
  // Cas fréquent à signaler : une frame qui entoure l'instance du template.
  const inner = root.type === 'FRAME' && root.children.length === 1 && root.children[0].type === 'INSTANCE' ? root.children[0] : null
  const tplNode = root.type === 'INSTANCE' ? root : inner
  const tpl = tplNode && (await tplNode.getMainComponentAsync())
  out.template = {
    estTemplate: !!tpl && versionOf(tpl).name === 'Template/Page',
    dansUneFrame: !!inner || (root.parent && root.parent.type !== 'PAGE' && root.parent.type !== 'SECTION'),
    modesSurLeTemplate: tplNode ? Object.keys(tplNode.explicitVariableModes || {}).length : 0,
  }

  const checkPaints = async (node, key) => {
    const paints = node[key]
    if (!Array.isArray(paints)) return
    for (const p of paints) {
      if (p.visible === false || p.type !== 'SOLID') continue
      const id = p.boundVariables?.color?.id
      if (!id) { out.couverture.valeursEnDur++; add('couleur-en-dur', node, key); continue }
      const v = await collectionOf(id)
      if (v && v.collection !== 'Thème') { out.couverture.valeursEnDur++; add('couleur-hors-theme', node, `${v.name} (${v.collection})`) }
      else out.couverture.valeursLiees++
    }
  }
  const checkDims = (node) => {
    const b = node.boundVariables || {}
    const dims = []
    if (node.layoutMode && node.layoutMode !== 'NONE') {
      dims.push(['itemSpacing', node.itemSpacing], ['paddingLeft', node.paddingLeft], ['paddingRight', node.paddingRight],
        ['paddingTop', node.paddingTop], ['paddingBottom', node.paddingBottom])
    }
    if (typeof node.cornerRadius === 'number') dims.push(['topLeftRadius', node.cornerRadius])
    for (const [k, v] of dims) {
      if (!v) continue
      if (b[k]) out.couverture.valeursLiees++
      else { out.couverture.valeursEnDur++; add('dimension-en-dur', node, `${k} = ${v}`) }
    }
    if (node.layoutSizingHorizontal === 'FIXED' && node.type === 'FRAME' && !b.width && node.parent?.type !== 'PAGE') add('largeur-fixe', node, `${Math.round(node.width)} px`)
  }

  async function walk(node) {
    if (node.type === 'INSTANCE') {
      const main = await node.getMainComponentAsync()
      const owner = main ? versionOf(main) : { name: '?', version: null }
      if (main && main.remote) {
        out.couverture.elementsDS++
        out.versions[owner.name] ??= { version: owner.version, instances: 0 }
        out.versions[owner.name].instances++
        if (owner.name === 'Button') {
          const t = Object.entries(node.componentProperties).find(([k]) => k.split('#')[0] === 'Type')
          if (t && t[1].value === 'Primary') add('primary', node, '')
        }
        if (/Placeholder/.test(owner.name)) add('placeholder', node, owner.name)
      } else if (/^Local\//.test(owner.name)) { add('composant-local', node, owner.name); out.couverture.elementsHorsDS++ }
      else { add('composant-hors-lib', node, owner.name); out.couverture.elementsHorsDS++ }
      // Le contenu posé dans les slots appartient à l'écran : on le vérifie aussi.
      for (const s of node.findAll(n => n.type === 'SLOT' && nearestInstance(n) === node)) for (const c of s.children) await walk(c)
      for (const t of node.findAllWithCriteria({ types: ['TEXT'] })) {
        if (nearestInstance(t) && PLACEHOLDERS.has(t.characters.trim())) {
          let inSlot = false; for (let p = t.parent; p && p !== node; p = p.parent) if (p.type === 'SLOT') inSlot = true
          if (!inSlot) add('texte-neutre', t, t.characters.trim())
        }
      }
      return
    }
    if (node.detachedInfo) add('detache', node, node.detachedInfo.type === 'library' ? 'instance de la Lib détachée' : 'instance locale détachée')
    if (node.type === 'COMPONENT' || node.type === 'COMPONENT_SET') add(/^Local\//.test(node.name) ? 'composant-local' : 'composant-cree-dans-l-ecran', node, '')
    if (node.type === 'TEXT') {
      out.couverture.elementsHorsDS++
      if (!node.textStyleId) add('texte-sans-style', node, node.characters.slice(0, 40))
      if (PLACEHOLDERS.has(node.characters.trim())) add('texte-neutre', node, node.characters.trim())
    } else if (['RECTANGLE', 'ELLIPSE', 'VECTOR', 'LINE', 'POLYGON', 'STAR', 'BOOLEAN_OPERATION'].includes(node.type)) {
      out.couverture.elementsHorsDS++; add('forme-dessinee', node, node.type)
    }
    if (node.type === 'GROUP') add('groupe', node, '')
    if ('layoutPositioning' in node && node.layoutPositioning === 'ABSOLUTE') add('position-absolue', node, '')
    await checkPaints(node, 'fills'); await checkPaints(node, 'strokes')
    if (node.type === 'FRAME' || node.type === 'COMPONENT') checkDims(node)
    if ('children' in node) for (const c of node.children) await walk(c)
  }
  if (root.type === 'INSTANCE') await walk(root)
  else { await checkPaints(root, 'fills'); checkDims(root); if ('children' in root) for (const c of root.children) await walk(c) }
  return out
}

// Les écrans : les enfants directs d'une page ou d'une section, ou les nœuds donnés.
const screens = []
for (const id of CFG.ids) {
  const n = await figma.getNodeByIdAsync(id)
  if (!n) { screens.push({ id, introuvable: true }); continue }
  if (n.type === 'PAGE') { await figma.setCurrentPageAsync(n); for (const c of n.children) screens.push(c) }
  else if (n.type === 'SECTION') for (const c of n.children) screens.push(c)
  else screens.push(n)
}
const result = []
for (const s of screens) result.push(!s.type ? s : await screen(s))
for (const r of result) if (r.constats && r.constats.length > 60) { r.constatsTronques = r.constats.length; r.constats = r.constats.slice(0, 60) }
return { ecrans: result }
