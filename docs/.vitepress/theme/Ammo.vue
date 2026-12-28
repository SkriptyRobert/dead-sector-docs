<script setup lang="ts">
import { withBase } from 'vitepress'
import data from './items.json'
import { useWords } from './words'
const { t, n, num } = useWords()
const quick = (h: string) => parseFloat(h.replace(',', '.')) <= 2.05
</script>
<template>
  <div class="scroll"><table>
    <thead><tr><th>{{ t('Round', 'Náboj', 'Nabój', 'Patrone') }}</th><th>{{ t('No vest', 'Bez vesty', 'Bez kamizelki', 'Ohne Weste') }}</th><th>{{ t('Soft vest', 'Měkká vesta', 'Miękka kamizelka', 'Weichweste') }}</th><th>{{ t('Plate III+', 'Plát III+', 'Płyta III+', 'Platte III+') }}</th><th>{{ t('Plate IV', 'Plát IV', 'Płyta IV', 'Platte IV') }}</th><th>{{ t('Good for', 'K čemu je', 'Do czego', 'Wofür') }}</th></tr></thead>
    <tbody><tr v-for="a in data.ammo" :key="a.cs"><td class="n round"><img :src="withBase(`/img/items/${a.id}.webp`)" alt="" loading="lazy">{{ n(a) }}</td><td v-for="(h, i) in a.hits" :key="i" :class="{ n: true, hi: quick(h) }">{{ num(h) }}</td><td>{{ n(a.use) }}</td></tr></tbody>
  </table></div>
</template>
