<script setup>
import { cn } from '@/lib/utils'

const model = defineModel({ type: String, default: '' })
defineProps({
  class: { type: [String, Array, Object], default: '' },
})
</script>

<template>
  <textarea v-model="model" :class="cn('field-textarea', $props.class)" />
</template>
