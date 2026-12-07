<script setup lang="ts">
// Ombres portées des styles d'effet Figma (Elevation/*).
import { shadows } from '../tokens'
const rows = Object.values(shadows).map((t) => {
  const s = t.value
  return { name: 'Elevation/' + t.path.split('/').pop(), css: `${s.offsetX} ${s.offsetY} ${s.blur} ${s.spread} ${s.color}`, s }
})
</script>

<template>
  <div class="ds-elev">
    <div v-for="r in rows" :key="r.name" class="ds-elev-card" :style="{ boxShadow: r.css }">
      <code>{{ r.name }}</code>
      <div class="ds-meta">y {{ r.s.offsetY }} · flou {{ r.s.blur }}</div>
      <div class="ds-meta">{{ r.s.color }}</div>
    </div>
  </div>
</template>
