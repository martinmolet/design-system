import { defineConfig } from 'vitepress'
import fs from 'node:fs'
import path from 'node:path'

const root = path.resolve(__dirname, '..')

// Titre d'une fiche : `name` ou `title` du frontmatter, sinon le nom du fichier.
function titleOf(file: string): string {
  const src = fs.readFileSync(path.join(root, file), 'utf8')
  const m = src.match(/^---[\s\S]*?^(?:name|title):\s*(.+)$/m)
  return m ? m[1].trim().replace(/^["']|["']$/g, '') : path.basename(file, '.md')
}

// Liste des fiches d'un dossier (un sous-dossier par élément, ou des fichiers à plat).
function items(dir: string) {
  const abs = path.join(root, dir)
  const out: { text: string; link: string }[] = []
  for (const e of fs.readdirSync(abs, { withFileTypes: true })) {
    if (e.name.startsWith('_') || e.name === 'README.md') continue
    if (e.isDirectory()) {
      const f = path.join(dir, e.name, `${e.name}.md`)
      if (fs.existsSync(path.join(root, f))) out.push({ text: titleOf(f), link: '/' + f.replace(/\.md$/, '') })
    } else if (e.name.endsWith('.md')) {
      const f = path.join(dir, e.name)
      out.push({ text: titleOf(f), link: '/' + f.replace(/\.md$/, '') })
    }
  }
  return out.sort((a, b) => a.text.localeCompare(b.text, 'fr'))
}

export default defineConfig({
  lang: 'fr-FR',
  title: 'Truffe · Design system',
  description: "Design system de l'application de pet sitting Truffe (espaces Client et Pet sitter).",
  base: '/design-system/',
  cleanUrls: true,
  lastUpdated: true,
  ignoreDeadLinks: true,
  // Fichiers destinés aux agents IA ou techniques : pas de page publique.
  srcExclude: ['CLAUDE.md', 'AGENTS.md', 'INDEX-IA.md', '.claude/**', 'benchmark/**', 'dist/**', 'tokens/**', 'scripts/**', 'node_modules/**', '**/_template/**'],
  rewrites: {
    'README.md': 'a-propos.md',
    'components/README.md': 'components/index.md',
    'templates/README.md': 'templates/index.md',
    'patterns/README.md': 'patterns/index.md',
    'Rules/README.md': 'Rules/index.md',
  },
  themeConfig: {
    nav: [
      { text: 'Démarrer', link: '/presentation' },
      { text: 'Fondations', link: '/foundations/themes' },
      { text: 'Composants', link: '/components/' },
      { text: 'Patterns', link: '/patterns/' },
      { text: 'Templates', link: '/templates/' },
      { text: 'Nouveautés', link: '/CHANGELOG' },
      { text: 'Figma', link: 'https://www.figma.com/design/BmWPsJmZW8QbQfTTrdgGy2/Lib' },
    ],
    sidebar: [
      { text: 'Démarrer', items: [
        { text: 'Présentation', link: '/presentation' },
        { text: 'Construire un écran', link: '/demarrer' },
        { text: 'Construire un écran avec un LLM', link: '/demarrer-llm' },
        { text: 'À propos du dépôt', link: '/a-propos' },
      ] },
      { text: 'Fondations', collapsed: false, items: items('foundations') },
      { text: 'Composants', collapsed: false, items: [{ text: "Vue d'ensemble", link: '/components/' }, ...items('components')] },
      { text: 'Patterns', collapsed: false, items: [{ text: "Vue d'ensemble", link: '/patterns/' }, ...items('patterns')] },
      { text: 'Templates', collapsed: false, items: [{ text: "Vue d'ensemble", link: '/templates/' }, ...items('templates')] },
      { text: 'Règles (référence IA)', collapsed: true, items: [{ text: 'Index', link: '/Rules/' }, ...items('Rules')] },
      { text: 'Intégrations', collapsed: true, items: items('integrations') },
    ],
    socialLinks: [{ icon: 'github', link: 'https://github.com/martinmolet/design-system' }],
    search: { provider: 'local', options: { translations: { button: { buttonText: 'Rechercher', buttonAriaLabel: 'Rechercher' }, modal: { noResultsText: 'Aucun résultat pour', resetButtonTitle: 'Effacer', footer: { selectText: 'choisir', navigateText: 'naviguer', closeText: 'fermer' } } } } },
    outline: { label: 'Sur cette page', level: [2, 3] },
    docFooter: { prev: 'Page précédente', next: 'Page suivante' },
    lastUpdated: { text: 'Mis à jour le' },
    editLink: { pattern: 'https://github.com/martinmolet/design-system/edit/main/:path', text: 'Voir la source sur GitHub' },
    footer: { message: 'Source de vérité : le fichier Figma « Lib ». Ce site est généré depuis le dépôt GitHub.' },
  },
})
