<script setup>
import { cn } from '@/lib/utils'
defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <th :class="cn('px-3.5 py-3 font-mono text-label-sm uppercase text-on-variant', $props.class)"><slot /></th>
</template>
