import DefaultTheme from 'vitepress/theme'
import type { Theme } from 'vitepress'
import './custom.css'
import ColorTokens from './components/ColorTokens.vue'
import Palette from './components/Palette.vue'
import ResponsiveTokens from './components/ResponsiveTokens.vue'
import TypeScale from './components/TypeScale.vue'
import Elevation from './components/Elevation.vue'
import GridPreview from './components/GridPreview.vue'
import IconGrid from './components/IconGrid.vue'
import CollectionsDiagram from './components/CollectionsDiagram.vue'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    // Visuels des Fondations, calculés depuis tokens/ (source : Figma).
    for (const [n, c] of Object.entries({ ColorTokens, Palette, ResponsiveTokens, TypeScale, Elevation, GridPreview, IconGrid, CollectionsDiagram })) app.component(n, c)
  },
} satisfies Theme
