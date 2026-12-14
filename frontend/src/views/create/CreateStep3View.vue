<script setup>
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuth } from '@clerk/vue'
import AppHeader from '@/components/layout/AppHeader.vue'
import StepIndicator from '@/components/common/StepIndicator.vue'
import { Button } from '@/components/ui/button'
import { getInterventionType, mapApiProject } from '@/data/projects'
import { createProject, showToast, store } from '@/data/demoStore'
import { api } from '@/lib/api'

const router = useRouter()
const { isLoaded, isSignedIn } = useAuth()
const isSubmitting = ref(false)
const error = ref('')

const projectName = computed(() => store.wizard.name.trim() || 'Fortalecimiento comunitario en San Miguel')
const selectedType = computed(() => getInterventionType(store.wizard.typeId || 'desarrollo-comunitario'))

function goCancel() {
  showToast('Creación de proyecto cancelada.', 'info')
  router.push('/projects')
}

async function submitProject() {
  if (isSubmitting.value) return

  error.value = ''
  isSubmitting.value = true
  const typeId = selectedType.value.id
  const name = projectName.value

  try {
    let project

    if (isLoaded.value && isSignedIn.value) {
      const created = await api.createProject({
        name,
        description: `Expediente inicial para una intervención de ${selectedType.value.title.toLowerCase()}.`,
        type_id: typeId,
      })
      project = mapApiProject(created)
      store.projects.unshift(project)
    } else {
      project = createProject({ name, typeId })
    }

    store.wizard.name = ''
    store.wizard.typeId = null
    showToast('Expediente creado. Completa el levantamiento de información.')
    router.push(`/projects/${project.id}/levantamiento/${getInterventionType(typeId).route}`)
  } catch (err) {
    error.value = err.message || 'No se pudo crear el proyecto en el servidor.'
    showToast(error.value, 'error')
  } finally {
    isSubmitting.value = false
  }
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

      <StepIndicator :current="3" />

      <form class="flex flex-1 flex-col justify-between gap-6" @submit.prevent="submitProject">
        <section aria-label="Paso 3: Confirmación" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
          <div class="flex flex-col gap-1 border-b border-outline pb-3">
            <span class="eyebrow text-terracotta">CONFIRMACIÓN</span>
            <h2 class="font-display text-headline-lg text-on-surface">Revisa los datos antes de continuar</h2>
            <p class="font-body text-body-md text-on-variant">
              Se preparará el expediente inicial con el formulario de diagnóstico seleccionado.
            </p>
          </div>

          <dl class="grid grid-cols-1 gap-4 sm:grid-cols-2">
            <div class="confirm-panel flex flex-col gap-1.5">
              <dt class="eyebrow text-on-variant">NOMBRE DEL PROYECTO</dt>
              <dd class="font-display text-title-md text-on-surface text-balance">{{ projectName }}</dd>
            </div>
            <div class="confirm-panel flex flex-col gap-1.5">
              <dt class="eyebrow text-on-variant">MODALIDAD DE DIAGNÓSTICO</dt>
              <dd class="font-display text-title-md text-terracotta text-balance">{{ selectedType.title }}</dd>
              <dd class="font-body text-body-sm text-on-variant text-pretty">{{ selectedType.subtitle }}</dd>
            </div>
          </dl>

          <div
            v-if="error"
            role="alert"
            aria-live="polite"
            class="rounded-lg border border-outline bg-error-container px-3 py-2 font-body text-body-sm text-on-error-container"
          >
            {{ error }}
          </div>
        </section>

        <footer class="flex flex-col-reverse justify-between gap-3 border-t border-outline pt-4 sm:flex-row sm:items-center">
          <div class="flex flex-col items-stretch gap-2.5 sm:flex-row sm:items-center">
            <Button type="button" variant="outline" size="lg" class="w-full sm:w-auto" @click="goCancel">Cancelar</Button>
            <Button type="button" variant="secondary" size="lg" class="w-full sm:w-auto" @click="router.push('/projects/new/type')">← Anterior</Button>
          </div>
          <Button type="submit" size="lg" class="w-full sm:w-auto" :disabled="isSubmitting">
            {{ isSubmitting ? 'Creando expediente…' : 'Continuar' }}
          </Button>
        </footer>
      </form>
    </main>
  </div>
</template>
