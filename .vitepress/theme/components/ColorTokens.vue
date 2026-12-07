<script setup lang="ts">
// Tableau des tokens de couleur sémantiques, une colonne par combinaison de modes (comme le panneau Variables de Figma).
import { computed } from 'vue'
import { sets, list, colorModes, semanticColor, onColor } from '../tokens'
const props = defineProps<{ group: string }>()
const scopeLabel: Record<string, string> = { FRAME_FILL: 'Fond', SHAPE_FILL: 'Forme', TEXT_FILL: 'Texte', STROKE_COLOR: 'Contour', ALL_FILLS: 'Remplissage' }
const rows = computed(() =>
  list(sets.semantique.Clair, props.group).map((t) => ({
    name: t.path,
    css: t.css,
    scopes: [...new Set(t.scopes.map((s) => scopeLabel[s] ?? s))],
    cells: colorModes.map((m) => {
      const r = semanticColor(t.key, m.sem, m.esp)
      return { hex: String(r.value).toLowerCase(), alias: (r.chain.at(-1) ?? '').replace(/^color\//, '') }
    }),
  })),
)
</script>

<template>
  <div class="ds-scroll">
    <table class="ds-table ds-colors">
      <thead>
        <tr>
          <th>Token</th>
          <th v-for="m in colorModes" :key="m.label">{{ m.label }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="r in rows" :key="r.name">
          <td>
            <code>{{ r.name }}</code>
            <div class="ds-meta">{{ r.css }}</div>
            <div class="ds-chips"><span v-for="s in r.scopes" :key="s" class="ds-chip">{{ s }}</span></div>
          </td>
          <td v-for="(c, i) in r.cells" :key="i">
            <div class="ds-swatch" :style="{ background: c.hex, color: onColor(c.hex) }">{{ c.hex }}</div>
            <div class="ds-meta">{{ c.alias }}</div>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
