<script setup>
import { computed, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuth } from '@clerk/vue'
import BrandLogo from '@/components/common/BrandLogo.vue'
import ProjectStatusBadge from '@/components/common/ProjectStatusBadge.vue'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import {
  Dialog,
  DialogContent,
  DialogDescription,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog'
import { deleteProject, logoutDemo, showToast, store } from '@/data/demoStore'
import { api } from '@/lib/api'

const router = useRouter()
const { isSignedIn, signOut } = useAuth()
const activeFilter = ref('ALL')
const search = ref('')
const sortBy = ref('created-desc')
const deleteTarget = ref(null)
const deleteDialogOpen = ref(false)

const filterOptions = [
  { value: 'ALL', label: 'TODOS' },
  { value: 'NUEVO', label: 'NUEVOS' },
  { value: 'CON PLAN', label: 'CON PLAN' },
]

const metrics = computed(() => ({
  ALL: store.projects.length,
  NUEVO: store.projects.filter((project) => project.status === 'NUEVO').length,
  'CON PLAN': store.projects.filter((project) => project.status === 'CON PLAN').length,
}))

const filteredProjects = computed(() => {
  const query = search.value.trim().toLowerCase()
  const result = store.projects.filter((project) => {
    const matchesFilter = activeFilter.value === 'ALL' || project.status === activeFilter.value
    const matchesSearch =
      !query ||
      project.name.toLowerCase().includes(query) ||
      project.location.toLowerCase().includes(query)
    return matchesFilter && matchesSearch
  })

  return [...result].sort((a, b) => {
    if (sortBy.value === 'alpha-asc') return a.name.localeCompare(b.name, 'es')
    if (sortBy.value === 'updated-desc') return b.updatedAt.localeCompare(a.updatedAt)
    return b.createdAt.localeCompare(a.createdAt)
  })
})

function resetFilters() {
  search.value = ''
  activeFilter.value = 'ALL'
}

function openProject(project) {
  router.push(`/projects/${project.id}`)
}

function askDelete(project) {
  deleteTarget.value = project
  deleteDialogOpen.value = true
}

async function confirmDelete() {
  if (!deleteTarget.value) return

  const target = deleteTarget.value

  try {
    if (isSignedIn.value && /^\d+$/.test(String(target.id))) {
      await api.deleteProject(target.id)
    }

    deleteProject(target.id)
    showToast('Proyecto eliminado del archivo.', 'info')
  } catch (err) {
    showToast(err.message || 'No se pudo eliminar el proyecto.', 'error')
  } finally {
    deleteDialogOpen.value = false
    deleteTarget.value = null
  }
}

async function handleLogout() {
  try {
    if (isSignedIn.value) {
      await signOut.value()
    }
  } catch (err) {
    showToast(err.message || 'No se pudo cerrar la sesión de Clerk.', 'error')
  }

  logoutDemo()
  showToast('Sesión cerrada.', 'info')
  router.push('/login')
}
</script>

<template>
  <div class="page-shell p-2 sm:p-4 lg:p-6">
    <div class="mx-auto flex w-full max-w-7xl flex-1 flex-col gap-2 sm:gap-4">
      <!-- Barra superior bento -->
      <header class="flex flex-wrap items-center justify-between gap-3 rounded-lg bg-surface px-4 py-3 sm:px-6">
        <BrandLogo class="order-1" />

        <div role="group" aria-label="Filtrar por estado" class="order-3 grid w-full grid-cols-3 items-center gap-1.5 sm:flex sm:w-auto sm:flex-wrap sm:gap-2 lg:order-2">
          <button
            v-for="filter in filterOptions"
            :key="filter.value"
            type="button"
            :class="[
              'inline-flex min-h-[40px] items-center justify-center gap-1.5 whitespace-nowrap rounded-full border px-2 py-1.5 font-mono text-label-sm transition-colors sm:gap-2 sm:px-3.5',
              activeFilter === filter.value
                ? 'border-on-surface bg-on-surface text-surface'
                : 'border-outline bg-surface text-on-surface hover:bg-surface-low',
            ]"
            @click="activeFilter = filter.value"
          >
            <span>{{ filter.label }}</span>
            <span
              :class="[
                'rounded-full px-1.5 py-0.5 tabular-nums sm:px-2',
                filter.value === 'ALL'
                  ? 'bg-warning-container text-on-warning-container'
                  : filter.value === 'CON PLAN'
                    ? 'bg-success-container text-on-success-container'
                    : 'bg-surface-container text-on-surface',
              ]"
            >
              {{ metrics[filter.value] }}
            </span>
          </button>
        </div>

        <Button type="button" class="order-2 rounded-full bg-on-surface px-4 text-surface hover:bg-on-surface/90 lg:order-3" @click="handleLogout">
          Cerrar sesión
        </Button>
      </header>

      <!-- Retícula bento principal -->
      <main class="grid flex-1 grid-cols-1 items-stretch gap-2 sm:gap-4 lg:grid-cols-12">
        <aside aria-label="Resumen del archivo" class="flex flex-col items-center justify-center gap-4 rounded-lg border border-outline bg-surface p-4 text-center sm:p-6 lg:col-span-3">
          <span class="eyebrow text-terracotta">ARCHIVO · {{ store.session?.mode === 'demo' ? 'DEMO' : '2026' }}</span>

          <div class="flex flex-col items-center gap-3">
            <h1 class="font-display text-display-lg-mobile text-on-surface text-balance sm:text-display-lg">
              Proyectos en marcha
            </h1>
            <div class="h-1 w-12 rounded-full bg-terracotta" aria-hidden="true" />
          </div>
        </aside>

        <section aria-label="Listado principal de proyectos" class="flex flex-col gap-2 sm:gap-4 lg:col-span-9">
          <!-- Controles -->
          <div class="flex flex-col justify-between gap-2.5 rounded-lg bg-surface p-3 sm:flex-row sm:items-center">
            <div class="relative min-w-0 flex-1">
              <svg class="pointer-events-none absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-on-variant" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
                <circle cx="11" cy="11" r="8" />
                <path d="m21 21-4.3-4.3" />
              </svg>
              <Input
                v-model="search"
                type="search"
                placeholder="Buscar por nombre o ubicación..."
                aria-label="Buscar proyectos por nombre o ubicación"
                class="min-h-[40px] rounded-full pl-9"
              />
            </div>

            <div class="flex w-full shrink-0 items-center gap-2 sm:w-auto">
              <Select v-model="sortBy">
                <SelectTrigger class="min-h-[40px] rounded-full" aria-label="Ordenar proyectos">
                  <SelectValue placeholder="Recientes" />
                </SelectTrigger>
                <SelectContent>
                  <SelectItem value="created-desc">Recientes</SelectItem>
                  <SelectItem value="updated-desc">Última modificación</SelectItem>
                  <SelectItem value="alpha-asc">Alfabético (A–Z)</SelectItem>
                </SelectContent>
              </Select>
            </div>
          </div>

          <!-- Estado vacío -->
          <div v-if="filteredProjects.length === 0" class="flex flex-col justify-between gap-3 rounded-lg bg-surface p-6 sm:flex-row sm:items-center">
            <div class="flex flex-col gap-0.5">
              <p class="font-body text-title-md text-on-surface">
                {{ store.projects.length === 0 ? 'Tu archivo está vacío' : 'Sin coincidencias en el archivo' }}
              </p>
              <p class="font-body text-body-sm text-on-variant">
                {{ store.projects.length === 0 ? 'Crea el primer proyecto para iniciar un levantamiento.' : 'Prueba con otro término de búsqueda o cambia el filtro de estado.' }}
              </p>
            </div>
            <Button v-if="store.projects.length > 0" variant="outline" size="sm" class="rounded-full" @click="resetFilters">Restablecer</Button>
          </div>

          <!-- Bloque cálido de expedientes -->
          <div class="flex flex-1 flex-col gap-4 rounded-lg bg-canvas p-4 sm:p-6">
            <div class="grid grid-cols-1 items-stretch gap-4 md:grid-cols-2">
              <!-- Bloque de creación -->
              <RouterLink
                to="/projects/new"
                class="flex h-full flex-col justify-between gap-3 rounded-lg border border-dashed border-outline bg-surface/60 p-4 text-left text-on-variant transition-colors hover:border-terracotta hover:bg-surface hover:text-on-surface sm:flex-row sm:items-center sm:p-6"
              >
                <div class="flex flex-col gap-0.5">
                  <span class="eyebrow text-terracotta">+ Nuevo proyecto</span>
                  <span class="font-headline text-title-md text-on-surface">Iniciar una nueva intervención</span>
                </div>
                <span class="inline-flex min-h-[36px] w-full shrink-0 items-center justify-center rounded-full bg-primary px-4 py-1.5 font-body text-label-lg text-on-primary sm:w-auto">
                  Crear
                </span>
              </RouterLink>

              <!-- Tarjetas de proyecto -->
              <article
                v-for="(project, index) in filteredProjects"
                :key="project.id"
                role="link"
                tabindex="0"
                :class="[
                  'flex h-full cursor-pointer flex-col justify-between gap-2 rounded-lg border border-outline bg-surface p-4 transition-colors hover:border-terracotta hover:bg-surface-low sm:p-6',
                  index === 0 ? 'border-t-2 border-t-on-surface' : '',
                ]"
                :aria-label="`Abrir proyecto ${project.name}`"
                @click="openProject(project)"
                @keydown.enter="openProject(project)"
              >
                <div class="flex flex-col gap-2">
                  <div class="flex items-start justify-between gap-3">
                    <ProjectStatusBadge :status="project.status" />
                  </div>
                  <h2 :class="['font-headline text-on-surface text-balance', index === 0 ? 'text-headline-lg' : 'text-headline-md']">
                    {{ project.name }}
                  </h2>
                  <p class="font-body text-body-sm text-on-variant">
                    {{ project.location }} ·
                    {{ project.status === 'CON PLAN' ? 'Plan estructurado y auditado' : `Levantamiento: ${project.completedFields} / ${project.totalFields} campos` }}
                  </p>
                </div>

                <div class="flex flex-wrap items-center justify-between gap-x-3 gap-y-1.5 border-t border-outline pt-3">
                  <span class="meta-text">Creado {{ project.createdLabel }} · Mod. {{ project.updatedLabel }}</span>
                  <div class="flex items-center gap-2">
                    <button
                      type="button"
                      class="rounded px-2 py-1 font-mono text-label-sm text-on-error-container hover:bg-error-container"
                      @click.stop="askDelete(project)"
                    >
                      Eliminar
                    </button>
                  </div>
                </div>
              </article>
            </div>
          </div>
        </section>
      </main>
    </div>

    <!-- Modal de confirmación para eliminar -->
    <Dialog v-model:open="deleteDialogOpen">
      <DialogContent>
        <DialogHeader>
          <span class="eyebrow text-on-error-container">CONFIRMACIÓN</span>
          <DialogTitle>Eliminar expediente</DialogTitle>
          <DialogDescription>
            ¿Deseas eliminar «{{ deleteTarget?.name }}» del archivo? Esta acción no se puede deshacer.
          </DialogDescription>
        </DialogHeader>
        <DialogFooter>
          <Button variant="outline" @click="deleteDialogOpen = false">Cancelar</Button>
          <Button variant="destructive" @click="confirmDelete">Eliminar proyecto</Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  </div>
</template>
