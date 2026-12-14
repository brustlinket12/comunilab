import test from 'node:test'
import assert from 'node:assert/strict'

import {
  BASE_PROJECTS,
  formatDateLong,
  getInterventionType,
  getProjectStatusVariant,
  interventionTypes,
  mapApiProject,
} from '../src/data/projects.js'

test('getInterventionType devuelve el tipo solicitado', () => {
  const type = getInterventionType('medio-ambiente-habitat')

  assert.equal(type.id, 'medio-ambiente-habitat')
  assert.equal(type.fullTitle, 'Medio Ambiente y Hábitat')
})

test('getInterventionType cae en el primer tipo si no existe', () => {
  assert.equal(getInterventionType('inexistente').id, interventionTypes[0].id)
})

test('los cuatro tipos de intervención están definidos', () => {
  assert.deepEqual(
    interventionTypes.map((type) => type.id),
    [
      'desarrollo-humano',
      'desarrollo-comunitario',
      'desarrollo-economico',
      'medio-ambiente-habitat',
    ],
  )
})

test('getProjectStatusVariant traduce los estados de la vista', () => {
  assert.equal(getProjectStatusVariant('CON PLAN'), 'success')
  assert.equal(getProjectStatusVariant('NUEVO'), 'new')
  assert.equal(getProjectStatusVariant('EN REVISIÓN'), 'warning')
})

test('formatDateLong usa el formato largo en español', () => {
  assert.match(formatDateLong('2026-12-09'), /^09.*dic.*2026$/)
})

test('mapApiProject normaliza un proyecto de la API', () => {
  const project = mapApiProject({
    id: 7,
    name: 'Proyecto API',
    description: 'Descripción breve',
    type_id: 'desarrollo-economico',
    created_at: '2026-12-01T10:00:00Z',
  })

  assert.equal(project.id, '7')
  assert.equal(project.name, 'Proyecto API')
  assert.equal(project.typeId, 'desarrollo-economico')
  assert.equal(project.status, 'NUEVO')
  assert.equal(project.createdAt, '2026-12-01')
  assert.equal(project.summary, 'Descripción breve')
})

test('mapApiProject usa un resumen por defecto si falta descripción', () => {
  const project = mapApiProject({ id: 1, name: 'Sin descripción' })

  assert.match(project.summary, /expediente inicial/i)
  assert.equal(project.typeId, 'desarrollo-comunitario')
})

test('los proyectos de demostración tienen ids únicos', () => {
  const ids = BASE_PROJECTS.map((project) => project.id)
  assert.equal(new Set(ids).size, ids.length)
})
