<script setup>
import { TabsContent } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  value: { type: String, required: true },
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <TabsContent :value="value" :class="cn('mt-3 focus-visible:outline-none', $props.class)">
    <slot />
  </TabsContent>
</template>
