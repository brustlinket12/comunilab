<script setup>
import { TabsTrigger } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  value: { type: String, required: true },
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <TabsTrigger
    :value="value"
    :class="
      cn(
        'inline-flex min-h-[38px] flex-1 items-center justify-center gap-2 rounded px-3 py-1.5 font-body text-label-lg text-on-variant transition-colors hover:text-on-surface data-[state=active]:bg-surface data-[state=active]:text-on-surface data-[state=active]:shadow-sm',
        $props.class
      )
    "
  >
    <slot />
  </TabsTrigger>
</template>
