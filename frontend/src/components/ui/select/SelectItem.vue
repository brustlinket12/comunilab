<script setup>
import { SelectItem, SelectItemIndicator, SelectItemText } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  value: { type: String, required: true },
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <SelectItem
    :value="value"
    :class="
      cn(
        'relative flex w-full cursor-pointer select-none items-center rounded px-2.5 py-2 pl-8 font-body text-body-md text-on-surface outline-none transition-colors data-[highlighted]:bg-surface-container data-[disabled]:pointer-events-none data-[disabled]:opacity-50',
        $props.class
      )
    "
  >
    <span class="absolute left-2 flex h-4 w-4 items-center justify-center">
      <SelectItemIndicator>
        <svg viewBox="0 0 24 24" class="h-3.5 w-3.5 text-terracotta" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <polyline points="20 6 9 17 4 12" />
        </svg>
      </SelectItemIndicator>
    </span>
    <SelectItemText>
      <slot>{{ value }}</slot>
    </SelectItemText>
  </SelectItem>
</template>
