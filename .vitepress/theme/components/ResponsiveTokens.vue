<script setup lang="ts">
// Tableau des tokens de la collection Responsive (Desktop / Mobile) avec un aperçu visuel.
import { computed } from 'vue'
import { sets, list, responsive, px } from '../tokens'
const props = withDefaults(defineProps<{ prefix: string; visual?: 'bar' | 'radius' | 'border' | 'box' | 'square' | 'none'; exclude?: string }>(), { visual: 'bar' })
const rows = computed(() =>
  list(sets.responsive.Desktop, props.prefix)
    .filter((t) => !props.exclude || !t.key.startsWith(props.exclude))
    .map((t) => {
      const d = responsive(t.key, 'Desktop')
      const m = responsive(t.key, 'Mobile')
      return { name: t.path, css: t.css, d: d.value, m: m.value, alias: d.chain[0] ?? '', diff: String(d.value) !== String(m.value) }
    }),
)
const max = computed(() => Math.max(...rows.value.map((r) => px(r.d)).filter((n) => !isNaN(n) && n < 900)))
const fmt = (v: any) => (typeof v === 'string' ? v.replace(/px$/, '') : String(v))
</script>

<template>
  <div class="ds-scroll">
    <table class="ds-table">
      <thead>
        <tr><th>Token</th><th v-if="visual !== 'none'">Aperçu (desktop)</th><th>Desktop</th><th>Mobile</th><th>Alias</th></tr>
      </thead>
      <tbody>
        <tr v-for="r in rows" :key="r.name">
          <td><code>{{ r.name }}</code><div class="ds-meta">{{ r.css }}</div></td>
          <td v-if="visual !== 'none'" class="ds-preview">
            <div v-if="visual === 'bar'" class="ds-bar" :style="{ width: Math.min(px(r.d), 1000) / Math.max(max, 1) * 100 + '%' }" />
            <div v-else-if="visual === 'square'" class="ds-square" :style="{ width: px(r.d) + 'px', height: px(r.d) + 'px' }" />
            <div v-else-if="visual === 'box'" class="ds-box" :style="{ height: px(r.d) + 'px' }">{{ fmt(r.d) }}</div>
            <div v-else-if="visual === 'radius'" class="ds-radius" :style="{ borderRadius: Math.min(px(r.d), 40) + 'px' }" />
            <div v-else-if="visual === 'border'" class="ds-border" :style="{ borderWidth: px(r.d) + 'px' }" />
          </td>
          <td>{{ fmt(r.d) }}</td>
          <td :class="{ 'ds-diff': r.diff }">{{ fmt(r.m) }}</td>
          <td class="ds-meta">{{ r.alias }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
