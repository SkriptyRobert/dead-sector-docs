<script setup lang="ts">
import { withBase } from 'vitepress'
import data from './items.json'
import { useWords } from './words'
const props = defineProps<{ id: string }>()
const { t, n, num } = useWords()
const w = data.weapons.find(x => x.id === props.id)!
</script>
<template>
  <article class="gun">
    <img :src="withBase(`/img/gun_${id}.jpg`)" :alt="n(w)" loading="lazy" width="1800" height="750">
    <div class="row">
      <div><slot /></div>
      <dl>
        <div><b>{{ w.calibre.replace('x', '×') }}</b>{{ t('Round', 'Náboj', 'Nabój', 'Patrone') }}</div>
        <div><b>{{ w.rpm }}/min</b>{{ t('Rate', 'Kadence', 'Szybkostrzelność', 'Feuerrate') }}</div>
        <div><b>{{ num(w.moa) }} MOA</b>{{ t('Spread', 'Rozptyl', 'Rozrzut', 'Streuung') }}</div>
        <div><b>{{ w.sound }} m</b>{{ t('Heard at', 'Slyšet na', 'Słychać z', 'Hörbar auf') }}</div>
        <div><b>{{ num(w.kg) }} kg</b>{{ t('Weight', 'Váha', 'Waga', 'Gewicht') }}</div>
        <div><b>{{ w.level }}</b>{{ t('From level', 'Od levelu', 'Od poziomu', 'Ab Level') }}</div>
      </dl>
    </div>
  </article>
</template>
