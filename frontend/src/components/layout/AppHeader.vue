<script setup>
import { RouterLink } from 'vue-router'
import BrandLogo from '@/components/common/BrandLogo.vue'

defineProps({
  backTo: { type: [String, Object], default: '' },
  backLabel: { type: String, default: 'Volver a proyectos' },
  maxWidth: { type: String, default: 'max-w-5xl' },
})
</script>

<template>
  <header class="topbar">
    <div :class="['mx-auto flex items-center justify-between gap-3 px-3 py-3 sm:px-6', maxWidth]">
      <RouterLink v-if="backTo" :to="backTo" class="quiet-link">
        ← {{ backLabel }}
      </RouterLink>
      <span v-else class="eyebrow text-on-variant">{{ backLabel }}</span>

      <div class="ml-auto flex min-w-0 items-center gap-3">
        <slot />
        <BrandLogo />
      </div>
    </div>
  </header>
</template>
