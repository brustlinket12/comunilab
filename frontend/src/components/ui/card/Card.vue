<script setup>
import { cn } from '@/lib/utils'

defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <div :class="cn('rounded-lg border border-outline bg-surface text-on-surface', $props.class)">
    <slot />
  </div>
</template>
