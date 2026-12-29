<script setup lang="ts">
import { computed } from 'vue'
import { useData, useRoute, withBase } from 'vitepress'
const words: Record<string, string[]> = { en: ['Found a bug?', 'Report a bug'], cs: ['Našel jsi chybu?', 'Nahlásit chybu'], pl: ['Znalazłeś błąd?', 'Zgłoś błąd'], de: ['Fehler gefunden?', 'Fehler melden'] }
const { lang } = useData(); const route = useRoute()
const w = computed(() => words[lang.value] ?? words.en)
const link = computed(() => withBase((lang.value === 'en' ? '/' : `/${lang.value}/`) + 'help') + '#place=' + encodeURIComponent('Page ' + route.path.replace(/^\/dead-sector-docs/, '')))
const here = computed(() => /\/help(\.html)?$/.test(route.path))
</script>
<template>
  <aside v-if="!here" class="report"><span>{{ w[0] }}</span> <a :href="link">{{ w[1] }}</a></aside>
</template>
<style scoped>
.report { background: var(--deep); color: var(--dim); text-align: center; padding: 18px 16px 26px; }
a { color: var(--text); text-decoration: underline; text-underline-offset: 4px; }
</style>
