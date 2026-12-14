<script setup>
import { computed } from 'vue'
import { hideToast, store } from '@/data/demoStore'

const typeClass = computed(() => {
  if (store.toast.type === 'error') return 'border-error/60 bg-error-container text-on-error-container'
  if (store.toast.type === 'info') return 'border-outline bg-surface-container text-on-surface'
  return 'border-success/50 bg-success-container text-on-success-container'
})
</script>

<template>
  <Transition
    enter-active-class="transition duration-180 ease-out"
    enter-from-class="translate-y-3 opacity-0"
    enter-to-class="translate-y-0 opacity-100"
    leave-active-class="transition duration-120 ease-in"
    leave-from-class="translate-y-0 opacity-100"
    leave-to-class="translate-y-3 opacity-0"
  >
    <div
      v-if="store.toast.visible"
      class="fixed bottom-4 right-4 z-[100] flex max-w-sm items-start gap-3 rounded-lg border p-4 shadow-xl"
      :class="typeClass"
      role="status"
      aria-live="polite"
    >
      <span class="mt-0.5 flex h-5 w-5 shrink-0 items-center justify-center rounded-full border border-current/40">
        <svg v-if="store.toast.type === 'success'" viewBox="0 0 24 24" class="h-3 w-3" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <polyline points="20 6 9 17 4 12" />
        </svg>
        <span v-else class="font-mono text-xs">i</span>
      </span>
      <p class="font-body text-body-md">{{ store.toast.message }}</p>
      <button type="button" class="ml-auto text-current/70 hover:text-current" aria-label="Cerrar notificación" @click="hideToast">
        <svg viewBox="0 0 24 24" class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
          <path d="M18 6 6 18M6 6l12 12" />
        </svg>
      </button>
    </div>
  </Transition>
</template>
