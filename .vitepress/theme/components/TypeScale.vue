<script setup lang="ts">
// Échelle typographique : chaque style de texte Figma rendu avec ses vraies valeurs (desktop), et ses valeurs mobile.
import { computed } from 'vue'
import { typo, sets, resolve, px } from '../tokens'
const props = withDefaults(defineProps<{ sample?: string }>(), { sample: 'Un pet sitter de confiance près de chez vous' })
const val = (v: any, mode: 'Desktop' | 'Mobile') => resolve(v, [sets.primitives, sets.responsive[mode]]).value
const rows = computed(() =>
  Object.entries(typo).map(([k, t]) => {
    const s = t.value
    const d = { family: val(s.fontFamily, 'Desktop'), size: px(val(s.fontSize, 'Desktop')), weight: val(s.fontWeight, 'Desktop'), lh: px(val(s.lineHeight, 'Desktop')), ls: s.letterSpacing }
    const m = { size: px(val(s.fontSize, 'Mobile')), lh: px(val(s.lineHeight, 'Mobile')) }
    const name = t.path.replace(/^typography\//, '')
    return { name, d, m, upper: name === 'Overline', big: d.size >= 32 }
  }),
)
</script>

<template>
  <div class="ds-type">
    <div v-for="r in rows" :key="r.name" class="ds-type-row">
      <div class="ds-type-meta">
        <code>{{ r.name }}</code>
        <div class="ds-meta">{{ r.d.family }} · {{ r.d.weight }}</div>
        <div class="ds-meta">D {{ r.d.size }}/{{ r.d.lh }} · M {{ r.m.size }}/{{ r.m.lh }}<template v-if="r.d.ls && r.d.ls !== '0px'"> · approche {{ r.d.ls }}</template></div>
      </div>
      <div class="ds-type-sample" :style="{ fontFamily: `'${r.d.family}', sans-serif`, fontSize: r.d.size + 'px', lineHeight: r.d.lh + 'px', fontWeight: r.d.weight, letterSpacing: r.d.ls, textTransform: r.upper ? 'uppercase' : 'none' }">
        {{ r.upper || r.big ? 'Garde à domicile' : sample }}
      </div>
    </div>
  </div>
</template>
