<script setup>
import { Label } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <Label :class="cn('text-label-lg text-on-surface', $props.class)">
    <slot />
  </Label>
</template>
