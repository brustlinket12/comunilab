<script setup>
import { cva } from 'class-variance-authority'
import { cn } from '@/lib/utils'

const props = defineProps({
  variant: { type: String, default: 'default' },
  size: { type: String, default: 'default' },
  type: { type: String, default: 'button' },
  class: { type: [String, Array, Object], default: '' },
})

const buttonVariants = cva(
  'inline-flex items-center justify-center gap-2 whitespace-nowrap rounded-md font-body text-label-lg transition-colors duration-state-change focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-terracotta focus-visible:ring-offset-2 focus-visible:ring-offset-canvas disabled:pointer-events-none disabled:opacity-50',
  {
    variants: {
      variant: {
        default: 'bg-primary text-on-primary hover:bg-primary-hover',
        secondary: 'border border-outline bg-surface-container text-on-surface hover:bg-surface-high',
        outline: 'border border-outline bg-transparent text-on-surface hover:bg-surface-container',
        ghost: 'bg-transparent text-on-variant hover:bg-surface-container hover:text-on-surface',
        destructive: 'bg-error text-on-error hover:opacity-90',
        link: 'text-primary underline-offset-4 hover:underline',
      },
      size: {
        default: 'min-h-[40px] px-4 py-2',
        sm: 'min-h-[36px] px-3 py-1.5 text-body-sm',
        lg: 'min-h-[44px] px-6 py-2.5',
        icon: 'h-10 w-10',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  }
)
</script>

<template>
  <button :type="type" :class="cn(buttonVariants({ variant, size }), props.class)">
    <slot />
  </button>
</template>
