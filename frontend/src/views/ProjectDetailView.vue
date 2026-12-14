<script setup>
import { computed, ref } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuth } from '@clerk/vue'
import AppHeader from '@/components/layout/AppHeader.vue'
import ProjectStatusBadge from '@/components/common/ProjectStatusBadge.vue'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Progress } from '@/components/ui/progress'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog'
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuSeparator,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu'
import { getFormConfig, getFormProgress, sectionHasData } from '@/data/forms'
import { getInterventionType, formatDateLong } from '@/data/projects'
import {
  deleteProject,
  findProject,
  generateProjectReport,
  getAnswers,
  getPlanDraft,
  showToast,
} from '@/data/demoStore'
import { api } from '@/lib/api'

const route = useRoute()
const router = useRouter()
const { isSignedIn } = useAuth()

const project = computed(() => findProject(route.params.id))
const type = computed(() => getInterventionType(project.value?.typeId))
const form = computed(() => getFormConfig(project.value?.typeId))
const answers = computed(() =>
  project.value ? getAnswers(project.value.id, type.value.id) : {}
)
const progress = computed(() => getFormProgress(form.value, answers.value))
const plan = computed(() => (project.value ? getPlanDraft(project.value) : null))
const hasReport = computed(() => Boolean(plan.value))
const deleteOpen = ref(false)
const isGenerating = ref(false)
const generateError = ref('')

const formLink = computed(() =>
  project.value ? `/projects/${project.value.id}/levantamiento/${type.value.route}` : '/projects'
)
const planLink = computed(() => (project.value ? `/projects/${project.value.id}/plan` : '/projects'))

function openForm() {
  router.push(formLink.value)
}

function openPlan() {
  router.push(planLink.value)
}

async function generateReport() {
  if (!project.value) return

  isGenerating.value = true
  generateError.value = ''

  try {
    await generateProjectReport(project.value.id)
    showToast('Informe generado y guardado en el proyecto.')
  } catch (err) {
    generateError.value = err.message || 'No se pudo generar el informe.'
    showToast(generateError.value, 'error')
  } finally {
    isGenerating.value = false
  }
}

async function confirmDelete() {
  if (!project.value) return

  try {
    if (isSignedIn.value && /^\d+$/.test(String(project.value.id))) {
      await api.deleteProject(project.value.id)
    }

    deleteProject(project.value.id)
    deleteOpen.value = false
    showToast('Expediente eliminado del archivo.', 'info')
    router.push('/projects')
  } catch (err) {
    showToast(err.message || 'No se pudo eliminar el expediente.', 'error')
  }
}
</script>

<template>
  <div class="page-shell">
    <AppHeader back-to="/projects" back-label="Volver a proyectos">
      <ProjectStatusBadge v-if="project" :status="project.status" class="hidden sm:inline-flex" />
    </AppHeader>

    <main v-if="project" class="mx-auto flex w-full max-w-5xl flex-1 flex-col gap-6 px-4 py-6 sm:px-6 sm:py-8">
      <!-- Encabezado del expediente -->
      <section class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-8">
        <div class="flex flex-col justify-between gap-4 lg:flex-row lg:items-start">
          <div class="flex min-w-0 flex-1 flex-col gap-2">
            <div class="flex flex-wrap items-center gap-2">
              <span class="inline-flex items-center rounded-full bg-primary-container px-2.5 py-0.5 font-mono text-label-sm uppercase text-on-primary-container">
                {{ type.fullTitle }}
              </span>
              <ProjectStatusBadge :status="project.status" />
              <span class="font-mono text-label-sm text-on-variant tabular-nums">Expediente {{ project.id }}</span>
            </div>
            <h1 class="font-display text-display-lg-mobile text-on-surface text-balance sm:text-display-lg">
              {{ project.name }}
            </h1>
            <p class="max-w-3xl font-body text-body-lg text-on-variant text-pretty">{{ project.summary }}</p>
          </div>

          <div class="flex shrink-0 flex-col gap-2">
            <Button size="lg" @click="openForm">Abrir levantamiento</Button>
            <Button variant="secondary" size="lg" :disabled="isGenerating" @click="generateReport">
              {{ isGenerating ? 'Generando informe…' : (hasReport ? 'Regenerar informe IA' : 'Generar informe IA') }}
            </Button>
            <Button variant="outline" size="lg" @click="openPlan">Ver informe</Button>
            <p v-if="generateError" class="max-w-xs font-body text-body-sm text-on-error-container">{{ generateError }}</p>
            <DropdownMenu>
              <DropdownMenuTrigger as-child>
                <Button variant="outline" size="lg" aria-label="Más acciones del proyecto">
                  Más acciones
                  <svg viewBox="0 0 24 24" class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                    <path d="m6 9 6 6 6-6" />
                  </svg>
                </Button>
              </DropdownMenuTrigger>
              <DropdownMenuContent align="end" class="w-52">
                <DropdownMenuLabel>Acciones del expediente</DropdownMenuLabel>
                <DropdownMenuItem @select="openForm">Editar levantamiento</DropdownMenuItem>
                <DropdownMenuItem @select="openPlan">Abrir plan de trabajo</DropdownMenuItem>
                <DropdownMenuSeparator />
                <DropdownMenuItem variant="destructive" @select="deleteOpen = true">Eliminar expediente</DropdownMenuItem>
              </DropdownMenuContent>
            </DropdownMenu>
          </div>
        </div>

        <div class="grid grid-cols-2 gap-3 border-t border-outline pt-4 sm:grid-cols-4">
          <div class="flex flex-col gap-0.5">
            <span class="eyebrow text-on-variant">Ubicación</span>
            <span class="font-body text-body-md text-on-surface">{{ project.location }}</span>
          </div>
          <div class="flex flex-col gap-0.5">
            <span class="eyebrow text-on-variant">Creado</span>
            <span class="font-body text-body-md text-on-surface">{{ formatDateLong(project.createdAt) }}</span>
          </div>
          <div class="flex flex-col gap-0.5">
            <span class="eyebrow text-on-variant">Modificado</span>
            <span class="font-body text-body-md text-on-surface">{{ project.updatedLabel }}</span>
          </div>
          <div class="flex flex-col gap-0.5">
            <span class="eyebrow text-on-variant">Levantamiento</span>
            <span class="font-body text-body-md text-on-surface tabular-nums">{{ progress.completed }} / {{ progress.total }} secciones</span>
          </div>
        </div>
      </section>

      <Tabs default-value="resumen">
        <TabsList>
          <TabsTrigger value="resumen">Resumen</TabsTrigger>
          <TabsTrigger value="levantamiento">Levantamiento</TabsTrigger>
          <TabsTrigger value="plan">Plan de trabajo</TabsTrigger>
        </TabsList>

        <!-- Resumen -->
        <TabsContent value="resumen">
          <div class="grid grid-cols-1 gap-4 lg:grid-cols-3">
            <div class="flex flex-col gap-4 lg:col-span-2">
              <section class="flex flex-col gap-2 rounded-lg border border-outline bg-surface p-4 sm:p-6">
                <h2 class="font-display text-title-md text-terracotta">Resumen del expediente</h2>
                <p class="font-body text-body-md text-on-surface">{{ project.summary }}</p>
                <div class="rounded-lg border border-outline bg-surface-low p-3">
                  <p class="eyebrow text-on-variant">Diagnóstico de referencia</p>
                  <p v-if="plan" class="mt-1 font-body text-body-md text-on-surface">{{ plan.diagnosis }}</p>
                  <p v-else class="mt-1 font-body text-body-md text-on-variant">
                    Aún no hay informe generado. Usa «Generar informe IA» cuando el levantamiento esté guardado.
                  </p>
                </div>
                <div v-if="plan?.audit" class="rounded-lg border border-outline bg-surface-low p-3">
                  <p class="eyebrow text-on-variant">Resultado de la auditoría</p>
                  <p class="mt-1 font-body text-body-md text-on-surface">{{ plan.audit.overall }}</p>
                </div>
              </section>

              <section class="flex flex-col gap-3 rounded-lg border border-outline bg-surface p-4 sm:p-6">
                <h2 class="font-display text-title-md text-terracotta">Ficha del proyecto</h2>
                <dl class="grid grid-cols-1 gap-3 sm:grid-cols-2">
                  <div class="confirm-panel flex flex-col gap-0.5">
                    <dt class="eyebrow text-on-variant">Modalidad</dt>
                    <dd class="font-body text-body-md text-on-surface">{{ type.fullTitle }}</dd>
                  </div>
                  <div class="confirm-panel flex flex-col gap-0.5">
                    <dt class="eyebrow text-on-variant">Estado</dt>
                    <dd class="font-body text-body-md text-on-surface">{{ project.status }}</dd>
                  </div>
                  <div class="confirm-panel flex flex-col gap-0.5">
                    <dt class="eyebrow text-on-variant">Ubicación</dt>
                    <dd class="font-body text-body-md text-on-surface">{{ project.location }}</dd>
                  </div>
                  <div class="confirm-panel flex flex-col gap-0.5">
                    <dt class="eyebrow text-on-variant">Campos completados</dt>
                    <dd class="font-body text-body-md text-on-surface tabular-nums">{{ progress.percent }}%</dd>
                  </div>
                </dl>
              </section>
            </div>

            <aside class="flex flex-col gap-4">
              <section class="flex flex-col gap-3 rounded-lg border border-outline bg-surface p-4 sm:p-6">
                <h2 class="font-display text-title-md text-terracotta">Documentos</h2>
                <div class="flex flex-col gap-2">
                  <button type="button" class="flex items-center justify-between gap-2 rounded-lg border border-outline bg-surface-low p-3 text-left transition-colors hover:border-terracotta" @click="openForm">
                    <span class="flex flex-col gap-0.5">
                      <span class="font-body text-label-lg text-on-surface">Levantamiento de información</span>
                      <span class="font-mono text-label-sm text-on-variant">{{ progress.completed }} de {{ progress.total }} secciones</span>
                    </span>
                    <Badge :variant="progress.percent === 100 ? 'success' : 'warning'">{{ progress.percent === 100 ? 'Completo' : 'En curso' }}</Badge>
                  </button>
                  <button type="button" class="flex items-center justify-between gap-2 rounded-lg border border-outline bg-surface-low p-3 text-left transition-colors hover:border-terracotta" @click="openPlan">
                    <span class="flex flex-col gap-0.5">
                      <span class="font-body text-label-lg text-on-surface">Informe y plan de acción</span>
                      <span class="font-mono text-label-sm text-on-variant">{{ hasReport ? 'Generado por IA · En revisión' : 'Sin generar' }}</span>
                    </span>
                    <Badge :variant="hasReport ? 'success' : 'warning'">{{ hasReport ? 'Disponible' : 'Pendiente' }}</Badge>
                  </button>
                  <div class="flex items-center justify-between gap-2 rounded-lg border border-dashed border-outline p-3 opacity-70">
                    <span class="flex flex-col gap-0.5">
                      <span class="font-body text-label-lg text-on-surface">Evidencias fotográficas</span>
                      <span class="font-mono text-label-sm text-on-variant">Módulo de demostración</span>
                    </span>
                    <Badge variant="outline">Pendiente</Badge>
                  </div>
                </div>
              </section>

              <section class="flex flex-col gap-2 rounded-lg border border-outline bg-surface p-4 sm:p-6">
                <h2 class="font-display text-title-md text-terracotta">Próximos pasos</h2>
                <ol class="flex flex-col gap-2 font-body text-body-sm text-on-variant">
                  <li class="flex gap-2"><span class="font-mono text-terracotta">01</span> Completar el levantamiento territorial.</li>
                  <li class="flex gap-2"><span class="font-mono text-terracotta">02</span> Revisar objetivos e indicadores del plan.</li>
                  <li class="flex gap-2"><span class="font-mono text-terracotta">03</span> Validar responsables y cronograma con la comunidad.</li>
                </ol>
              </section>
            </aside>
          </div>
        </TabsContent>

        <!-- Levantamiento -->
        <TabsContent value="levantamiento">
          <section class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-6">
            <div class="flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
              <div class="flex flex-col gap-0.5">
                <h2 class="font-display text-title-md text-terracotta">Avance del levantamiento</h2>
                <p class="font-body text-body-sm text-on-variant">{{ form.description }}</p>
              </div>
              <Button size="sm" @click="openForm">Continuar levantamiento</Button>
            </div>

            <div class="flex flex-col gap-2">
              <div class="flex items-center justify-between gap-2">
                <span class="font-body text-label-lg text-on-surface">{{ progress.completed }} de {{ progress.total }} secciones con datos</span>
                <span class="font-mono text-label-sm text-terracotta tabular-nums">{{ progress.percent }}%</span>
              </div>
              <Progress :value="progress.percent" />
            </div>

            <div class="grid grid-cols-1 gap-2 sm:grid-cols-2">
              <a
                v-for="section in form.sections"
                :key="section.id"
                :href="`${formLink}#sec-${section.id}`"
                class="flex items-center justify-between gap-2 rounded-lg border border-outline bg-surface-low p-3 transition-colors hover:border-terracotta"
              >
                <span class="flex items-center gap-2">
                  <span class="font-mono text-label-sm text-terracotta tabular-nums">{{ String(section.id).padStart(2, '0') }}</span>
                  <span class="font-body text-body-md text-on-surface">{{ section.title }}</span>
                </span>
                <Badge :variant="sectionHasData(section, answers) ? 'success' : 'new'">
                  {{ sectionHasData(section, answers) ? 'Con datos' : 'Pendiente' }}
                </Badge>
              </a>
            </div>
          </section>
        </TabsContent>

        <!-- Informe -->
        <TabsContent value="plan">
          <section class="flex flex-col gap-4 rounded-lg border border-outline bg-surface p-4 sm:p-6">
            <div class="flex flex-wrap items-center justify-between gap-2 border-b border-outline pb-3">
              <div class="flex flex-col gap-0.5">
                <h2 class="font-display text-title-md text-terracotta">Informe y plan de acción</h2>
                <p class="font-body text-body-sm text-on-variant">
                  Diagnóstico, plan de acción y auditoría generados con evidencia documental.
                </p>
              </div>
              <div class="flex flex-wrap gap-2">
                <Button size="sm" variant="outline" :disabled="isGenerating" @click="generateReport">
                  {{ isGenerating ? 'Generando…' : (hasReport ? 'Regenerar' : 'Generar informe') }}
                </Button>
                <Button v-if="hasReport" size="sm" @click="openPlan">Abrir informe completo</Button>
              </div>
            </div>

            <template v-if="plan">
              <div class="grid grid-cols-1 gap-3 sm:grid-cols-2">
                <div class="confirm-panel flex flex-col gap-1">
                  <span class="eyebrow text-terracotta">Diagnóstico comunitario</span>
                  <p class="font-body text-body-md text-on-surface">{{ plan.diagnosis }}</p>
                </div>
                <div class="confirm-panel flex flex-col gap-1">
                  <span class="eyebrow text-success">Objetivo general</span>
                  <p class="font-body text-body-md text-on-surface">{{ plan.generalObjective }}</p>
                </div>
              </div>

              <div class="flex flex-col gap-2">
                <p class="eyebrow text-on-variant">Actividades principales</p>
                <ul class="flex flex-col gap-2">
                  <li v-for="activity in plan.activities" :key="activity.id" class="flex items-start gap-2 rounded-lg border border-outline bg-surface-low p-3">
                    <span class="mt-0.5 font-mono text-label-sm text-terracotta tabular-nums">{{ activity.startMonth }}–{{ activity.endMonth }}</span>
                    <div class="flex flex-col gap-0.5">
                      <span class="font-body text-label-lg text-on-surface">{{ activity.name }}</span>
                      <span class="font-body text-body-sm text-on-variant">{{ activity.owner }} · {{ activity.resources }}</span>
                    </div>
                  </li>
                </ul>
              </div>

              <div v-if="plan.audit" class="grid grid-cols-1 gap-3 sm:grid-cols-2">
                <div class="flex flex-col gap-1 rounded-lg border border-outline bg-warning-container p-3">
                  <span class="eyebrow text-on-warning-container">Auditoría · problemas</span>
                  <ul v-if="plan.audit.issues?.length" class="flex list-disc flex-col gap-1 pl-4 font-body text-body-sm text-on-surface">
                    <li v-for="(item, index) in plan.audit.issues.slice(0, 4)" :key="index">{{ item }}</li>
                  </ul>
                  <p v-else class="font-body text-body-sm text-on-variant">Sin problemas registrados.</p>
                </div>
                <div class="confirm-panel flex flex-col gap-1">
                  <span class="eyebrow text-success">Auditoría · resultado</span>
                  <p class="font-body text-body-md text-on-surface">{{ plan.audit.overall }}</p>
                </div>
              </div>

              <div class="flex flex-wrap items-center gap-3 font-mono text-label-sm text-on-variant tabular-nums">
                <span>{{ plan.sources?.length || 0 }} fuentes documentales</span>
                <span v-if="plan.warnings?.length" class="text-on-warning-container">{{ plan.warnings.length }} advertencias</span>
                <span v-if="plan.generatedAt">Generado: {{ new Date(plan.generatedAt).toLocaleString('es-EC') }}</span>
              </div>
            </template>

            <div v-else class="confirm-panel flex flex-col gap-3">
              <p class="font-body text-body-md text-on-surface">
                Aún no hay un informe generado. Completa y guarda el levantamiento; luego ejecuta los agentes.
              </p>
              <Button size="sm" class="self-start" :disabled="isGenerating" @click="generateReport">
                {{ isGenerating ? 'Generando informe…' : 'Generar informe IA' }}
              </Button>
            </div>
          </section>
        </TabsContent>
      </Tabs>
    </main>

    <main v-else class="mx-auto flex w-full max-w-3xl flex-1 flex-col items-center justify-center gap-4 px-6 py-16 text-center">
      <span class="eyebrow text-terracotta">EXPEDIENTE NO ENCONTRADO</span>
      <h1 class="font-display text-headline-lg text-on-surface">No encontramos este proyecto</h1>
      <Button @click="router.push('/projects')">Volver a proyectos</Button>
    </main>

    <Dialog v-model:open="deleteOpen">
      <DialogContent>
        <DialogHeader>
          <span class="eyebrow text-on-error-container">CONFIRMACIÓN</span>
          <DialogTitle>Eliminar expediente</DialogTitle>
          <DialogDescription>
            ¿Deseas eliminar «{{ project?.name }}»? Esta acción no se puede deshacer.
          </DialogDescription>
        </DialogHeader>
        <DialogFooter>
          <Button variant="outline" @click="deleteOpen = false">Cancelar</Button>
          <Button variant="destructive" @click="confirmDelete">Eliminar proyecto</Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  </div>
</template>
