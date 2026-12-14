<script setup>
import { SelectIcon, SelectTrigger } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <SelectTrigger
    :class="
      cn(
        'flex min-h-[44px] w-full items-center justify-between gap-2 rounded-lg border border-outline bg-surface-low px-3.5 py-2.5 font-body text-body-md text-on-surface transition-colors focus:border-terracotta focus:outline-none focus-visible:ring-1 focus-visible:ring-terracotta data-[placeholder]:text-on-variant disabled:cursor-not-allowed disabled:opacity-55',
        $props.class
      )
    "
    v-bind="$attrs"
  >
    <slot />
    <SelectIcon as-child>
      <svg viewBox="0 0 24 24" class="h-4 w-4 shrink-0 text-on-variant" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="m6 9 6 6 6-6" />
      </svg>
    </SelectIcon>
  </SelectTrigger>
</template>
