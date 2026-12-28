<script setup lang="ts">
import data from './items.json'
import Tile from './Tile.vue'
import { useWords } from './words'
const { n, t } = useWords()
</script>
<template>
  <div v-for="s in data.slots.filter(s => s.parts.length)" :key="s.en" class="place">
    <h3>{{ n(s) }}</h3>
    <ul class="tiles"><li v-for="p in s.parts" :key="p.en"><Tile :id="p.id" :name="n(p)" /></li></ul>
  </div>
  <p class="key">{{ t('Pistol magazine: from the model', 'Pistolový zásobník: z modelu', 'Magazynek pistoletowy: z modelu', 'Pistolenmagazin: aus dem Modell') }} <a href="https://sketchfab.com/3d-models/kimber-1911-12b70050f764456fb4db69a37a96c505">Kimber 1911</a>, m.daneshyab, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>, {{ t('modified', 'upraveno', 'zmieniono', 'bearbeitet') }}.</p>
</template>
