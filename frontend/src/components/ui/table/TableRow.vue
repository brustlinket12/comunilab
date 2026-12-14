<script setup>
import { cn } from '@/lib/utils'
defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <tr :class="cn('align-top transition-colors hover:bg-surface-low/60', $props.class)"><slot /></tr>
</template>
