<script setup>
import { DropdownMenuItem } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  variant: { type: String, default: 'default' },
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <DropdownMenuItem
    :class="
      cn(
        'relative flex w-full cursor-pointer select-none items-center gap-2 rounded px-2.5 py-2 font-body text-body-md outline-none transition-colors data-[highlighted]:bg-surface-container',
        variant === 'destructive' ? 'text-on-error-container' : 'text-on-surface',
        $props.class
      )
    "
    v-bind="$attrs"
  >
    <slot />
  </DropdownMenuItem>
</template>
