<script setup lang="ts">
// Nuanciers : primitives (color/*) ou palettes d'espace (brand/*, accent/*) pour Client et Pet sitter.
import { computed } from 'vue'
import { sets, list, resolve, onColor } from '../tokens'
const props = withDefaults(defineProps<{ source?: 'primitives' | 'espace' }>(), { source: 'primitives' })
const rows = computed(() => {
  if (props.source === 'primitives') {
    const names = [...new Set(list(sets.primitives, 'color').map((t) => t.key.split('.')[1]))]
    return names.map((n) => ({ title: `color/${n}`, steps: list(sets.primitives, `color.${n}`).map((t) => ({ step: t.key.split('.').pop(), hex: String(t.value).toLowerCase(), alias: '' })) }))
  }
  const out: any[] = []
  for (const g of ['brand', 'accent'])
    for (const esp of ['Client', 'Pet sitter'] as const)
      out.push({
        title: `${g}/* · ${esp}`,
        steps: list(sets.espace[esp], g).map((t) => {
          const r = resolve(t.value, [sets.primitives])
          return { step: t.key.split('.').pop(), hex: String(r.value).toLowerCase(), alias: (r.chain[0] ?? '').replace(/^color\//, '') }
        }),
      })
  return out
})
</script>

<template>
  <div class="ds-palettes">
    <div v-for="r in rows" :key="r.title" class="ds-palette">
      <div class="ds-palette-title"><code>{{ r.title }}</code></div>
      <div class="ds-ramp">
        <div v-for="s in r.steps" :key="s.step" class="ds-step" :style="{ background: s.hex, color: onColor(s.hex) }" :title="s.alias || s.hex">
          <strong>{{ s.step }}</strong>
          <span>{{ s.hex }}</span>
          <span v-if="s.alias" class="ds-step-alias">{{ s.alias }}</span>
        </div>
      </div>
    </div>
  </div>
</template>
