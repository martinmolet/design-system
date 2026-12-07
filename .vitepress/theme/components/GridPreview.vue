<script setup lang="ts">
// Grille Desktop et Mobile à l'échelle, puis les largeurs layout/content/* posées sur la grille.
import { computed } from 'vue'
import { responsive, px } from '../tokens'
const props = withDefaults(defineProps<{ widths?: boolean }>(), { widths: false })
const g = (mode: 'Desktop' | 'Mobile') => {
  const v = (k: string) => px(responsive(k, mode).value)
  return { mode, w: v('layout.breakpoint'), margin: v('layout.margin'), cols: v('layout.columns'), gutter: v('layout.gutter'), col: v('layout.column-width') }
}
const grids = [g('Desktop'), g('Mobile')]
const widthList = computed(() =>
  ['xs', 's', 'm', 'l', 'xl', '2xl', 'fill'].map((k) => ({ k: `layout/content/${k}`, d: px(responsive(`layout.content.${k}`, 'Desktop').value), m: px(responsive(`layout.content.${k}`, 'Mobile').value) })),
)
const D = grids[0]
</script>

<template>
  <div v-if="!props.widths" class="ds-grids">
    <figure v-for="gr in grids" :key="gr.mode" class="ds-grid" :class="gr.mode">
      <div class="ds-grid-frame" :style="{ paddingInline: (gr.margin / gr.w) * 100 + '%', columnGap: (gr.gutter / gr.w) * 100 + '%', gridTemplateColumns: `repeat(${gr.cols}, 1fr)` }">
        <div v-for="i in gr.cols" :key="i" class="ds-col" />
      </div>
      <figcaption>{{ gr.mode }} · {{ gr.w }} px · {{ gr.cols }} colonnes de {{ gr.col }} · gouttière {{ gr.gutter }} · marges {{ gr.margin }}</figcaption>
    </figure>
  </div>
  <div v-else class="ds-widths">
    <div v-for="w in widthList" :key="w.k" class="ds-width-row">
      <code>{{ w.k }}</code>
 <div class="ds-width-track">
        <div class="ds-width-cols" :style="{ gridTemplateColumns: `repeat(${D.cols}, 1fr)`, columnGap: (D.gutter / (D.w - 2 * D.margin)) * 100 + '%' }"><div v-for="i in D.cols" :key="i" class="ds-col" /></div>
        <div class="ds-width-bar" :style="{ width: (w.d / (D.w - 2 * D.margin)) * 100 + '%' }">{{ w.d }}</div>
      </div>
      <span class="ds-meta">mobile {{ w.m }}</span>
    </div>
  </div>
</template>
