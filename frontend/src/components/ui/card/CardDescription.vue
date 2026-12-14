<script setup>
import { cn } from '@/lib/utils'
defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <p :class="cn('font-body text-body-sm text-on-variant', $props.class)"><slot /></p>
</template>
