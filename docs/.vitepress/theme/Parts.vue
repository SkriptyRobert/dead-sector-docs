<script setup lang="ts">
import data from './items.json'
import { useWords } from './words'
const { n } = useWords()
</script>
<template>
  <div v-for="s in data.slots.filter(s => s.parts.length)" :key="s.en" class="place">
    <h3>{{ n(s) }}</h3>
    <ul class="things"><li v-for="p in s.parts" :key="p.en">{{ n(p) }}</li></ul>
  </div>
</template>
