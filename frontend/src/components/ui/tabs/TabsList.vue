<script setup>
import { TabsList } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <TabsList
    :class="cn('inline-flex w-full flex-wrap items-center gap-1 rounded-lg border border-outline bg-surface-low p-1', $props.class)"
  >
    <slot />
  </TabsList>
</template>
