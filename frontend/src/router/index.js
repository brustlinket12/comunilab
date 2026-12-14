import { createRouter, createWebHistory } from 'vue-router'
import { getToken } from '@clerk/vue'
import LoginView from '@/views/LoginView.vue'
import SignUpView from '@/views/SignUpView.vue'
import ProjectsView from '@/views/ProjectsView.vue'
import CreateStep1View from '@/views/create/CreateStep1View.vue'
import CreateStep2View from '@/views/create/CreateStep2View.vue'
import CreateStep3View from '@/views/create/CreateStep3View.vue'
import ProjectDetailView from '@/views/ProjectDetailView.vue'
import IntakeFormView from '@/views/intake/IntakeFormView.vue'
import WorkPlanView from '@/views/WorkPlanView.vue'
import NotFoundView from '@/views/NotFoundView.vue'
import SsoCallbackView from '@/views/SsoCallbackView.vue'
import {
  loadProjectForms,
  loadProjectPlan,
  loadRemoteProjects,
  showToast,
  store,
} from '@/data/demoStore'

const routes = [
  { path: '/', redirect: '/login' },
  { path: '/login', name: 'login', component: LoginView },
  { path: '/signup', name: 'signup', component: SignUpView },
  { path: '/projects', name: 'projects', component: ProjectsView, meta: { requiresAuth: true } },
  { path: '/projects/new', name: 'create-step-1', component: CreateStep1View, meta: { requiresAuth: true } },
  { path: '/projects/new/type', name: 'create-step-2', component: CreateStep2View, meta: { requiresAuth: true } },
  { path: '/projects/new/confirm', name: 'create-step-3', component: CreateStep3View, meta: { requiresAuth: true } },
  { path: '/projects/:id', name: 'project', component: ProjectDetailView, meta: { requiresAuth: true } },
  { path: '/projects/:id/levantamiento/:tipo', name: 'intake', component: IntakeFormView, meta: { requiresAuth: true } },
  { path: '/projects/:id/plan', name: 'workplan', component: WorkPlanView, meta: { requiresAuth: true } },
  {
    path: '/sso-callback',
    name: 'sso-callback',
    component: SsoCallbackView,
  },
  { path: '/:pathMatch(.*)*', name: 'not-found', component: NotFoundView },
]


const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    if (to.hash) return { el: to.hash, behavior: 'smooth' }
    return { top: 0 }
  },
})

// Protege las rutas con Clerk y carga los proyectos del backend una sola vez.
router.beforeEach(async (to) => {
  if (!to.meta.requiresAuth || store.session) return true

  const token = await getToken().catch(() => null)

  if (!token) return { name: 'login' }

  if (!store.remoteLoaded) {
    try {
      await loadRemoteProjects()
    } catch (err) {
      store.projects = []
      showToast(err.message || 'No se pudo conectar con el servidor.', 'error')
    }
  }

  if (
    (to.name === 'project' || to.name === 'intake') &&
    to.params.id
  ) {
    try {
      await loadProjectForms(to.params.id)
    } catch (err) {
      showToast(err.message || 'No se pudieron cargar los formularios.', 'error')
    }
  }

  if (
    (to.name === 'project' || to.name === 'workplan') &&
    to.params.id
  ) {
    try {
      await loadProjectPlan(to.params.id)
    } catch (err) {
      showToast(err.message || 'No se pudo cargar el plan de trabajo.', 'error')
    }
  }

  return true
})

export default router
