import { h } from 'vue'
import DefaultTheme from 'vitepress/theme'
import Report from './Report.vue'
import BugForm from './BugForm.vue'
import Gun from './Gun.vue'
import Compare from './Compare.vue'
import Parts from './Parts.vue'
import Ammo from './Ammo.vue'
import Loot from './Loot.vue'
import Meds from './Meds.vue'
import './style.css'

export default {
  extends: DefaultTheme,
  Layout: () => h(DefaultTheme.Layout, null, { 'layout-bottom': () => h(Report) }),
  enhanceApp({ app }) {
    app.component('Gun', Gun).component('Parts', Parts).component('Ammo', Ammo).component('Loot', Loot).component('Meds', Meds)
    app.component('Compare', Compare).component('BugForm', BugForm)
  }
}
