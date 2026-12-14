<script setup>
import { cn } from '@/lib/utils'
defineProps({
  orientation: { type: String, default: 'horizontal' },
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <div
    :class="cn('shrink-0 bg-outline', orientation === 'vertical' ? 'h-full w-px' : 'h-px w-full', $props.class)"
    role="separator"
    :aria-orientation="orientation"
  />
</template>
