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
</template>
