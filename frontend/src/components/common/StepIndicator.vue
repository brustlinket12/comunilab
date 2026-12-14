<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'

const props = defineProps({
  current: { type: Number, default: 1 },
})

const steps = [
  { number: 1, to: '/projects/new' },
  { number: 2, to: '/projects/new/type' },
  { number: 3, to: '/projects/new/confirm' },
]

const progressWidth = computed(() => `${props.current * 33.333}%`)

function stepClass(step) {
  if (step === props.current) return 'bg-primary text-on-primary'
  if (step < props.current) return 'border border-outline bg-success-container text-on-success-container'
  return 'border border-outline bg-surface-container text-on-variant'
}
</script>

<template>
  <nav aria-label="Progreso de creación" class="rounded-lg border border-outline bg-surface p-3 sm:p-4">
    <ol class="grid grid-cols-3 items-center gap-2 sm:gap-4">
      <li v-for="step in steps" :key="step.number" class="flex justify-center">
        <span v-if="step.number === current" aria-current="step" :aria-label="`Paso ${step.number}`" class="inline-flex items-center justify-center rounded-full p-1">
          <span :class="['inline-flex h-8 w-8 shrink-0 items-center justify-center rounded-full font-mono text-label-sm tabular-nums', stepClass(step.number)]">
            {{ step.number }}
          </span>
        </span>
        <RouterLink v-else :to="step.to" :aria-label="`Ir al paso ${step.number}`" class="inline-flex items-center justify-center rounded-full p-1 transition-colors hover:bg-surface-low">
          <span :class="['inline-flex h-8 w-8 shrink-0 items-center justify-center rounded-full font-mono text-label-sm tabular-nums', stepClass(step.number)]">
            {{ step.number }}
          </span>
        </RouterLink>
      </li>
    </ol>
    <div class="mt-3 h-1 w-full overflow-hidden rounded-full bg-surface-container">
      <div class="h-1 bg-terracotta transition-all duration-state-change" :style="{ width: progressWidth }" />
    </div>
  </nav>
</template>
