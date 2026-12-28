<script setup lang="ts">
import data from './items.json'
import Tile from './Tile.vue'
import { useWords } from './words'
const { t, n } = useWords()
const rare = [['common', 'běžné', 'zwykłe', 'gewöhnlich'], ['uncommon', 'neobvyklé', 'niezwykłe', 'ungewöhnlich'], ['rare', 'vzácné', 'rzadkie', 'selten'], ['exceptional', 'výjimečné', 'wyjątkowe', 'außergewöhnlich']]
const sorted = <T extends { rarity: number }>(l: T[]) => [...l].sort((a, b) => a.rarity - b.rarity)
</script>
<template>
  <p>{{ t('Percent: share of the value on the map.', 'Procenta: podíl hodnoty na mapě.', 'Procenty: udział w wartości na mapie.', 'Prozent: Anteil am Wert auf der Karte.') }}</p>
  <ul class="things key"><li v-for="(r, i) in rare" :key="i" :class="'r' + i">{{ t(...r) }}</li></ul>
  <div v-for="p in data.places" :key="p.id" class="place">
    <div><strong>{{ Math.round(p.share * 100) }} %</strong><h3>{{ n(p) }}</h3></div>
    <ul class="tiles"><li v-for="i in sorted(p.loot)" :key="i.en" :class="'r' + i.rarity"><Tile :id="i.id" :name="n(i)" /></li></ul>
  </div>
</template>
