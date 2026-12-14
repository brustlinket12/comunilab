<script setup>
import { cn } from '@/lib/utils'
defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <thead :class="cn('border-b border-outline bg-surface-low', $props.class)"><slot /></thead>
</template>
