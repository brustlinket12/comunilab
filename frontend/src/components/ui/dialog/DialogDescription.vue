<script setup>
import { DialogDescription } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <DialogDescription :class="cn('font-body text-body-md text-on-variant', $props.class)">
    <slot />
  </DialogDescription>
</template>
