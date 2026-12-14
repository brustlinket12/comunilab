<script setup>
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import AppHeader from '@/components/layout/AppHeader.vue'
import FormSection from '@/components/common/FormSection.vue'
import IntakeField from '@/components/common/IntakeField.vue'
import { Button } from '@/components/ui/button'
import { Progress } from '@/components/ui/progress'
import { getFormConfig, getFormProgress, sectionHasData } from '@/data/forms'
import { getInterventionType, interventionTypes } from '@/data/projects'
import { findProject, getAnswers, saveAnswers, showToast } from '@/data/demoStore'

const route = useRoute()
const router = useRouter()

const project = computed(() => findProject(route.params.id))
const routeType = interventionTypes.find((type) => type.route === route.params.tipo)
const type = computed(() => routeType || getInterventionType(project.value?.typeId))
const form = computed(() => getFormConfig(type.value.id))

const answers = computed(() => (project.value ? getAnswers(project.value.id, type.value.id) : {}))
const saveStatus = ref('Borrador')
const showSavedBanner = ref(false)

const progress = computed(() => getFormProgress(form.value, answers.value))

async function persist(message) {
  if (!project.value) return

  try {
    await saveAnswers(project.value.id, type.value.id, answers.value)
    saveStatus.value = 'Avance guardado'
    showSavedBanner.value = true
    showToast(message)
  } catch (err) {
    showToast(err.message || 'No se pudo guardar el levantamiento.', 'error')
  }
}

function saveProgress() {
  return persist('Avance del levantamiento guardado.')
}

function submitIntake() {
  return persist('Levantamiento guardado y listo para revisión.')
}

function goToPlan() {
  if (!project.value) return
  router.push(`/projects/${project.value.id}/plan`)
}
</script>

<template>
  <div class="page-shell">
    <AppHeader :back-to="project ? `/projects/${project.id}` : '/projects'" back-label="Volver al proyecto">
      <span
        :class="[
          'hidden items-center rounded-full border px-2.5 py-1 font-body text-body-sm sm:inline-flex',
          saveStatus === 'Borrador'
            ? 'border-outline bg-surface-container text-on-variant'
            : 'border-outline bg-success-container text-on-success-container',
        ]"
      >
        {{ saveStatus }}
      </span>
    </AppHeader>

    <main v-if="project" class="mx-auto flex w-full max-w-4xl flex-1 flex-col gap-6 px-4 py-6 sm:px-6 sm:py-8">
      <!-- Proyecto activo -->
      <section aria-label="Proyecto activo" class="flex flex-col justify-between gap-3 rounded-lg border border-outline bg-surface p-4 sm:flex-row sm:items-center sm:p-6">
        <div class="flex min-w-0 flex-col gap-1">
          <div class="flex flex-wrap items-center gap-2">
            <span class="inline-flex items-center rounded-full bg-primary-container px-2.5 py-0.5 font-mono text-label-sm uppercase text-on-primary-container">
              {{ type.fullTitle }}
            </span>
            <span class="font-mono text-label-sm text-on-variant">Levantamiento de información</span>
          </div>
          <h1 class="font-display text-display-lg-mobile text-on-surface text-balance sm:text-display-lg">
            {{ project.name }}
          </h1>
          <p class="font-body text-body-sm text-on-variant">{{ form.description }}</p>
        </div>

        <Button type="button" variant="secondary" size="lg" class="w-full shrink-0 sm:w-auto" @click="saveProgress">
          Guardar avance
        </Button>
      </section>

      <!-- Progreso y navegación entre secciones -->
      <section aria-label="Progreso del levantamiento" class="flex flex-col gap-3 rounded-lg border border-outline bg-surface p-3 sm:p-4">
        <div class="flex flex-wrap items-center justify-between gap-2">
          <span class="font-mono text-label-sm uppercase tracking-wider text-on-variant">
            Progreso · {{ progress.completed }} de {{ progress.total }} secciones con datos
          </span>
          <span class="font-mono text-label-sm text-terracotta tabular-nums">{{ progress.percent }}%</span>
        </div>
        <Progress :value="progress.percent" />
        <div class="grid grid-cols-2 gap-1.5 sm:grid-cols-5">
          <a
            v-for="section in form.sections"
            :key="section.id"
            :href="`#sec-${section.id}`"
            :class="[
              'flex items-center gap-2 rounded border px-2.5 py-2 font-mono text-label-sm transition-colors',
              sectionHasData(section, answers)
                ? 'border-terracotta/60 bg-success-container text-on-success-container'
                : 'border-outline bg-surface-low text-on-variant hover:text-on-surface',
            ]"
          >
            <span class="tabular-nums">{{ String(section.id).padStart(2, '0') }}</span>
            <span class="truncate">{{ section.title }}</span>
          </a>
        </div>
      </section>

      <!-- Formulario continuo -->
      <form class="flex flex-col gap-6" novalidate @submit.prevent="submitIntake">
        <FormSection v-for="section in form.sections" :id="section.id" :key="section.id" :title="section.title">
          <div v-for="field in section.fields" :key="field.key" :class="field.full ? 'sm:col-span-2' : ''">
            <IntakeField
              :field="field"
              :model-value="answers[field.key]"
              @update:model-value="answers[field.key] = $event"
            />
          </div>
        </FormSection>

        <div v-if="showSavedBanner" class="saved-banner flex flex-col gap-1">
          <span class="font-display text-title-md text-on-success-container">Levantamiento guardado para análisis</span>
          <p class="font-body text-body-md text-on-surface">
            La información quedó estructurada y lista para revisarse junto con el plan de trabajo.
          </p>
          <div class="pt-1">
            <Button type="button" size="sm" @click="goToPlan">Ir al plan de trabajo →</Button>
          </div>
        </div>

        <footer class="flex flex-col-reverse justify-between gap-3 border-t border-outline pt-4 sm:flex-row sm:items-center">
          <Button type="button" variant="outline" size="lg" class="w-full sm:w-auto" @click="saveProgress">Guardar avance</Button>
          <Button type="submit" size="lg" class="w-full sm:w-auto">Guardar y continuar</Button>
        </footer>
      </form>
    </main>

    <main v-else class="mx-auto flex w-full max-w-3xl flex-1 flex-col items-center justify-center gap-4 px-6 py-16 text-center">
      <span class="eyebrow text-terracotta">EXPEDIENTE NO ENCONTRADO</span>
      <h1 class="font-display text-headline-lg text-on-surface">No encontramos este proyecto</h1>
      <p class="font-body text-body-md text-on-variant">Vuelve al archivo para elegir un expediente activo.</p>
      <Button @click="router.push('/projects')">Volver a proyectos</Button>
    </main>
  </div>
</template>
