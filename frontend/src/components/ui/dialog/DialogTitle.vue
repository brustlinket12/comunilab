<script setup>
import { DialogTitle } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <DialogTitle :class="cn('font-display text-headline-md text-on-surface', $props.class)">
    <slot />
  </DialogTitle>
</template>
