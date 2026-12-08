<script setup lang="ts">
// Arborescence de pills : Primitives → Light & Dark Mode → Thème, puis le rendu dans les 4 combinaisons de modes.
// Tout est lu dans tokens/ : le schéma suit Figma dès que les tokens sont régénérés.
import { computed } from 'vue'
import { sets, onColor } from '../tokens'
const props = withDefaults(defineProps<{ token?: string }>(), { token: 'color.action.primary' })

const unref = (v: any) => String(v).replace(/^\{|\}$/g, '')
const slash = (k: string) => k.replace(/\./g, '/')
const hexOf = (k: string) => String(sets.primitives[k]?.value ?? '#000').toLowerCase()
const surface = (m: 'Light' | 'Dark') => hexOf(unref(sets.lightDark[m]['color.bg.surface.client'].value))

// Géométrie (viewBox 720 × 380)
const COL = { prim: 20, ld: 236, theme: 538 }
const W = { prim: 132, ld: 252, theme: 164 }
const LANE = { prim: [8, 156], ld: [224, 276], theme: [526, 186] }
const H = 30
const Y = { prims: [62, 104, 184, 226], ld: [83, 205], theme: 144 }

const d = computed(() => {
  const unis = [
    { label: 'Client', ref: unref(sets.theme.Client[props.token].value) },
    { label: 'Pet sitter', ref: unref(sets.theme['Pet sitter'][props.token].value) },
  ]
  const ld = unis.map((u, i) => ({
    label: u.label,
    name: slash(u.ref),
    y: Y.ld[i],
    prims: (['Light', 'Dark'] as const).map((m, j) => {
      const p = unref(sets.lightDark[m][u.ref].value)
      return { mode: m, name: slash(p).replace(/^color\//, ''), hex: hexOf(p), y: Y.prims[i * 2 + j] }
    }),
  }))
  const result = ld.flatMap((r) => r.prims.map((p) => ({ theme: r.label, mode: p.mode, hex: p.hex, bg: surface(p.mode) })))
  return { name: slash(props.token), ld, result }
})

const link = (x1: number, y1: number, x2: number, y2: number) => {
  const mx = (x1 + x2) / 2
  return `M${x1},${y1 + H / 2} C${mx},${y1 + H / 2} ${mx},${y2 + H / 2} ${x2},${y2 + H / 2}`
}
</script>

<template>
  <div class="ds-tree">
    <svg viewBox="0 0 720 380" role="img" :aria-label="`${d.name} : Primitives → Light & Dark Mode → Thème`">
      <defs>
        <marker id="ds-tree-arrow" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">
          <path d="M0,0 L8,4 L0,8 z" class="ds-tree-arrowhead" />
        </marker>
      </defs>

      <!-- couloirs -->
      <rect :x="LANE.prim[0]" y="4" :width="LANE.prim[1]" height="270" rx="16" class="ds-tree-lane" />
      <rect :x="LANE.ld[0]" y="4" :width="LANE.ld[1]" height="270" rx="16" class="ds-tree-lane ds-tree-lane-ld" />
      <rect :x="LANE.theme[0]" y="4" :width="LANE.theme[1]" height="270" rx="16" class="ds-tree-lane ds-tree-lane-theme" />

      <g v-for="(h, k) in [
        { x: LANE.prim[0] + 14, n: '1', t: 'Primitives', s: 'masquée · sans scope', c: '' },
        { x: LANE.ld[0] + 14, n: '2', t: 'Light & Dark Mode', s: 'sans scope', c: 'ld' },
        { x: LANE.theme[0] + 14, n: '3', t: 'Thème', s: 'la seule utilisée', c: 'theme' },
      ]" :key="k">
        <circle :cx="h.x + 9" cy="26" r="9" :class="['ds-tree-num', h.c && 'ds-tree-num-' + h.c]" />
        <text :x="h.x + 9" y="30" text-anchor="middle" class="ds-tree-numt">{{ h.n }}</text>
        <text :x="h.x + 24" y="25" :class="['ds-tree-h', h.c && 'ds-tree-h-' + h.c]">{{ h.t }}</text>
        <text :x="h.x + 24" y="38" class="ds-tree-sub">{{ h.s }}</text>
      </g>

      <!-- liens -->
      <g v-for="r in d.ld" :key="r.name + 'l'">
        <g v-for="p in r.prims" :key="p.mode">
          <path :d="link(COL.prim + W.prim, p.y, COL.ld - 2, r.y)" class="ds-tree-link" :style="{ stroke: p.hex }" marker-end="url(#ds-tree-arrow)" />
          <text :x="COL.prim + W.prim + 30" :y="p.y + (p.mode === 'Light' ? 4 : 30)" text-anchor="middle" class="ds-tree-tag">{{ p.mode === 'Light' ? '☀ Light' : '☾ Dark' }}</text>
        </g>
        <path :d="link(COL.ld + W.ld, r.y, COL.theme - 2, Y.theme)" class="ds-tree-link ds-tree-link-ld" marker-end="url(#ds-tree-arrow)" />
        <text :x="COL.ld + W.ld + 34" :y="r.y + (r.label === 'Client' ? 4 : 30)" text-anchor="middle" class="ds-tree-tag">{{ r.label }}</text>
      </g>

      <!-- pills -->
      <g v-for="r in d.ld" :key="r.name + 'p'">
        <g v-for="p in r.prims" :key="p.mode">
          <rect :x="COL.prim" :y="p.y" :width="W.prim" :height="H" :rx="H / 2" :fill="p.hex" />
          <text :x="COL.prim + W.prim / 2" :y="p.y + H / 2 + 4" text-anchor="middle" class="ds-tree-t" :style="{ fill: onColor(p.hex) }">{{ p.name }}</text>
        </g>
        <rect :x="COL.ld" :y="r.y" :width="W.ld" :height="H" :rx="H / 2" class="ds-tree-pill-ld" />
        <circle :cx="COL.ld + 16" :cy="r.y + H / 2 - 4" r="4" :fill="r.prims[0].hex" />
        <circle :cx="COL.ld + 16" :cy="r.y + H / 2 + 5" r="4" :fill="r.prims[1].hex" />
        <text :x="COL.ld + 28" :y="r.y + H / 2 + 4" class="ds-tree-t ds-tree-t-ld">{{ r.name }}</text>
      </g>
      <rect :x="COL.theme" :y="Y.theme" :width="W.theme" :height="H" :rx="H / 2" class="ds-tree-pill-theme" />
      <text :x="COL.theme + W.theme / 2" :y="Y.theme + H / 2 + 4" text-anchor="middle" class="ds-tree-t ds-tree-t-theme">{{ d.name }}</text>

      <!-- rendu -->
      <path :d="`M${COL.theme + W.theme / 2},${Y.theme + H} L${COL.theme + W.theme / 2},282`" class="ds-tree-link ds-tree-link-theme" />
      <path d="M293,282 L653,282" class="ds-tree-link ds-tree-link-theme" />
      <path v-for="i in 4" :key="'t' + i" :d="`M${293 + (i - 1) * 120},282 L${293 + (i - 1) * 120},290`" class="ds-tree-link ds-tree-link-theme" marker-end="url(#ds-tree-arrow)" />
      <text x="8" y="306" class="ds-tree-h">Sur l'écran</text>
      <text x="8" y="320" class="ds-tree-sub">les modes réglés choisissent la valeur</text>
      <g v-for="(r, i) in d.result" :key="i" :transform="`translate(${236 + i * 120}, 294)`">
        <rect width="114" height="80" rx="12" :fill="r.bg" class="ds-tree-screen" />
        <rect x="17" y="14" width="80" height="26" rx="13" :fill="r.hex" />
        <text x="57" y="31" text-anchor="middle" class="ds-tree-btn" :style="{ fill: onColor(r.hex) }">Réserver</text>
        <text x="57" y="56" text-anchor="middle" class="ds-tree-cap" :style="{ fill: onColor(r.bg) }">{{ r.theme }}</text>
        <text x="57" y="70" text-anchor="middle" class="ds-tree-cap ds-tree-cap-mode" :style="{ fill: onColor(r.bg) }">{{ r.mode === 'Light' ? '☀ Light' : '☾ Dark' }}</text>
      </g>
    </svg>
  </div>
</template>
