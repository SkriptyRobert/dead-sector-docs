<script setup lang="ts">
import { ref } from 'vue'
import { withBase } from 'vitepress'
defineProps<{ left: string; right: string; a: string; b: string; label: string }>()
const at = ref(50)
</script>
<template>
  <figure class="compare" :style="{ '--at': at + '%' }">
    <img :src="withBase('/img/' + right + '.jpg')" :alt="b">
    <img class="over" :src="withBase('/img/' + left + '.jpg')" :alt="a">
    <span class="l">{{ a }}</span><span class="r">{{ b }}</span><i aria-hidden="true"></i>
    <input v-model="at" type="range" min="0" max="100" step="0.5" :aria-label="label">
  </figure>
</template>
