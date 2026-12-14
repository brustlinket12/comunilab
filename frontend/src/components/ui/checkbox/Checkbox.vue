<script setup>
import { CheckboxIndicator, CheckboxRoot } from 'reka-ui'
import { cn } from '@/lib/utils'

const props = defineProps({
  modelValue: { type: Boolean, default: false },
  disabled: { type: Boolean, default: false },
  class: { type: [String, Array, Object], default: '' },
})
const emit = defineEmits(['update:modelValue'])
</script>

<template>
  <CheckboxRoot
    :model-value="props.modelValue"
    :disabled="disabled"
    :class="
      cn(
        'flex h-4 w-4 shrink-0 items-center justify-center rounded border border-outline bg-surface-container transition-colors data-[state=checked]:border-terracotta data-[state=checked]:bg-terracotta disabled:cursor-not-allowed disabled:opacity-50',
        props.class
      )
    "
    @update:model-value="emit('update:modelValue', $event === true)"
  >
    <CheckboxIndicator class="flex items-center justify-center text-on-primary">
      <svg viewBox="0 0 24 24" class="h-3 w-3" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <polyline points="20 6 9 17 4 12" />
      </svg>
    </CheckboxIndicator>
  </CheckboxRoot>
</template>
