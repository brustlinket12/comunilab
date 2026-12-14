<script setup>
import { cn } from '@/lib/utils'
defineProps({ class: { type: [String, Array, Object], default: '' } })
</script>

<template>
  <td :class="cn('px-3.5 py-3', $props.class)"><slot /></td>
</template>
