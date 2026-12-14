<script setup>
import { DropdownMenuSeparator } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <DropdownMenuSeparator :class="cn('-mx-1 my-1 h-px bg-outline', $props.class)" />
</template>
