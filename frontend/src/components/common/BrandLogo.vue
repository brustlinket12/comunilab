<script setup>
import { RouterLink } from 'vue-router'

defineProps({
  size: { type: String, default: 'md' },
  showText: { type: Boolean, default: true },
})
</script>

<template>
  <RouterLink to="/projects" class="inline-flex items-center gap-2.5 text-on-surface" aria-label="Ir a proyectos de ComuniLab">
    <svg
      :class="size === 'lg' ? 'h-12 w-12' : size === 'sm' ? 'h-6 w-6' : 'h-7 w-7'"
      viewBox="0 0 28 28"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      aria-hidden="true"
      class="shrink-0"
    >
      <circle cx="6.5" cy="10.5" r="2.3" fill="#F2EFE9" />
      <path d="M2.8 19.8C2.8 17.1 4.4 15 6.5 15C7.9 15 9.1 15.8 9.8 17" stroke="#F2EFE9" stroke-width="2.1" stroke-linecap="round" />
      <circle cx="21.5" cy="10.5" r="2.3" fill="#F2EFE9" />
      <path d="M25.2 19.8C25.2 17.1 23.6 15 21.5 15C20.1 15 18.9 15.8 18.2 17" stroke="#F2EFE9" stroke-width="2.1" stroke-linecap="round" />
      <circle cx="14" cy="7.5" r="2.75" fill="#FBBF24" />
      <path d="M8.8 20.2C8.8 16.5 11.1 13.6 14 13.6C16.9 13.6 19.2 16.5 19.2 20.2" stroke="#FBBF24" stroke-width="2.3" stroke-linecap="round" />
      <path d="M4.5 23.2C7.2 24.9 10.5 25.6 14 25.6C17.5 25.6 20.8 24.9 23.5 23.2" stroke="#FBBF24" stroke-width="1.9" stroke-linecap="round" />
    </svg>
    <span
      v-if="showText"
      :class="[
        'brand-wordmark font-display tracking-tight text-on-surface',
        size === 'lg' ? 'text-display-lg-mobile sm:text-display-lg' : size === 'sm' ? 'text-title-md' : 'text-headline-md',
      ]"
    >
      ComuniLab
    </span>
  </RouterLink>
</template>
