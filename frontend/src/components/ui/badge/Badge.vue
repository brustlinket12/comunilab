<script setup>
import { cva } from 'class-variance-authority'
import { cn } from '@/lib/utils'

const props = defineProps({
  variant: { type: String, default: 'default' },
  class: { type: [String, Array, Object], default: '' },
})

const badgeVariants = cva(
  'inline-flex items-center rounded border border-outline px-2 py-0.5 font-mono text-label-sm transition-colors',
  {
    variants: {
      variant: {
        default: 'bg-surface-container text-on-surface',
        new: 'bg-surface-container text-on-variant',
        success: 'bg-success-container text-on-success-container',
        warning: 'bg-warning-container text-on-warning-container',
        danger: 'bg-error-container text-on-error-container',
        outline: 'bg-transparent text-on-variant',
      },
    },
    defaultVariants: { variant: 'default' },
  }
)
</script>

<template>
  <span :class="cn(badgeVariants({ variant }), props.class)">
    <slot />
  </span>
</template>
