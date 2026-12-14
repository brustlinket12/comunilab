<script setup>
import { AccordionContent } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <AccordionContent
    :class="cn('overflow-hidden pb-3 font-body text-body-md text-on-variant data-[state=closed]:animate-accordion-up data-[state=open]:animate-accordion-down', $props.class)"
  >
    <slot />
  </AccordionContent>
</template>
