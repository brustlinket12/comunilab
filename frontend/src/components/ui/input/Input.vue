<script setup>
import { cn } from '@/lib/utils'

const model = defineModel({ type: [String, Number], default: '' })
defineProps({
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <input v-model="model" :class="cn('field-control', $props.class)" />
</template>
