<script setup>
import { computed, reactive, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import AppHeader from '@/components/layout/AppHeader.vue'
import ProjectStatusBadge from '@/components/common/ProjectStatusBadge.vue'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog'
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from '@/components/ui/accordion'
import { planOwners } from '@/data/workplan'
import {
  findProject,
  generateProjectReport,
  getPlanDraft,
  saveProjectPlan,
  showToast,
} from '@/data/demoStore'

const route = useRoute()
const router = useRouter()

const project = computed(() => findProject(route.params.id))
const plan = computed(() => (project.value ? getPlanDraft(project.value) : null))

const isEditing = ref(false)
const showSavedBanner = ref(false)
const exportOpen = ref(false)
const showAddPanel = ref(false)
const isGenerating = ref(false)
const generateError = ref('')

const months = [1, 2, 3, 4, 5, 6]
const newActivity = reactive({
  name: '',
  owner: planOwners[0],
  description: '',
  startMonth: 5,
  endMonth: 6,
  resources: '',
  indicator: '',
})

const activityNameError = ref('')

function toggleEdit() {
  isEditing.value = !isEditing.value
  if (isEditing.value) {
    showSavedBanner.value = false
    showToast('Modo de edición activado.', 'info')
  }
}

async function saveChanges() {
  if (!project.value) return

  try {
    await saveProjectPlan(project.value.id, plan.value)
    showSavedBanner.value = true
    showToast('Cambios guardados en el plan de trabajo.')
  } catch (err) {
    showToast(err.message || 'No se pudo guardar el plan de trabajo.', 'error')
  }
}

function updateMonth(activity, key, value) {
  activity[key] = Number(value)
  if (activity.startMonth > activity.endMonth) {
    if (key === 'startMonth') activity.endMonth = activity.startMonth
    else activity.startMonth = activity.endMonth
  }
}

function resetNewActivity() {
  newActivity.name = ''
  newActivity.owner = planOwners[0]
  newActivity.description = ''
  newActivity.startMonth = 5
  newActivity.endMonth = 6
  newActivity.resources = ''
  newActivity.indicator = ''
  activityNameError.value = ''
}

function addActivity() {
  if (!newActivity.name.trim()) {
    activityNameError.value = 'Escribe un nombre para la actividad.'
    return
  }
  plan.value.activities.push({
    id: `act-${Date.now()}`,
    name: newActivity.name.trim(),
    description: newActivity.description.trim() || 'Actividad operativa del plan de trabajo.',
    owner: newActivity.owner,
    startMonth: Math.min(newActivity.startMonth, newActivity.endMonth),
    endMonth: Math.max(newActivity.startMonth, newActivity.endMonth),
    resources: newActivity.resources.trim() || 'Recursos por definir',
    indicator: newActivity.indicator.trim() || 'Indicador por definir',
  })
  showToast('Actividad agregada al plan.')
  showSavedBanner.value = true
  resetNewActivity()
  showAddPanel.value = false
}

function removeActivity(activity) {
  plan.value.activities = plan.value.activities.filter((item) => item.id !== activity.id)
  showToast('Actividad eliminada del plan.', 'info')
}

function addObjective() {
  plan.value.specificObjectives.push('Nuevo objetivo específico por definir.')
}

function removeObjective(index) {
  plan.value.specificObjectives.splice(index, 1)
}

function addIndicator() {
  plan.value.indicators.push({
    id: `ind-${Date.now()}`,
    name: 'Nuevo indicador',
    target: 'Meta por definir',
    baseline: 'Línea base por definir',
    verification: 'Medio de verificación por definir',
  })
}

function removeIndicator(indicator) {
  plan.value.indicators = plan.value.indicators.filter((item) => item.id !== indicator.id)
}

function isActiveMonth(activity, month) {
  return month >= activity.startMonth && month <= activity.endMonth
}

function monthLabel(month) {
  return `Mes ${month}`
}

function formatGeneratedAt(source) {
  if (source?.generatedAt) {
    const date = new Date(source.generatedAt)
    if (!Number.isNaN(date.getTime())) {
      return date.toLocaleString('es-EC', {
        day: '2-digit',
        month: 'short',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit',
      })
    }
  }
  return source?.generatedDate || 'Sin fecha'
}

async function generateReport() {
  if (!project.value) return

  isGenerating.value = true
  generateError.value = ''

  try {
    await generateProjectReport(project.value.id)
    showSavedBanner.value = false
    showToast('Informe generado y guardado en el proyecto.')
  } catch (err) {
    generateError.value = err.message || 'No se pudo generar el informe.'
    showToast(generateError.value, 'error')
  } finally {
    isGenerating.value = false
  }
}

function planToMarkdown(source) {
  const lines = []
  lines.push(`# ${project.value?.name || 'Informe ComuniLab'}`, '')
  lines.push(`Generado: ${formatGeneratedAt(source)}`, '')
  lines.push('## Diagnóstico', '', source.diagnosis || 'No disponible', '')

  if (source.diagnosisDetail) {
    const detail = source.diagnosisDetail
    if (detail.mainProblem) lines.push(`**Problema principal:** ${detail.mainProblem}`, '')
    for (const [label, values] of [
      ['Causas', detail.causes],
      ['Necesidades', detail.needs],
      ['Recursos', detail.resources],
      ['Limitaciones', detail.limitations],
    ]) {
      if (values?.length) {
        lines.push(`**${label}:**`, ...values.map((item) => `- ${item}`), '')
      }
    }
  }

  lines.push('## Objetivo general', '', source.generalObjective || 'No disponible', '')
  lines.push('## Objetivos específicos', '')
  ;(source.specificObjectives || []).forEach((item, index) => {
    lines.push(`${index + 1}. ${item}`)
  })
  lines.push('', '## Actividades', '')

  ;(source.activities || []).forEach((activity, index) => {
    lines.push(
      `### ${index + 1}. ${activity.name}`,
      '',
      activity.description,
      '',
      `- Responsable: ${activity.owner}`,
      `- Periodo: Mes ${activity.startMonth} – Mes ${activity.endMonth}`,
      `- Recursos: ${activity.resources}`,
      `- Indicador: ${activity.indicator}`,
      '',
    )
  })

  lines.push('## Indicadores', '')
  ;(source.indicators || []).forEach((indicator, index) => {
    lines.push(
      `${index + 1}. **${indicator.name}** — meta: ${indicator.target}; ${indicator.baseline}; verificación: ${indicator.verification}`,
    )
  })

  lines.push('', '## Resultados esperados', '')
  ;(source.results || []).forEach((item) => lines.push(`- ${item}`))

  lines.push(
    '',
    '## Riesgos',
    '',
    source.risks || 'No disponibles',
    '',
    '## Observaciones',
    '',
    source.observations || 'Sin observaciones',
    '',
  )

  if (source.audit) {
    lines.push('## Auditoría crítica', '')
    for (const [label, values] of [
      ['Fortalezas', source.audit.strengths],
      ['Problemas', source.audit.issues],
      ['Supuestos no confirmados', source.audit.unconfirmedAssumptions],
      ['Recomendaciones', source.audit.recommendations],
    ]) {
      lines.push(`### ${label}`)
      if (values?.length) lines.push(...values.map((item) => `- ${item}`))
      else lines.push('- Sin registros.')
      lines.push('')
    }
    lines.push(`**Resultado general:** ${source.audit.overall}`, '')
  }

  lines.push('## Fuentes documentales', '')
  if (source.sources?.length) {
    source.sources.forEach((item) => {
      lines.push(
        `- ${item.document} — página ${item.page}, ${item.section} (${item.cited ? 'citada' : 'consultada'})`,
        `  > ${item.excerpt}`,
      )
    })
  } else {
    lines.push('Sin fuentes documentales registradas.')
  }

  if (source.warnings?.length) {
    lines.push('', '## Advertencias', '', ...source.warnings.map((item) => `- ${item}`))
  }

  return lines.join('\n')
}

function downloadMarkdown() {
  if (!plan.value) return

  const blob = new Blob([planToMarkdown(plan.value)], {
    type: 'text/markdown;charset=utf-8',
  })
  const url = URL.createObjectURL(blob)
  const link = document.createElement('a')
  const filename = (project.value?.name || 'informe')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-zA-Z0-9]+/g, '-')
    .toLowerCase()
  link.href = url
  link.download = `${filename || 'informe'}-comunilab.md`
  document.body.appendChild(link)
  link.click()
  link.remove()
  URL.revokeObjectURL(url)
  exportOpen.value = false
  showToast('Markdown descargado.')
}

function openProject() {
  if (project.value) router.push(`/projects/${project.value.id}`)
}
</script>

<template>
  <div class="page-shell">
    <AppHeader :back-to="project ? `/projects/${project.id}` : '/projects'" back-label="Volver al expediente">
      <ProjectStatusBadge v-if="project" :status="project.status" class="hidden sm:inline-flex" />
    </AppHeader>

    <main v-if="project && plan" class="mx-auto flex w-full max-w-5xl flex-1 flex-col gap-4 px-4 py-6 sm:gap-6 sm:px-6 sm:py-8">
      <!-- Encabezado del documento -->
      <section
        aria-label="Encabezado del plan de trabajo"
        class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8"
      >
        <div class="flex flex-col justify-between gap-4 lg:flex-row lg:items-start">
          <div class="flex min-w-0 flex-col gap-2">
            <div class="flex flex-wrap items-center gap-2">
              <span class="inline-flex items-center rounded-full bg-primary-container px-2.5 py-0.5 font-mono text-label-sm uppercase text-on-primary-container">
                Plan de Trabajo
              </span>
              <span class="inline-flex items-center rounded-full bg-warning-container px-2.5 py-0.5 font-mono text-label-sm text-on-warning-container">
                {{ isEditing ? 'Modo edición activo' : (plan.source === 'ai' ? 'Informe generado por IA' : 'Borrador técnico · Listo para revisión') }}
              </span>
              <span class="font-mono text-label-sm text-on-variant tabular-nums">
                Generado el {{ formatGeneratedAt(plan) }}
              </span>
            </div>

            <h1 class="font-display text-display-lg-mobile text-on-surface text-balance sm:text-display-lg">
              {{ project.name }}
            </h1>
            <p class="max-w-2xl font-body text-body-md text-on-variant text-pretty">
              Documento de planificación con diagnóstico, objetivos, actividades, cronograma, indicadores y riesgos.
            </p>
          </div>

          <div class="flex shrink-0 flex-col gap-2 sm:flex-row lg:flex-col xl:flex-row">
            <Button variant="outline" size="lg" :disabled="isGenerating" @click="generateReport">
              {{ isGenerating ? 'Generando…' : (plan.source === 'ai' ? 'Regenerar informe' : 'Generar informe IA') }}
            </Button>
            <Button variant="outline" size="lg" @click="exportOpen = true">
              <svg viewBox="0 0 20 20" class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" aria-hidden="true">
                <path d="M6 2.5H12L15.5 6V16.5C15.5 17.05 15.05 17.5 14.5 17.5H6C5.45 17.5 5 17.05 5 16.5V3.5C5 2.95 5.45 2.5 6 2.5Z" />
                <path d="M12 2.5V6H15.5" />
              </svg>
              Exportar
            </Button>
            <Button size="lg" @click="toggleEdit">
              {{ isEditing ? 'Finalizar edición' : 'Editar plan' }}
            </Button>
          </div>
        </div>

        <div class="grid grid-cols-2 gap-3 border-t border-outline pt-4 sm:grid-cols-4">
          <div class="flex flex-col gap-0.5">
            <span class="eyebrow text-on-variant">Actividades</span>
            <span class="font-body text-body-md text-on-surface tabular-nums">{{ plan.activities.length }}</span>
          </div>
          <div class="flex flex-col gap-0.5">
            <span class="eyebrow text-on-variant">Indicadores</span>
            <span class="font-body text-body-md text-on-surface tabular-nums">{{ plan.indicators.length }}</span>
          </div>
          <div class="flex flex-col gap-0.5">
            <span class="eyebrow text-on-variant">Horizonte</span>
            <span class="font-body text-body-md text-on-surface">6 meses</span>
          </div>
          <div class="flex flex-col gap-0.5">
            <span class="eyebrow text-on-variant">Estado</span>
            <span class="font-body text-body-md text-success">Borrador revisable</span>
          </div>
        </div>
      </section>

      <section
        v-if="plan.warnings?.length || generateError"
        aria-label="Advertencias del informe"
        class="flex flex-col gap-2 rounded-lg border border-outline bg-warning-container p-4 sm:p-6"
      >
        <span class="eyebrow text-on-warning-container">Advertencias de generación</span>
        <p v-if="generateError" class="font-body text-body-md text-on-error-container">{{ generateError }}</p>
        <ul v-if="plan.warnings?.length" class="flex list-disc flex-col gap-1 pl-5 font-body text-body-sm text-on-surface">
          <li v-for="(warning, index) in plan.warnings" :key="index">{{ warning }}</li>
        </ul>
      </section>

      <!-- Resumen ejecutivo -->
      <section aria-label="Resumen ejecutivo" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
          <h2 class="font-display text-title-md text-terracotta sm:text-headline-lg">Resumen ejecutivo</h2>
          <span class="eyebrow text-on-variant">Síntesis diagnóstica</span>
        </div>

        <div class="grid grid-cols-1 gap-4 md:grid-cols-2">
          <div class="confirm-panel flex flex-col gap-2">
            <span class="eyebrow text-terracotta">Diagnóstico comunitario</span>
            <p v-if="!isEditing" class="font-body text-body-lg text-on-surface text-pretty">{{ plan.diagnosis }}</p>
            <Textarea v-else v-model="plan.diagnosis" rows="3" aria-label="Diagnóstico comunitario" />
          </div>
          <div class="confirm-panel flex flex-col gap-2">
            <span class="eyebrow text-success">Objetivo general</span>
            <p v-if="!isEditing" class="font-body text-body-lg text-on-surface text-pretty">{{ plan.generalObjective }}</p>
            <Textarea v-else v-model="plan.generalObjective" rows="3" aria-label="Objetivo general" />
          </div>
        </div>
      </section>

      <!-- Objetivos específicos -->
      <section aria-label="Objetivos específicos" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
          <h2 class="font-display text-title-md text-terracotta sm:text-headline-lg">Objetivos específicos</h2>
          <span class="eyebrow text-on-variant">{{ plan.specificObjectives.length }} líneas de acción</span>
        </div>

        <div class="grid grid-cols-1 gap-4 md:grid-cols-2">
          <div
            v-for="(objective, index) in plan.specificObjectives"
            :key="index"
            class="confirm-panel flex items-start gap-3"
          >
            <span class="shrink-0 pt-0.5 font-mono text-mono-md text-terracotta tabular-nums">
              OE {{ String(index + 1).padStart(2, '0') }}
            </span>
            <div class="flex min-w-0 flex-1 flex-col gap-1.5">
              <p v-if="!isEditing" class="font-body text-body-lg text-on-surface text-pretty">{{ objective }}</p>
              <Input v-else v-model="plan.specificObjectives[index]" aria-label="Objetivo específico" />
            </div>
            <button
              v-if="isEditing && plan.specificObjectives.length > 1"
              type="button"
              class="rounded p-1 text-on-variant transition-colors hover:bg-error-container hover:text-on-error-container"
              aria-label="Eliminar objetivo"
              @click="removeObjective(index)"
            >
              <svg viewBox="0 0 24 24" class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">
                <path d="M18 6 6 18M6 6l12 12" />
              </svg>
            </button>
          </div>
        </div>

        <Button v-if="isEditing" variant="outline" size="sm" @click="addObjective">+ Agregar objetivo</Button>
      </section>

      <!-- Plan de actividades -->
      <section aria-label="Plan de actividades" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
        <div class="flex flex-wrap items-center justify-between gap-3 border-b border-outline pb-3">
          <div class="flex min-w-0 flex-col gap-0.5">
            <h2 class="font-display text-title-md text-terracotta sm:text-headline-lg">Plan de actividades</h2>
            <p class="font-body text-body-sm text-on-variant">
              Modifica responsables o periodos directamente desde la fila, o agrega nuevas actividades.
            </p>
          </div>
          <Button variant="secondary" size="sm" @click="showAddPanel = !showAddPanel">
            + Agregar actividad
          </Button>
        </div>

        <!-- Panel para agregar actividad -->
        <div v-if="showAddPanel" class="flex flex-col gap-4 rounded-lg border border-terracotta bg-surface-low p-4">
          <div class="flex items-center justify-between gap-2">
            <span class="font-display text-title-md text-terracotta">Nueva actividad</span>
            <button type="button" class="quiet-link" @click="showAddPanel = false">Cancelar</button>
          </div>

          <div class="grid grid-cols-1 gap-4 sm:grid-cols-2">
            <label class="flex flex-col gap-1.5">
              <span class="field-label">Nombre de la actividad</span>
              <Input v-model="newActivity.name" placeholder="Ej. Feria comunitaria de emprendimientos" />
              <span v-if="activityNameError" class="font-body text-body-sm text-on-error-container">{{ activityNameError }}</span>
            </label>

            <label class="flex flex-col gap-1.5">
              <span class="field-label">Responsable</span>
              <Select v-model="newActivity.owner">
                <SelectTrigger aria-label="Responsable de la nueva actividad">
                  <SelectValue />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem v-for="owner in planOwners" :key="owner" :value="owner">{{ owner }}</SelectItem>
                </SelectContent>
              </Select>
            </label>
          </div>

          <label class="flex flex-col gap-1.5">
            <span class="field-label">Descripción operativa</span>
            <Input v-model="newActivity.description" placeholder="Ej. Espacio abierto para presentar aprendizajes y vincular participantes." />
          </label>

          <div class="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
            <label class="flex flex-col gap-1.5">
              <span class="field-label">Mes de inicio</span>
              <Select :model-value="String(newActivity.startMonth)" @update:model-value="newActivity.startMonth = Number($event)">
                <SelectTrigger aria-label="Mes de inicio"><SelectValue /></SelectTrigger>
                <SelectContent>
                  <SelectItem v-for="month in months" :key="month" :value="String(month)">Mes {{ month }}</SelectItem>
                </SelectContent>
              </Select>
            </label>

            <label class="flex flex-col gap-1.5">
              <span class="field-label">Mes de cierre</span>
              <Select :model-value="String(newActivity.endMonth)" @update:model-value="newActivity.endMonth = Number($event)">
                <SelectTrigger aria-label="Mes de cierre"><SelectValue /></SelectTrigger>
                <SelectContent>
                  <SelectItem v-for="month in months" :key="month" :value="String(month)">Mes {{ month }}</SelectItem>
                </SelectContent>
              </Select>
            </label>

            <label class="flex flex-col gap-1.5">
              <span class="field-label">Recursos</span>
              <Input v-model="newActivity.resources" placeholder="Ej. Espacios comunitarios y equipos" />
            </label>

            <label class="flex flex-col gap-1.5">
              <span class="field-label">Indicador asociado</span>
              <Input v-model="newActivity.indicator" placeholder="Ej. Nivel de participación comunitaria" />
            </label>
          </div>

          <div class="flex justify-end">
            <Button @click="addActivity">Confirmar actividad</Button>
          </div>
        </div>

        <!-- Vista de tabla en escritorio -->
        <div class="hidden overflow-x-auto rounded-lg border border-outline md:block">
          <table class="w-full border-collapse text-left">
            <thead class="border-b border-outline bg-surface-low">
              <tr>
                <th class="px-3.5 py-3 font-mono text-label-sm uppercase text-on-variant">Actividad y descripción</th>
                <th class="px-3.5 py-3 font-mono text-label-sm uppercase text-on-variant">Responsable</th>
                <th class="px-3.5 py-3 font-mono text-label-sm uppercase text-on-variant">Periodo</th>
                <th class="px-3.5 py-3 font-mono text-label-sm uppercase text-on-variant">Recursos</th>
                <th class="px-3.5 py-3 font-mono text-label-sm uppercase text-on-variant">Indicador asociado</th>
              </tr>
            </thead>
            <tbody class="divide-y divide-outline">
              <tr v-for="(activity, index) in plan.activities" :key="activity.id" class="align-top transition-colors hover:bg-surface-low/60">
                <td class="min-w-[220px] px-3.5 py-3">
                  <div class="flex flex-col gap-1">
                    <div class="flex items-start justify-between gap-2">
                      <span class="font-body text-label-lg text-on-surface">{{ index + 1 }}. {{ activity.name }}</span>
                      <button
                        v-if="isEditing"
                        type="button"
                        class="shrink-0 rounded p-1 text-on-variant transition-colors hover:bg-error-container hover:text-on-error-container"
                        aria-label="Eliminar actividad"
                        @click="removeActivity(activity)"
                      >
                        <svg viewBox="0 0 24 24" class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                          <path d="M3 6h18M8 6V4h8v2M6 6l1 14h10l1-14" />
                        </svg>
                      </button>
                    </div>
                    <span class="font-body text-body-sm text-on-variant">{{ activity.description }}</span>
                  </div>
                </td>
                <td class="min-w-[150px] px-3.5 py-3">
                  <span v-if="!isEditing" class="font-body text-body-sm text-on-surface">{{ activity.owner }}</span>
                  <Select
                    v-if="isEditing"
                    :model-value="activity.owner"
                    @update:model-value="activity.owner = $event"
                  >
                    <SelectTrigger :aria-label="`Responsable de ${activity.name}`" class="mt-1 min-h-[40px]">
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem v-for="owner in planOwners" :key="owner" :value="owner">{{ owner }}</SelectItem>
                    </SelectContent>
                  </Select>
                </td>
                <td class="min-w-[185px] px-3.5 py-3">
                  <div v-if="!isEditing" class="font-body text-body-sm text-on-surface tabular-nums">
                    Mes {{ activity.startMonth }} – Mes {{ activity.endMonth }}
                  </div>
                  <div v-else class="flex items-center gap-1.5">
                    <Select :model-value="String(activity.startMonth)" @update:model-value="updateMonth(activity, 'startMonth', $event)">
                      <SelectTrigger :aria-label="`Mes de inicio de ${activity.name}`" class="min-h-[40px]">
                        <SelectValue />
                      </SelectTrigger>
                      <SelectContent>
                        <SelectItem v-for="month in months" :key="month" :value="String(month)">Mes {{ month }}</SelectItem>
                      </SelectContent>
                    </Select>
                    <span class="font-body text-body-sm text-on-variant">–</span>
                    <Select :model-value="String(activity.endMonth)" @update:model-value="updateMonth(activity, 'endMonth', $event)">
                      <SelectTrigger :aria-label="`Mes de cierre de ${activity.name}`" class="min-h-[40px]">
                        <SelectValue />
                      </SelectTrigger>
                      <SelectContent>
                        <SelectItem v-for="month in months" :key="month" :value="String(month)">Mes {{ month }}</SelectItem>
                      </SelectContent>
                    </Select>
                  </div>
                </td>
                <td class="min-w-[120px] px-3.5 py-3">
                  <span v-if="!isEditing" class="font-body text-body-sm text-on-variant">{{ activity.resources }}</span>
                  <Input v-else v-model="activity.resources" aria-label="Recursos de la actividad" class="min-h-[40px]" />
                </td>
                <td class="min-w-[130px] px-3.5 py-3">
                  <span v-if="!isEditing" class="inline-flex items-center rounded-full border border-outline bg-surface-container px-2.5 py-1 font-body text-body-sm text-on-surface">
                    {{ activity.indicator }}
                  </span>
                  <Input v-else v-model="activity.indicator" aria-label="Indicador de la actividad" class="min-h-[40px]" />
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <!-- Vista de tarjetas en móvil -->
        <div class="flex flex-col gap-3 md:hidden">
          <article
            v-for="(activity, index) in plan.activities"
            :key="activity.id"
            class="flex flex-col gap-3 rounded-lg border border-outline bg-surface-low p-4"
          >
            <div class="flex flex-col gap-1">
              <span class="font-mono text-label-sm text-terracotta tabular-nums">ACTIVIDAD {{ String(index + 1).padStart(2, '0') }}</span>
              <h3 class="font-display text-title-md text-on-surface">{{ activity.name }}</h3>
              <p class="font-body text-body-sm text-on-variant">{{ activity.description }}</p>
            </div>

            <div class="flex flex-col gap-2">
              <label class="flex flex-col gap-1">
                <span class="eyebrow text-on-variant">Responsable</span>
                <Select :model-value="activity.owner" @update:model-value="activity.owner = $event">
                  <SelectTrigger :aria-label="`Responsable de ${activity.name}`"><SelectValue /></SelectTrigger>
                  <SelectContent>
                    <SelectItem v-for="owner in planOwners" :key="owner" :value="owner">{{ owner }}</SelectItem>
                  </SelectContent>
                </Select>
              </label>
              <div class="grid grid-cols-2 gap-2">
                <label class="flex flex-col gap-1">
                  <span class="eyebrow text-on-variant">Inicio</span>
                  <Select :model-value="String(activity.startMonth)" @update:model-value="updateMonth(activity, 'startMonth', $event)">
                    <SelectTrigger :aria-label="`Mes de inicio de ${activity.name}`"><SelectValue /></SelectTrigger>
                    <SelectContent>
                      <SelectItem v-for="month in months" :key="month" :value="String(month)">Mes {{ month }}</SelectItem>
                    </SelectContent>
                  </Select>
                </label>
                <label class="flex flex-col gap-1">
                  <span class="eyebrow text-on-variant">Cierre</span>
                  <Select :model-value="String(activity.endMonth)" @update:model-value="updateMonth(activity, 'endMonth', $event)">
                    <SelectTrigger :aria-label="`Mes de cierre de ${activity.name}`"><SelectValue /></SelectTrigger>
                    <SelectContent>
                      <SelectItem v-for="month in months" :key="month" :value="String(month)">Mes {{ month }}</SelectItem>
                    </SelectContent>
                  </Select>
                </label>
              </div>
            </div>

            <div class="flex flex-col gap-1 border-t border-outline pt-2 font-body text-body-sm">
              <span class="text-on-variant"><strong class="font-medium text-on-surface">Recursos:</strong> {{ activity.resources }}</span>
              <span class="text-on-variant"><strong class="font-medium text-on-surface">Indicador:</strong> {{ activity.indicator }}</span>
            </div>

            <Button v-if="isEditing" variant="outline" size="sm" class="w-full" @click="removeActivity(activity)">
              Eliminar actividad
            </Button>
          </article>
        </div>
      </section>

      <!-- Cronograma -->
      <section aria-label="Cronograma de seis meses" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
          <h2 class="font-display text-title-md text-terracotta sm:text-headline-lg">Cronograma de ejecución (6 meses)</h2>
          <span class="eyebrow text-on-variant">Mes 1 – Mes 6</span>
        </div>

        <div class="overflow-x-auto">
          <div class="flex min-w-[540px] flex-col gap-2">
            <div class="grid grid-cols-12 items-center gap-2 border-b border-outline pb-2">
              <div class="col-span-5 font-mono text-label-sm uppercase text-on-variant">Actividad</div>
              <div class="col-span-7 grid grid-cols-6 gap-1 text-center">
                <span v-for="month in months" :key="month" class="font-mono text-label-sm text-on-variant tabular-nums">{{ monthLabel(month) }}</span>
              </div>
            </div>

            <div class="flex flex-col divide-y divide-outline">
              <div v-for="(activity, index) in plan.activities" :key="activity.id" class="grid grid-cols-12 items-center gap-2 py-2.5">
                <div class="col-span-5 min-w-0 pr-2">
                  <span class="block font-body text-body-sm text-on-surface">{{ index + 1 }}. {{ activity.name }}</span>
                  <span class="font-mono text-label-sm text-on-variant tabular-nums">
                    Mes {{ activity.startMonth }} – Mes {{ activity.endMonth }}
                  </span>
                </div>
                <div class="col-span-7 grid grid-cols-6 gap-1">
                  <div
                    v-for="month in months"
                    :key="month"
                    class="flex h-7 items-center justify-center rounded border border-outline bg-surface-low"
                  >
                    <div
                      v-if="isActiveMonth(activity, month)"
                      class="h-full w-full rounded bg-primary"
                      :title="`Mes ${month}`"
                    />
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Indicadores y resultados -->
      <section aria-label="Indicadores y resultados esperados" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
          <h2 class="font-display text-title-md text-terracotta sm:text-headline-lg">Indicadores y resultados esperados</h2>
          <span class="eyebrow text-on-variant">Seguimiento y metas</span>
        </div>

        <div class="grid grid-cols-1 gap-4 md:grid-cols-3">
          <article
            v-for="(indicator, index) in plan.indicators"
            :key="indicator.id"
            class="confirm-panel flex flex-col gap-2.5"
          >
            <div class="flex items-center justify-between gap-2">
              <span class="font-mono text-label-sm uppercase text-terracotta tabular-nums">IND {{ String(index + 1).padStart(2, '0') }}</span>
              <button
                v-if="isEditing"
                type="button"
                class="rounded p-1 text-on-variant hover:bg-error-container hover:text-on-error-container"
                aria-label="Eliminar indicador"
                @click="removeIndicator(indicator)"
              >
                <svg viewBox="0 0 24 24" class="h-3.5 w-3.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
                  <path d="M18 6 6 18M6 6l12 12" />
                </svg>
              </button>
            </div>
            <span class="font-body text-body-sm text-on-variant">{{ indicator.baseline }}</span>
            <Input v-if="isEditing" v-model="indicator.name" aria-label="Nombre del indicador" />
            <span v-else class="font-display text-title-md text-on-surface">{{ indicator.name }}</span>
            <label class="flex flex-col gap-1">
              <span class="eyebrow text-on-variant">Meta a 6 meses</span>
              <Input v-if="isEditing" v-model="indicator.target" aria-label="Meta del indicador" />
              <span v-else class="font-body text-body-md font-medium text-terracotta tabular-nums">{{ indicator.target }}</span>
            </label>
            <span class="font-body text-body-sm text-on-variant">Verificación: {{ indicator.verification }}</span>
          </article>
        </div>

        <Button v-if="isEditing" variant="outline" size="sm" class="self-start" @click="addIndicator">+ Agregar indicador</Button>

        <div class="confirm-panel flex flex-col gap-3">
          <span class="eyebrow text-success">Resultados esperados al cierre del semestre</span>
          <div class="grid grid-cols-1 gap-3 sm:grid-cols-2">
            <div v-for="(result, index) in plan.results" :key="index" class="flex items-start gap-2.5">
              <span class="mt-2 h-2 w-2 shrink-0 rounded-full bg-success" aria-hidden="true" />
              <div class="flex min-w-0 flex-1 flex-col gap-1">
                <p v-if="!isEditing" class="font-body text-body-md text-on-surface">{{ result }}</p>
                <Input v-else v-model="plan.results[index]" :aria-label="`Resultado ${index + 1}`" />
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- Riesgos y observaciones -->
      <section aria-label="Riesgos y observaciones" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
          <h2 class="font-display text-title-md text-terracotta sm:text-headline-lg">Riesgos y observaciones</h2>
          <span class="eyebrow text-on-variant">Mitigación operativa</span>
        </div>

        <div class="grid grid-cols-1 gap-4 md:grid-cols-2">
          <div class="flex flex-col gap-2 rounded-lg border border-outline bg-warning-container p-4">
            <span class="eyebrow text-on-warning-container">Riesgos identificados</span>
            <p v-if="!isEditing" class="font-body text-body-md text-on-surface text-pretty">{{ plan.risks }}</p>
            <Textarea v-else v-model="plan.risks" rows="3" aria-label="Riesgos identificados" />
          </div>
          <div class="confirm-panel flex flex-col gap-2">
            <span class="eyebrow text-on-variant">Observaciones técnicas</span>
            <p v-if="!isEditing" class="font-body text-body-md text-on-surface text-pretty">{{ plan.observations }}</p>
            <Textarea v-else v-model="plan.observations" rows="3" aria-label="Observaciones técnicas" />
          </div>
        </div>

        <div v-if="showSavedBanner" class="saved-banner flex flex-col gap-1">
          <span class="font-display text-title-md text-on-success-container">Cambios guardados en el plan de trabajo</span>
          <p class="font-body text-body-md text-on-surface">
            Las actualizaciones en actividades, responsables, cronograma e indicadores quedaron guardadas en el proyecto.
          </p>
        </div>
      </section>

      <!-- Auditoría crítica -->
      <section aria-label="Auditoría crítica" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
          <h2 class="font-display text-title-md text-terracotta sm:text-headline-lg">Auditoría crítica</h2>
          <span class="eyebrow text-on-variant">Control de calidad</span>
        </div>

        <div v-if="plan.audit" class="flex flex-col gap-4">
          <div class="grid grid-cols-1 gap-4 md:grid-cols-2">
            <div class="confirm-panel flex flex-col gap-2">
              <span class="eyebrow text-success">Fortalezas</span>
              <ul v-if="plan.audit.strengths?.length" class="flex list-disc flex-col gap-1 pl-5 font-body text-body-sm text-on-surface">
                <li v-for="(item, index) in plan.audit.strengths" :key="index">{{ item }}</li>
              </ul>
              <p v-else class="font-body text-body-sm text-on-variant">Sin fortalezas registradas.</p>
            </div>
            <div class="flex flex-col gap-2 rounded-lg border border-outline bg-warning-container p-4">
              <span class="eyebrow text-on-warning-container">Problemas encontrados</span>
              <ul v-if="plan.audit.issues?.length" class="flex list-disc flex-col gap-1 pl-5 font-body text-body-sm text-on-surface">
                <li v-for="(item, index) in plan.audit.issues" :key="index">{{ item }}</li>
              </ul>
              <p v-else class="font-body text-body-sm text-on-variant">Sin problemas registrados.</p>
            </div>
            <div class="confirm-panel flex flex-col gap-2">
              <span class="eyebrow text-terracotta">Supuestos no confirmados</span>
              <ul v-if="plan.audit.unconfirmedAssumptions?.length" class="flex list-disc flex-col gap-1 pl-5 font-body text-body-sm text-on-surface">
                <li v-for="(item, index) in plan.audit.unconfirmedAssumptions" :key="index">{{ item }}</li>
              </ul>
              <p v-else class="font-body text-body-sm text-on-variant">Sin supuestos pendientes.</p>
            </div>
            <div class="confirm-panel flex flex-col gap-2">
              <span class="eyebrow text-success">Recomendaciones</span>
              <ul v-if="plan.audit.recommendations?.length" class="flex list-disc flex-col gap-1 pl-5 font-body text-body-sm text-on-surface">
                <li v-for="(item, index) in plan.audit.recommendations" :key="index">{{ item }}</li>
              </ul>
              <p v-else class="font-body text-body-sm text-on-variant">Sin recomendaciones registradas.</p>
            </div>
          </div>
          <div class="confirm-panel flex flex-col gap-2">
            <span class="eyebrow text-terracotta">Resultado general</span>
            <p class="font-body text-body-md text-on-surface text-pretty">{{ plan.audit.overall }}</p>
          </div>
        </div>
        <div v-else class="confirm-panel flex flex-col gap-2">
          <span class="eyebrow text-on-variant">Auditoría no disponible</span>
          <p class="font-body text-body-md text-on-variant">
            Este informe no tiene auditoría registrada. Regenera el informe con IA para ejecutar al Auditor crítico.
          </p>
        </div>
      </section>

      <!-- Fuentes y evidencias -->
      <section aria-label="Fuentes y evidencias" class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
        <div class="flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
          <h2 class="font-display text-title-md text-terracotta sm:text-headline-lg">Fuentes y evidencias</h2>
          <span class="eyebrow text-on-variant">{{ plan.sources?.length || 0 }} fragmentos documentales</span>
        </div>

        <div v-if="plan.sources?.length" class="grid grid-cols-1 gap-3 md:grid-cols-2">
          <article
            v-for="source in plan.sources"
            :key="source.chunk_id"
            class="confirm-panel flex flex-col gap-2"
          >
            <div class="flex items-start justify-between gap-2">
              <span class="font-body text-label-lg text-on-surface">{{ source.document }}</span>
              <span
                :class="[
                  'shrink-0 rounded-full px-2 py-0.5 font-mono text-label-sm',
                  source.cited
                    ? 'bg-success-container text-on-success-container'
                    : 'bg-surface-container text-on-variant',
                ]"
              >
                {{ source.cited ? 'Citada' : 'Consultada' }}
              </span>
            </div>
            <span class="font-mono text-label-sm text-on-variant tabular-nums">
              Página {{ source.page }} · {{ source.section }}
            </span>
            <p class="font-body text-body-sm text-on-surface text-pretty">{{ source.excerpt }}</p>
            <span v-if="source.citedBy?.length" class="font-body text-body-sm text-on-variant">
              Usada por: {{ source.citedBy.join(', ') }}
            </span>
          </article>
        </div>
        <div v-else class="confirm-panel flex flex-col gap-2">
          <span class="eyebrow text-on-warning-container">Sin fuentes registradas</span>
          <p class="font-body text-body-md text-on-surface">
            Este informe no registra fuentes documentales. Regenera el informe con IA para recuperar evidencia del corpus RAG.
          </p>
        </div>

        <Accordion v-if="plan.references?.length" type="single" collapsible default-value="ref-0">
          <AccordionItem v-for="(reference, index) in plan.references" :key="index" :value="`ref-${index}`">
            <AccordionTrigger>
              <span class="font-body text-label-lg text-on-surface">{{ reference.title }}</span>
            </AccordionTrigger>
            <AccordionContent>
              <p class="text-pretty">{{ reference.detail }}</p>
            </AccordionContent>
          </AccordionItem>
        </Accordion>
      </section>

      <!-- Acciones inferiores -->
      <footer class="flex flex-col-reverse justify-between gap-3 border-t border-outline pt-4 sm:flex-row sm:items-center">
        <div class="flex flex-col gap-2 sm:flex-row">
          <Button variant="outline" size="lg" class="w-full sm:w-auto" @click="exportOpen = true">Exportar</Button>
          <Button variant="secondary" size="lg" class="w-full sm:w-auto" @click="openProject">Volver al expediente</Button>
        </div>
        <div class="flex flex-col gap-2 sm:flex-row">
          <Button variant="outline" size="lg" class="w-full sm:w-auto" :disabled="isGenerating" @click="generateReport">
            {{ isGenerating ? 'Generando…' : 'Regenerar informe' }}
          </Button>
          <Button size="lg" class="w-full sm:w-auto" @click="saveChanges">Guardar cambios</Button>
        </div>
      </footer>
    </main>

    <main v-else-if="project" class="mx-auto flex w-full max-w-3xl flex-1 flex-col items-center justify-center gap-4 px-6 py-16 text-center">
      <span class="eyebrow text-terracotta">INFORME PENDIENTE</span>
      <h1 class="font-display text-headline-lg text-on-surface">Genera el informe de {{ project.name }}</h1>
      <p class="font-body text-body-md text-on-variant">
        El levantamiento debe estar guardado. Al generar, ComuniLab recupera evidencia documental,
        ejecuta el Diagnosticador, el Diseñador y el Auditor, y guarda el informe en PostgreSQL.
      </p>
      <div class="flex flex-col gap-2 sm:flex-row">
        <Button size="lg" :disabled="isGenerating" @click="generateReport">
          {{ isGenerating ? 'Generando informe…' : 'Generar informe con IA' }}
        </Button>
        <Button variant="outline" size="lg" @click="router.push(`/projects/${project.id}`)">Volver al expediente</Button>
      </div>
      <p v-if="generateError" class="font-body text-body-sm text-on-error-container">{{ generateError }}</p>
    </main>

    <main v-else class="mx-auto flex w-full max-w-3xl flex-1 flex-col items-center justify-center gap-4 px-6 py-16 text-center">
      <span class="eyebrow text-terracotta">EXPEDIENTE NO ENCONTRADO</span>
      <h1 class="font-display text-headline-lg text-on-surface">No encontramos este plan de trabajo</h1>
      <p class="font-body text-body-md text-on-variant">Vuelve al archivo para elegir un expediente activo.</p>
      <Button @click="router.push('/projects')">Volver a proyectos</Button>
    </main>

    <!-- Modal de exportación -->
    <Dialog v-model:open="exportOpen">
      <DialogContent>
        <DialogHeader>
          <span class="eyebrow text-terracotta">Exportación documental</span>
          <DialogTitle>Exportar informe</DialogTitle>
          <DialogDescription>
            El informe «{{ project?.name }}» incluye diagnóstico, plan de acción, auditoría y fuentes documentales.
          </DialogDescription>
        </DialogHeader>

        <div v-if="plan" class="flex flex-col gap-1 rounded-lg border border-outline bg-surface-low p-3 font-body text-body-sm text-on-surface tabular-nums">
          <span><strong class="font-medium">Actividades incluidas:</strong> {{ plan.activities?.length || 0 }} (Mes 1 a Mes 6)</span>
          <span><strong class="font-medium">Indicadores:</strong> {{ plan.indicators?.length || 0 }} con metas definidas</span>
          <span><strong class="font-medium">Objetivos específicos:</strong> {{ plan.specificObjectives?.length || 0 }}</span>
          <span><strong class="font-medium">Fuentes documentales:</strong> {{ plan.sources?.length || 0 }}</span>
        </div>

        <div class="flex flex-col-reverse gap-2 pt-2 sm:flex-row sm:justify-end">
          <Button variant="outline" @click="exportOpen = false">Volver al plan</Button>
          <Button @click="downloadMarkdown">Descargar Markdown</Button>
        </div>
      </DialogContent>
    </Dialog>
  </div>
</template>
