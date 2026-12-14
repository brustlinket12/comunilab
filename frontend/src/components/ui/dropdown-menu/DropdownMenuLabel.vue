<script setup>
import { DropdownMenuLabel } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <DropdownMenuLabel :class="cn('px-2.5 py-1.5 font-mono text-label-sm uppercase text-on-variant', $props.class)">
    <slot />
  </DropdownMenuLabel>
</template>
