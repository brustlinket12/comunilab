<script setup>
import { ProgressIndicator, ProgressRoot } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  value: { type: Number, default: 0 },
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <ProgressRoot
    :model-value="value"
    :class="cn('relative h-1 w-full overflow-hidden rounded-full bg-surface-container', $props.class)"
  >
    <ProgressIndicator
      class="h-full w-full bg-terracotta transition-transform duration-state-change"
      :style="{ transform: `translateX(-${100 - value}%)` }"
    />
  </ProgressRoot>
</template>
