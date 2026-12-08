<script setup lang="ts">
// Schéma du lien entre collections : Primitives → Light & Dark Mode → Thème → calque.
// Tout est lu dans tokens/ : le schéma suit Figma dès que les tokens sont régénérés.
import { computed } from 'vue'
import { sets, onColor } from '../tokens'
const props = withDefaults(defineProps<{ token?: string }>(), { token: 'color.action.primary' })

const unref = (v: any) => String(v).replace(/^\{|\}$/g, '')
const slash = (k: string) => k.replace(/\./g, '/')
// Coupure possible après chaque « / » pour les noms longs.
const wrap = (n: string) => n.replace(/\//g, '/\u200b')
const hexOf = (k: string) => String(sets.primitives[k]?.value ?? '#000').toLowerCase()

const data = computed(() => {
  const universes = [
    { label: 'Client', ref: unref(sets.theme.Client[props.token].value) },
    { label: 'Pet sitter', ref: unref(sets.theme['Pet sitter'][props.token].value) },
  ]
  const ld = universes.map((u) => ({
    name: slash(u.ref),
    universe: u.label,
    modes: (['Light', 'Dark'] as const).map((m) => {
      const p = unref(sets.lightDark[m][u.ref].value)
      return { mode: m, prim: slash(p), hex: hexOf(p) }
    }),
  }))
  const prims = [...new Map(ld.flatMap((r) => r.modes).map((m) => [m.prim, m])).values()]
  const result = ld.flatMap((r) => r.modes.map((m) => ({ theme: r.universe, mode: m.mode, hex: m.hex })))
  return { name: slash(props.token), universes, ld, prims, result }
})
</script>

<template>
  <div class="ds-flow">
    <section class="ds-flow-step">
      <header>
        <div class="ds-flow-head">1 · Primitives</div>
        <span class="ds-chip">masquée · sans scope</span>
        <p class="ds-flow-note">Les valeurs brutes.</p>
      </header>
      <div class="ds-flow-prims">
        <span v-for="p in data.prims" :key="p.prim" class="ds-flow-pill">
          <span class="ds-flow-dot" :style="{ background: p.hex }"></span>{{ p.prim }}
        </span>
      </div>
    </section>

    <div class="ds-flow-arrow" aria-hidden="true">↓</div>

    <section class="ds-flow-step">
      <header>
        <div class="ds-flow-head">2 · Light & Dark Mode</div>
        <span class="ds-chip">sans scope</span>
        <p class="ds-flow-note">Une ligne par univers, deux valeurs par ligne : une primitive pour Light, une pour Dark.</p>
      </header>
      <div class="ds-flow-grid">
        <span class="ds-flow-colhead">Variable</span><span class="ds-flow-colhead">Light</span><span class="ds-flow-colhead">Dark</span>
        <template v-for="r in data.ld" :key="r.name">
          <span class="ds-flow-name">{{ wrap(r.name) }}</span>
          <span v-for="m in r.modes" :key="m.mode" class="ds-flow-pill">
            <span class="ds-flow-dot" :style="{ background: m.hex }"></span>{{ m.prim.replace(/^color\//, '') }}
          </span>
        </template>
      </div>
    </section>

    <div class="ds-flow-arrow" aria-hidden="true">↓</div>

    <section class="ds-flow-step ds-flow-main">
      <header>
        <div class="ds-flow-head">3 · Thème</div>
        <span class="ds-chip ds-chip-on">la seule collection utilisée</span>
        <p class="ds-flow-note">Un seul nom par couleur. Chaque mode pointe vers la ligne de son univers.</p>
      </header>
      <div class="ds-flow-grid">
        <span class="ds-flow-colhead">Variable</span><span class="ds-flow-colhead">Client</span><span class="ds-flow-colhead">Pet sitter</span>
        <span class="ds-flow-name"><strong>{{ data.name }}</strong></span>
        <span v-for="u in data.universes" :key="u.label" class="ds-flow-pill">→ …/{{ u.ref.split('.').pop() }}</span>
      </div>
    </section>

    <div class="ds-flow-arrow" aria-hidden="true">↓</div>

    <section class="ds-flow-step">
      <header>
        <div class="ds-flow-head">4 · Sur le calque</div>
        <p class="ds-flow-note">On applique <code>{{ data.name }}</code>. Les deux modes réglés sur l'écran choisissent la valeur.</p>
      </header>
      <div class="ds-flow-result">
        <div v-for="r in data.result" :key="r.theme + r.mode" class="ds-flow-swatch" :style="{ background: r.hex, color: onColor(r.hex) }">
          <span>{{ r.theme }}</span><span>{{ r.mode }}</span><span class="ds-flow-hex">{{ r.hex }}</span>
        </div>
      </div>
    </section>
  </div>
</template>
