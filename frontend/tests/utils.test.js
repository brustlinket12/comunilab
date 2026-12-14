import test from 'node:test'
import assert from 'node:assert/strict'

import { cn } from '../src/lib/utils.js'

test('cn combina clases', () => {
  assert.equal(cn('base', 'extra'), 'base extra')
})

test('cn elimina conflictos de Tailwind', () => {
  assert.equal(cn('p-2', 'p-4'), 'p-4')
})

test('cn ignora valores falsos', () => {
  assert.equal(cn('base', false, null, undefined, 'final'), 'base final')
})
