<script setup lang="ts">
// Arborescence de pills : Primitives → Light & Dark Mode → Thème, pour un token donné.
// Tout est lu dans tokens/ : le schéma suit Figma dès que les tokens sont régénérés.
import { computed } from 'vue'
import { sets } from '../tokens'
const props = withDefaults(defineProps<{ token?: string }>(), { token: 'color.action.primary' })

const unref = (v: any) => String(v).replace(/^\{|\}$/g, '')
const slash = (k: string) => k.replace(/\./g, '/')
const hexOf = (k: string) => String(sets.primitives[k]?.value ?? '#000').toLowerCase()

// Géométrie (viewBox 720 × 270)
const COL = { prim: 8, ld: 238, theme: 548 }
const W = { prim: 150, ld: 236, theme: 164 }
const H = 30
const Y = { prims: [40, 88, 172, 220], ld: [64, 196], theme: 130 }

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
  return { name: slash(props.token), ld }
})

// Courbe entre le bord droit d'une pill et le bord gauche de la suivante
const link = (x1: number, y1: number, x2: number, y2: number) => {
  const mx = (x1 + x2) / 2
  return `M${x1},${y1 + H / 2} C${mx},${y1 + H / 2} ${mx},${y2 + H / 2} ${x2},${y2 + H / 2}`
}
</script>

<template>
  <div class="ds-tree">
    <svg viewBox="0 0 720 270" role="img" :aria-label="`${d.name} : Primitives → Light & Dark Mode → Thème`">
      <text :x="COL.prim" y="18" class="ds-tree-h">Primitives</text>
      <text :x="COL.ld" y="18" class="ds-tree-h ds-tree-h-ld">Light &amp; Dark Mode</text>
      <text :x="COL.theme" y="18" class="ds-tree-h ds-tree-h-theme">Thème</text>

      <g v-for="r in d.ld" :key="r.name + 'l'">
        <g v-for="p in r.prims" :key="p.mode">
          <path :d="link(COL.prim + W.prim, p.y, COL.ld, r.y)" class="ds-tree-link" />
          <text :x="COL.prim + W.prim + 8" :y="p.y + 4" class="ds-tree-tag">{{ p.mode }}</text>
        </g>
        <path :d="link(COL.ld + W.ld, r.y, COL.theme, Y.theme)" class="ds-tree-link" />
        <text :x="COL.ld + W.ld + 8" :y="r.y + 4" class="ds-tree-tag">{{ r.label }}</text>
      </g>

      <g v-for="r in d.ld" :key="r.name + 'p'">
        <g v-for="p in r.prims" :key="p.mode">
          <rect :x="COL.prim" :y="p.y" :width="W.prim" :height="H" :rx="H / 2" class="ds-tree-pill" />
          <circle :cx="COL.prim + 17" :cy="p.y + H / 2" r="7" :fill="p.hex" />
          <text :x="COL.prim + 32" :y="p.y + H / 2 + 4" class="ds-tree-t">{{ p.name }}</text>
        </g>
      </g>

      <g v-for="r in d.ld" :key="r.name">
        <rect :x="COL.ld" :y="r.y" :width="W.ld" :height="H" :rx="H / 2" class="ds-tree-pill ds-tree-pill-ld" />
        <text :x="COL.ld + 14" :y="r.y + H / 2 + 4" class="ds-tree-t">{{ r.name }}</text>
      </g>

      <rect :x="COL.theme" :y="Y.theme" :width="W.theme" :height="H" :rx="H / 2" class="ds-tree-pill ds-tree-pill-theme" />
      <text :x="COL.theme + 14" :y="Y.theme + H / 2 + 4" class="ds-tree-t ds-tree-t-theme">{{ d.name }}</text>
    </svg>
  </div>
</template>
