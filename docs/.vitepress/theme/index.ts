import DefaultTheme from 'vitepress/theme'
import Gun from './Gun.vue'
import Parts from './Parts.vue'
import Ammo from './Ammo.vue'
import Loot from './Loot.vue'
import Meds from './Meds.vue'
import './style.css'

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('Gun', Gun).component('Parts', Parts).component('Ammo', Ammo).component('Loot', Loot).component('Meds', Meds)
  }
}
