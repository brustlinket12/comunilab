import { getToken } from '@clerk/vue'

const API_URL = (import.meta.env.VITE_API_URL || 'http://localhost:8000').replace(/\/$/, '')

async function request(path, { method = 'GET', body } = {}) {
  const token = await getToken()

  if (!token) {
    throw new Error('No hay una sesión de Clerk activa.')
  }

  const response = await fetch(`${API_URL}${path}`, {
    method,
    headers: {
      'Content-Type': 'application/json',
      Authorization: `Bearer ${token}`,
    },
    body: body ? JSON.stringify(body) : undefined,
  })

  if (response.status === 204) return null

  const data = await response.json().catch(() => null)

  if (!response.ok) {
    const detail = typeof data?.detail === 'string' ? data.detail : 'La API devolvió un error.'
    throw new Error(detail)
  }

  return data
}

export const api = {
  me: () => request('/auth/me'),
  listProjects: () => request('/projects'),
  createProject: (payload) => request('/projects', { method: 'POST', body: payload }),
  deleteProject: (projectId) => request(`/projects/${projectId}`, { method: 'DELETE' }),
  listForms: (projectId) => request(`/projects/${projectId}/forms`),
  saveForm: (projectId, formType, data) =>
    request(`/projects/${projectId}/forms/${encodeURIComponent(formType)}`, {
      method: 'PUT',
      body: { data },
    }),
  getPlan: (projectId) => request(`/projects/${projectId}/plan`),
  savePlan: (projectId, data) =>
    request(`/projects/${projectId}/plan`, { method: 'PUT', body: { data } }),
  generateReport: (projectId) =>
    request(`/projects/${projectId}/generate`, { method: 'POST' }),
}
