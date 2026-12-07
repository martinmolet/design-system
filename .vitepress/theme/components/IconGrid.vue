<script setup lang="ts">
// Catalogue des icônes (images exportées de la Lib Figma au build) et tailles icon/size-*.
import { withBase } from 'vitepress'
import { responsive, px } from '../tokens'
import cfg from '../../figma-images.json'
const props = withDefaults(defineProps<{ sizes?: boolean }>(), { sizes: false })
const icons = Object.entries<any>((cfg as any).images).filter(([k]) => k.startsWith('icon-')).map(([k, v]) => ({ slug: k, name: v.label ?? k.slice(5) }))
const sizeList = ['s', 'm', 'l'].map((s) => ({ k: `icon/size-${s}`, d: px(responsive(`icon.size-${s}`, 'Desktop').value), m: px(responsive(`icon.size-${s}`, 'Mobile').value) }))
</script>

<template>
  <div v-if="sizes" class="ds-icon-sizes">
    <div v-for="s in sizeList" :key="s.k" class="ds-icon-size">
      <img :src="withBase('/figma/icon-patte.svg')" :width="s.d" :height="s.d" alt="" />
      <code>{{ s.k }}</code>
      <span class="ds-meta">{{ s.d }} px · mobile {{ s.m }} px</span>
    </div>
  </div>
  <div v-else class="ds-icons">
    <div v-for="i in icons" :key="i.slug" class="ds-icon">
      <img :src="withBase(`/figma/${i.slug}.svg`)" width="24" height="24" :alt="i.name" />
      <span>{{ i.name }}</span>
    </div>
  </div>
</template>
