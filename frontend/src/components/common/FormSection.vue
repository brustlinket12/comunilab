<script setup>
defineProps({
  id: { type: Number, required: true },
  title: { type: String, required: true },
})
</script>

<template>
  <section
    :id="`sec-${id}`"
    :data-section="id"
    :aria-label="`Sección ${id}: ${title}`"
    class="scroll-mt-24 rounded-lg border border-outline bg-surface p-4 sm:p-8"
  >
    <div class="mb-4 flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
      <h2 class="font-display text-title-md text-terracotta text-balance sm:text-headline-lg">
        {{ title }}
      </h2>
      <span class="eyebrow text-on-variant">Sección {{ String(id).padStart(2, '0') }}</span>
    </div>
    <div class="grid grid-cols-1 gap-4 sm:grid-cols-2">
      <slot />
    </div>
  </section>
</template>
