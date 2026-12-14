<script setup>
import { cn } from '@/lib/utils'
defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <tbody :class="cn('divide-y divide-outline', $props.class)"><slot /></tbody>
</template>
