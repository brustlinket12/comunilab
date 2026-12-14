<script setup>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import AppHeader from '@/components/layout/AppHeader.vue'
import StepIndicator from '@/components/common/StepIndicator.vue'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { showToast, store } from '@/data/demoStore'

const router = useRouter()
const canContinue = computed(() => store.wizard.name.trim().length > 0)

function goNext() {
  if (!canContinue.value) return
  router.push('/projects/new/type')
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
        <p class="max-w-2xl font-body text-body-lg text-on-variant text-pretty">
          Define tu intervención y selecciona el tipo de diagnóstico que necesitas para comenzar.
        </p>
      </section>

      <StepIndicator :current="1" />

      <form class="flex flex-1 flex-col justify-between gap-6" @submit.prevent="goNext">
        <section aria-label="Paso 1: Nombre del proyecto" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
          <div class="flex flex-col gap-1">
            <div class="flex items-center justify-between gap-2">
              <span class="eyebrow text-terracotta">IDENTIFICACIÓN</span>
              <span class="eyebrow text-on-variant">OBLIGATORIO</span>
            </div>
            <label for="project-name" class="font-display text-headline-lg text-on-surface">Nombre del proyecto</label>
            <p class="font-body text-body-md text-on-variant text-pretty">
              Escribe un título claro que identifique la intervención y la comunidad o sector donde se ejecutará.
            </p>
          </div>

          <Input
            id="project-name"
            v-model="store.wizard.name"
            type="text"
            placeholder="Ej. Fortalecimiento comunitario en San Miguel"
            class="min-h-[48px] text-body-lg"
          />
        </section>

        <footer class="flex flex-col-reverse justify-between gap-3 border-t border-outline pt-4 sm:flex-row sm:items-center">
          <div class="flex flex-col items-stretch gap-2.5 sm:flex-row sm:items-center">
            <Button type="button" variant="outline" size="lg" class="w-full sm:w-auto" @click="goCancel">Cancelar</Button>
          </div>
          <Button type="submit" size="lg" :disabled="!canContinue" class="w-full sm:w-auto">
            Siguiente →
          </Button>
        </footer>
      </form>
    </main>
  </div>
</template>
