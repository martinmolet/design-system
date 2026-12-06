// Télécharge, depuis l'API Figma, une image de chaque composant (uniquement le nœud, sans la page)
// dans public/figma/<slug>.png. Utilisé par la GitHub Action avant la génération du site.
// Nécessite la variable d'environnement FIGMA_TOKEN (jeton personnel Figma, lecture seule).
import fs from 'node:fs'
import path from 'node:path'

const root = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..')
const cfg = JSON.parse(fs.readFileSync(path.join(root, '.vitepress/figma-images.json'), 'utf8'))
const token = process.env.FIGMA_TOKEN
const outDir = path.join(root, 'public/figma')
fs.mkdirSync(outDir, { recursive: true })

// Image de remplacement (1 × 1 transparent) : le site se génère même sans jeton.
const EMPTY = Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg==', 'base64')
for (const slug of Object.keys(cfg.images)) {
  const f = path.join(outDir, `${slug}.png`)
  if (!fs.existsSync(f)) fs.writeFileSync(f, EMPTY)
}

if (!token) {
  console.warn('FIGMA_TOKEN absent : images des composants non téléchargées (remplacements vides).')
  process.exit(0)
}

// Une image = un nœud. Valeur simple : nœud de la Lib ; objet { file, id } : nœud d'un autre fichier (ex. VisuelsLib).
const byFile = {}
for (const [slug, v] of Object.entries(cfg.images)) {
  const file = typeof v === 'string' ? cfg.fileKey : cfg.files[v.file]
  const id = typeof v === 'string' ? v : v.id
  ;(byFile[file] ||= []).push([slug, id])
}
for (const [file, list] of Object.entries(byFile)) {
  const ids = list.map(([, id]) => id).join(',')
  const url = `https://api.figma.com/v1/images/${file}?ids=${encodeURIComponent(ids)}&format=png&scale=${cfg.scale}`
  const res = await fetch(url, { headers: { 'X-Figma-Token': token } })
  if (!res.ok) throw new Error(`API Figma : ${res.status} ${await res.text()}`)
  const { images, err } = await res.json()
  if (err) throw new Error(`API Figma : ${err}`)
  for (const [slug, id] of list) {
    const src = images[id]
    if (!src) { console.warn(`Pas d'image pour ${slug} (${id})`); continue }
    const img = await fetch(src)
    fs.writeFileSync(path.join(outDir, `${slug}.png`), Buffer.from(await img.arrayBuffer()))
    console.log(`✓ ${slug}`)
  }
}
