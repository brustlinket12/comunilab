<script setup>
import { AccordionHeader, AccordionTrigger } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <AccordionHeader>
    <AccordionTrigger
      :class="
        cn(
          'group flex w-full items-center justify-between gap-3 py-3 text-left font-body text-label-lg text-on-surface transition-colors hover:text-terracotta',
          $props.class
        )
      "
    >
      <slot />
      <svg
        viewBox="0 0 24 24"
        class="h-4 w-4 shrink-0 text-on-variant transition-transform duration-state-change group-data-[state=open]:rotate-180"
        fill="none"
        stroke="currentColor"
        stroke-width="2"
        stroke-linecap="round"
        stroke-linejoin="round"
        aria-hidden="true"
      >
        <path d="m6 9 6 6 6-6" />
      </svg>
    </AccordionTrigger>
  </AccordionHeader>
</template>
