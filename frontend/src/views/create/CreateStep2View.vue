<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import AppHeader from '@/components/layout/AppHeader.vue'
import StepIndicator from '@/components/common/StepIndicator.vue'
import InterventionIcon from '@/components/common/InterventionIcon.vue'
import { Button } from '@/components/ui/button'
import { interventionTypes } from '@/data/projects'
import { showToast, store } from '@/data/demoStore'

const router = useRouter()
// El diseño de Stitch muestra Desarrollo comunitario preseleccionado.
const selectedTypeId = ref(store.wizard.typeId || 'desarrollo-comunitario')

function selectType(typeId) {
  selectedTypeId.value = typeId
  store.wizard.typeId = typeId
}

function goNext() {
  if (!selectedTypeId.value) return
  if (!store.wizard.name.trim()) {
    showToast('Primero escribe el nombre del proyecto.', 'error')
    router.push('/projects/new')
    return
  }
  store.wizard.typeId = selectedTypeId.value
  router.push('/projects/new/confirm')
}

function goCancel() {
  showToast('Creación de proyecto cancelada.', 'info')
  router.push('/projects')
}
</script>

<template>
  <div class="page-shell">
    <AppHeader back-to="/projects" back-label="Volver a proyectos" />

    <main class="mx-auto flex w-full max-w-4xl flex-1 flex-col gap-6 px-4 py-6 sm:px-6 sm:py-8">
      <section aria-label="Encabezado de creación" class="flex flex-col gap-2">
        <h1 class="font-display text-display-lg-mobile text-on-surface text-balance sm:text-display-lg">
          Crear nuevo proyecto
        </h1>
      </section>

      <StepIndicator :current="2" />

      <section aria-label="Paso 2: Tipo de intervención" class="flex flex-1 flex-col gap-4">
        <div class="flex flex-col gap-1.5">
          <span class="eyebrow text-terracotta">FORMULARIO DE DIAGNÓSTICO</span>
          <h2 class="font-display text-headline-lg text-on-surface text-balance">
            ¿Qué tipo de intervención deseas desarrollar?
          </h2>
          <p class="max-w-2xl font-body text-body-md text-on-variant text-pretty">
            Selecciona el ámbito que mejor representa el propósito de tu proyecto. Esta elección determinará el formulario de diagnóstico que utilizarás.
          </p>
        </div>

        <div role="radiogroup" aria-label="Modalidad de diagnóstico" class="grid grid-cols-1 items-stretch gap-4 md:grid-cols-2">
          <button
            v-for="(type, index) in interventionTypes"
            :key="type.id"
            type="button"
            role="radio"
            :aria-checked="selectedTypeId === type.id"
            :class="[
              'group flex h-full cursor-pointer flex-col justify-between gap-4 rounded-lg border p-4 text-left transition-colors duration-state-change sm:p-6',
              selectedTypeId === type.id
                ? 'border-terracotta bg-surface-container ring-1 ring-terracotta'
                : 'border-outline bg-surface hover:border-terracotta hover:bg-surface-low',
            ]"
            @click="selectType(type.id)"
          >
            <div class="flex flex-col gap-3">
              <div class="flex items-center justify-between gap-3">
                <div class="flex items-center gap-2.5">
                  <span class="font-mono text-mono-md text-terracotta tabular-nums">{{ String(index + 1).padStart(2, '0') }}</span>
                  <span class="inline-flex h-9 w-9 shrink-0 items-center justify-center rounded-lg border border-outline bg-surface-container text-on-surface">
                    <InterventionIcon :name="type.icon" class="h-5 w-5" />
                  </span>
                </div>
                <span
                  :class="[
                    'inline-flex h-6 w-6 shrink-0 items-center justify-center rounded-full border-2 transition-colors',
                    selectedTypeId === type.id ? 'border-terracotta bg-primary' : 'border-outline bg-surface-low',
                  ]"
                  aria-hidden="true"
                >
                  <svg v-if="selectedTypeId === type.id" viewBox="0 0 24 24" class="h-3.5 w-3.5 text-on-primary" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
                    <polyline points="20 6 9 17 4 12" />
                  </svg>
                </span>
              </div>

              <div class="flex flex-col gap-1">
                <h3 class="font-display text-headline-md text-on-surface">{{ type.title }}</h3>
                <p class="font-body text-body-sm text-terracotta">{{ type.subtitle }}</p>
              </div>

              <p class="font-body text-body-md text-on-variant text-pretty">{{ type.description }}</p>
            </div>
          </button>
        </div>
      </section>

      <footer class="flex flex-col-reverse justify-between gap-3 border-t border-outline pt-4 sm:flex-row sm:items-center">
        <div class="flex flex-col items-stretch gap-2.5 sm:flex-row sm:items-center">
          <Button type="button" variant="outline" size="lg" class="w-full sm:w-auto" @click="goCancel">Cancelar</Button>
          <Button type="button" variant="secondary" size="lg" class="w-full sm:w-auto" @click="router.push('/projects/new')">← Anterior</Button>
        </div>
        <Button type="button" size="lg" class="w-full sm:w-auto" :disabled="!selectedTypeId" @click="goNext">
          Siguiente →
        </Button>
      </footer>
    </main>
  </div>
</template>
