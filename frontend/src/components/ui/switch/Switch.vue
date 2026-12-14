<script setup>
import { SwitchRoot, SwitchThumb } from 'reka-ui'
import { cn } from '@/lib/utils'

defineProps({
  class: { type: [String, Array, Object], default: '' },
})
const model = defineModel({ type: Boolean, default: false })
</script>

<template>
  <SwitchRoot
    v-model="model"
    :class="
      cn(
        'peer inline-flex h-5 w-9 shrink-0 cursor-pointer items-center rounded-full border border-outline bg-surface-container transition-colors data-[state=checked]:border-terracotta data-[state=checked]:bg-terracotta disabled:cursor-not-allowed disabled:opacity-50',
        $props.class
      )
    "
  >
    <SwitchThumb
      class="pointer-events-none block h-4 w-4 rounded-full bg-on-surface shadow-sm transition-transform data-[state=checked]:translate-x-4 data-[state=unchecked]:translate-x-0 data-[state=checked]:bg-on-primary"
    />
  </SwitchRoot>
</template>
