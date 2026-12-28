<script setup lang="ts">
import { withBase } from 'vitepress'
defineProps<{ id: string; name: string }>()
</script>
<template><img :src="withBase(`/img/items/${id}.webp`)" alt="" loading="lazy"><span>{{ name }}</span></template>
