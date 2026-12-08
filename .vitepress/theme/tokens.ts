// Lecture des tokens du dépôt (tokens/*.json, générés depuis Figma) pour les pages Fondations.
// Rien n'est saisi à la main ici : tout vient des fichiers exportés par scripts/build_tokens_from_figma.py.
import primitives from '../../tokens/primitives/primitives.json'
import light from '../../tokens/light-dark/light.json'
import dark from '../../tokens/light-dark/dark.json'
import client from '../../tokens/theme/client.json'
import petSitter from '../../tokens/theme/pet-sitter.json'
import desktop from '../../tokens/responsive/desktop.json'
import mobile from '../../tokens/responsive/mobile.json'
import typography from '../../tokens/styles/typography.json'
import effects from '../../tokens/styles/effects.json'

export type Token = { path: string; value: any; type?: string; scopes: string[]; css?: string }

// Aplatit un fichier DTCG : { 'color.bg.canvas': Token }
function flatten(obj: any, prefix: string[] = [], out: Record<string, Token> = {}) {
  for (const [k, v] of Object.entries<any>(obj)) {
    if (k.startsWith('$')) continue
    if (v && typeof v === 'object' && '$value' in v) {
      const fig = v.$extensions?.['com.figma'] ?? {}
      out[[...prefix, k].join('.')] = { path: [...prefix, k].join('/'), value: v.$value, type: v.$type, scopes: fig.scopes ?? [], css: fig.codeSyntax }
    } else if (v && typeof v === 'object') flatten(v, [...prefix, k], out)
  }
  return out
}

const P = flatten(primitives)
export const sets = {
  primitives: P,
  lightDark: { Light: flatten(light), Dark: flatten(dark) },
  theme: { Client: flatten(client), 'Pet sitter': flatten(petSitter) },
  responsive: { Desktop: flatten(desktop), Mobile: flatten(mobile) },
}
export const typo = flatten(typography)
export const shadows = flatten(effects)

const ref = (v: any) => (typeof v === 'string' && /^\{[^}]+\}$/.test(v) ? v.slice(1, -1) : null)

// Résout une valeur à travers une pile de couches (la dernière gagne), en gardant la chaîne d'alias.
export function resolve(value: any, layers: Record<string, Token>[]): { value: any; chain: string[] } {
  const chain: string[] = []
  let v = value
  for (let i = 0; i < 10; i++) {
    const r = ref(v)
    if (!r) break
    chain.push(r.replace(/\./g, '/'))
    const t = [...layers].reverse().map((l) => l[r]).find(Boolean)
    if (!t) break
    v = t.value
  }
  return { value: v, chain }
}

export const colorModes = [
  { label: 'Light · Client', ld: 'Light', theme: 'Client' },
  { label: 'Light · Pet sitter', ld: 'Light', theme: 'Pet sitter' },
  { label: 'Dark · Client', ld: 'Dark', theme: 'Client' },
  { label: 'Dark · Pet sitter', ld: 'Dark', theme: 'Pet sitter' },
] as const

// Tokens d'un préfixe (ex. 'color.bg', 'space') dans une collection, dans l'ordre du fichier.
export function list(set: Record<string, Token>, prefix: string) {
  return Object.entries(set).filter(([k]) => k === prefix || k.startsWith(prefix + '.')).map(([k, t]) => ({ key: k, ...t }))
}

// Couleur d'un token Thème : Thème → Light & Dark Mode → Primitives.
export function themeColor(key: string, ld: 'Light' | 'Dark', theme: 'Client' | 'Pet sitter') {
  const t = sets.theme[theme][key]
  return resolve(t.value, [P, sets.lightDark[ld], sets.theme[theme]])
}

export function responsive(key: string, mode: 'Desktop' | 'Mobile') {
  const t = sets.responsive[mode][key]
  return t ? resolve(t.value, [P, sets.responsive[mode]]) : { value: undefined, chain: [] }
}

export const px = (v: any) => (typeof v === 'number' ? v : parseFloat(String(v)))

// Lisibilité d'un texte posé sur une couleur (pour écrire les valeurs dans les pastilles).
export function onColor(hex: string) {
  const h = hex.replace('#', '').slice(0, 6)
  const [r, g, b] = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4))
  return 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.4 ? '#1e1640' : '#ffffff'
}
