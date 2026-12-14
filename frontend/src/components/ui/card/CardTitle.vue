<script setup>
import { cn } from '@/lib/utils'
defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <h3 :class="cn('font-display text-title-md text-on-surface', $props.class)"><slot /></h3>
</template>
