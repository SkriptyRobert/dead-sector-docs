<script setup lang="ts">
import data from './items.json'
import Tile from './Tile.vue'
import { useWords } from './words'
const { t, n, num } = useWords()
</script>
<template>
  <ul class="tiles meds"><li v-for="m in data.meds" :key="m.id"><Tile :id="m.id" :name="n(m)" /><p>{{ n(m.use) }}</p><b>{{ num(m.seconds) }} s · {{ m.price }} {{ t('credits', 'kreditů', 'kredytów', 'Credits') }}</b></li></ul>
</template>
