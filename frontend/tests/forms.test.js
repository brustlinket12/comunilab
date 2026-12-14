import test from 'node:test'
import assert from 'node:assert/strict'

import {
  createEmptyAnswers,
  formConfigs,
  getFormConfig,
  getFormProgress,
  sectionHasData,
} from '../src/data/forms.js'

const syntheticForm = {
  sections: [
    {
      id: 1,
      fields: [
        { key: 'texto', type: 'text' },
        { key: 'numero', type: 'number', unknown: true },
        { key: 'opciones', type: 'checkboxes' },
      ],
    },
    {
      id: 2,
      fields: [{ key: 'detalle', type: 'textarea' }],
    },
  ],
}

test('hay cuatro formularios de levantamiento', () => {
  assert.deepEqual(Object.keys(formConfigs), [
    'desarrollo-humano',
    'desarrollo-comunitario',
    'desarrollo-economico',
    'medio-ambiente-habitat',
  ])
})

test('getFormConfig devuelve el formulario pedido y un fallback', () => {
  assert.equal(getFormConfig('desarrollo-economico').id, 'desarrollo-economico')
  assert.equal(getFormConfig('no-existe').id, 'desarrollo-humano')
})

test('createEmptyAnswers crea la forma correcta por tipo de campo', () => {
  const answers = createEmptyAnswers(syntheticForm)

  assert.deepEqual(answers, {
    texto: '',
    numero: { value: '', unknown: false },
    opciones: [],
    detalle: '',
  })
})

test('sectionHasData detecta texto, desconocidos y checkboxes', () => {
  const [first, second] = syntheticForm.sections
  const answers = createEmptyAnswers(syntheticForm)

  assert.equal(sectionHasData(first, answers), false)
  assert.equal(sectionHasData(second, answers), false)

  answers.numero = { value: '', unknown: true }
  assert.equal(sectionHasData(first, answers), true)

  answers.numero = { value: '', unknown: false }
  answers.opciones = ['agua']
  assert.equal(sectionHasData(first, answers), true)

  answers.opciones = []
  answers.detalle = '  texto  '
  assert.equal(sectionHasData(second, answers), true)
})

test('getFormProgress cuenta secciones completas', () => {
  const answers = createEmptyAnswers(syntheticForm)

  assert.deepEqual(getFormProgress(syntheticForm, answers), {
    completed: 0,
    total: 2,
    percent: 0,
  })

  answers.texto = 'algo'
  assert.deepEqual(getFormProgress(syntheticForm, answers), {
    completed: 1,
    total: 2,
    percent: 50,
  })
})

test('getFormProgress evita dividir por cero', () => {
  assert.deepEqual(getFormProgress({ sections: [] }, {}), {
    completed: 0,
    total: 0,
    percent: 0,
  })
})
