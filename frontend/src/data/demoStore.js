import { reactive } from 'vue'
import { BASE_PROJECTS, getInterventionType, mapApiProject } from './projects'
import { createEmptyAnswers, formConfigs, getFormProgress } from './forms'
import { createWorkPlan } from './workplan'
import { api } from '@/lib/api'

const SESSION_KEY = 'comunilab_demo_session'

function readSession() {
  try {
    return JSON.parse(sessionStorage.getItem(SESSION_KEY) || 'null')
  } catch {
    return null
  }
}

function todayIso() {
  return new Date().toISOString().slice(0, 10)
}

// Respuestas de ejemplo para que el proyecto de San Miguel muestre un
// levantamiento ya completo cuando se visita por primera vez.
const sanMiguelAnswers = createEmptyAnswers(formConfigs['desarrollo-comunitario'])
Object.assign(sanMiguelAnswers, {
  location: 'Cantón San Miguel, Sector El Mirador',
  population_total: { value: '3200', unknown: false },
  housing_count: { value: '740', unknown: false },
  community_characteristics:
    'Asentamiento periurbano en ladera, con crecimiento reciente y acceso por calle de tierra.',
  community_orgs: ['junta_comunal', 'comites_agua_infra'],
  leadership: 'activo',
  participation: 'moderada',
  roads: 'deterioro',
  housing: 'mixta',
  public_spaces: 'Una cancha sin iluminación y sin áreas verdes',
  community_infrastructure: 'Casa comunal en uso, requiere techo nuevo',
  water: 'racionada',
  electricity: 'parcial',
  sanitation: 'fosas',
  waste: 'esporadica',
  connectivity: 'intermitente',
  priority_deficits:
    'Falta de drenaje pluvial en calle principal y racionamiento de agua potable.',
  affected_population: '260 familias de la zona baja',
  identified_causes: 'Crecimiento sin planificación y falta de inversión municipal',
  intervention_needs: 'Mejoramiento de acceso vial, comité de gestión hídrica y alumbrado.',
  available_resources: 'Junta comunal activa, mano de obra vecinal y terreno municipal.',
})

export const store = reactive({
  session: readSession(),
  projects: BASE_PROJECTS.map((project) => ({ ...project })),
  remoteLoaded: false,
  formsLoaded: {},
  plansLoaded: {},
  wizard: {
    name: '',
    typeId: null,
  },
  formAnswers: {
    'san-miguel:desarrollo-comunitario': sanMiguelAnswers,
  },
  planDrafts: {},
  toast: {
    visible: false,
    message: '',
    type: 'success',
  },
})

let toastTimer = null

export function showToast(message, type = 'success') {
  store.toast.message = message
  store.toast.type = type
  store.toast.visible = true
  window.clearTimeout(toastTimer)
  toastTimer = window.setTimeout(() => {
    store.toast.visible = false
  }, 3600)
}

export function hideToast() {
  store.toast.visible = false
}

// Carga los proyectos del backend para el usuario autenticado con Clerk.
export async function loadRemoteProjects() {
  await api.me()
  const projects = await api.listProjects()
  store.projects = projects.map(mapApiProject)
  store.remoteLoaded = true
}

// Carga los formularios guardados de un proyecto y los deja en el store.
export async function loadProjectForms(projectId) {
  if (!store.remoteLoaded || store.formsLoaded[projectId]) return

  const forms = await api.listForms(projectId)

  for (const form of forms) {
    store.formAnswers[`${projectId}:${form.form_type}`] = form.data

    const project = findProject(projectId)
    const config = formConfigs[form.form_type]

    if (project && config) {
      const progress = getFormProgress(config, form.data)
      project.completedFields = progress.completed
      project.totalFields = progress.total
      if (progress.completed === progress.total) project.status = 'CON PLAN'
    }
  }

  store.formsLoaded[projectId] = true
}

// Carga el plan de trabajo guardado de un proyecto.
export async function loadProjectPlan(projectId) {
  if (!store.remoteLoaded || store.plansLoaded[projectId]) return

  const report = await api.getPlan(projectId)

  if (report?.data) {
    store.planDrafts[projectId] = report.data
  }

  store.plansLoaded[projectId] = true
}

export function loginDemo(user = 'Modo demostración', mode = 'demo') {
  store.session = { user, mode }
  try {
    sessionStorage.setItem(SESSION_KEY, JSON.stringify(store.session))
  } catch {
    // La aplicación funciona igual si el navegador bloquea sessionStorage.
  }
}

export function logoutDemo() {
  store.session = null
  try {
    sessionStorage.removeItem(SESSION_KEY)
  } catch {
    // Sin sesión persistida; no se requiere acción adicional.
  }
}

export function findProject(projectId) {
  return store.projects.find((project) => project.id === projectId)
}

export function createProject({ name, typeId }) {
  const today = todayIso()
  const project = {
    id: `proj-${Date.now()}`,
    name,
    location: 'Por definir',
    status: 'NUEVO',
    typeId,
    createdAt: today,
    createdLabel: 'Hoy',
    updatedAt: today,
    updatedLabel: 'Hoy',
    completedFields: 0,
    totalFields: 5,
    summary: `Expediente inicial para una intervención de ${getInterventionType(typeId).title.toLowerCase()}.`,
  }
  store.projects.unshift(project)
  return project
}

export function deleteProject(projectId) {
  const index = store.projects.findIndex((project) => project.id === projectId)
  if (index >= 0) store.projects.splice(index, 1)
}

export function getAnswers(projectId, typeId) {
  const key = `${projectId}:${typeId}`
  if (!store.formAnswers[key]) {
    store.formAnswers[key] = createEmptyAnswers(formConfigs[typeId])
  }
  return store.formAnswers[key]
}

export async function saveAnswers(projectId, typeId, answers) {
  if (store.remoteLoaded) {
    await api.saveForm(projectId, typeId, answers)
  }

  store.formAnswers[`${projectId}:${typeId}`] = answers
  const project = findProject(projectId)
  if (!project) return
  const progress = getFormProgress(formConfigs[typeId], answers)
  project.completedFields = progress.completed
  project.updatedAt = todayIso()
  project.updatedLabel = 'Hoy'
  if (progress.completed === progress.total && project.status === 'NUEVO') {
    project.status = 'CON PLAN'
  }
}

export function getPlanDraft(project) {
  if (!store.planDrafts[project.id] && !store.remoteLoaded) {
    // Solo el modo demostración usa la plantilla local.
    store.planDrafts[project.id] = createWorkPlan(project.name)
  }
  return store.planDrafts[project.id] || null
}

export async function saveProjectPlan(projectId, plan) {
  if (store.remoteLoaded) {
    const report = await api.savePlan(projectId, plan)
    store.planDrafts[projectId] = report?.data || plan
    return
  }

  store.planDrafts[projectId] = plan
}

export async function generateProjectReport(projectId) {
  if (!store.remoteLoaded) {
    throw new Error('Inicia sesión para generar el informe con IA.')
  }

  const report = await api.generateReport(projectId)
  if (report?.data) {
    store.planDrafts[projectId] = report.data
  }
  store.plansLoaded[projectId] = true

  const project = findProject(projectId)
  if (project) project.status = 'CON PLAN'

  return report?.data
}
