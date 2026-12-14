<script setup>
import { SelectContent, SelectPortal, SelectViewport } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <SelectPortal>
    <SelectContent
      position="popper"
      :side-offset="4"
      :class="
        cn(
          'z-50 max-h-80 min-w-[var(--reka-select-trigger-width)] overflow-hidden rounded-lg border border-outline bg-popover text-popover-foreground shadow-lg data-[state=open]:animate-in data-[state=closed]:animate-out data-[state=closed]:fade-out-0 data-[state=open]:fade-in-0 data-[state=closed]:zoom-out-95 data-[state=open]:zoom-in-95',
          $props.class
        )
      "
    >
      <SelectViewport class="scrollbar-thin p-1">
        <slot />
      </SelectViewport>
    </SelectContent>
  </SelectPortal>
</template>
