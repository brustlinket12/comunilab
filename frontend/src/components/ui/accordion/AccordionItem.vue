<script setup>
import { AccordionItem } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  value: { type: String, required: true },
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <AccordionItem :value="value" :class="cn('border-b border-outline last:border-b-0', $props.class)">
    <slot />
  </AccordionItem>
</template>
