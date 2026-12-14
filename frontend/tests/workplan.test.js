import test from 'node:test'
import assert from 'node:assert/strict'

import { createWorkPlan, planOwners, workPlanTemplate } from '../src/data/workplan.js'

test('createWorkPlan devuelve una copia independiente', () => {
  const plan = createWorkPlan()

  plan.activities[0].name = 'Nombre cambiado'

  assert.notEqual(workPlanTemplate.activities[0].name, 'Nombre cambiado')
})

test('createWorkPlan asigna el nombre del proyecto', () => {
  const plan = createWorkPlan('Comunidad San Miguel')

  assert.equal(plan.title, 'Comunidad San Miguel')
  assert.equal(plan.activities.length > 0, true)
  assert.equal(plan.indicators.length > 0, true)
})

test('el plan mantiene la estructura esperada por la vista', () => {
  const plan = createWorkPlan('Proyecto')

  for (const key of [
    'diagnosis',
    'generalObjective',
    'specificObjectives',
    'activities',
    'indicators',
    'results',
    'risks',
    'observations',
    'references',
  ]) {
    assert.ok(key in plan, `falta la clave ${key}`)
  }
})

test('las actividades usan meses dentro del cronograma', () => {
  for (const activity of workPlanTemplate.activities) {
    assert.ok(activity.startMonth >= 1)
    assert.ok(activity.endMonth <= 6)
    assert.ok(activity.endMonth >= activity.startMonth)
  }
})

test('los responsables pertenecen al catálogo de la vista', () => {
  const owners = new Set(workPlanTemplate.activities.map((activity) => activity.owner))

  for (const owner of owners) {
    assert.ok(planOwners.includes(owner))
  }
})
