<script setup>
import { computed } from 'vue'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import { Checkbox } from '@/components/ui/checkbox'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'

const props = defineProps({
  field: { type: Object, required: true },
  modelValue: { type: [String, Number, Array, Object], default: '' },
})

const emit = defineEmits(['update:modelValue'])

const selectedValues = computed(() => (Array.isArray(props.modelValue) ? props.modelValue : []))
const unknownState = computed(() => ({
  value: props.modelValue?.value ?? '',
  unknown: Boolean(props.modelValue?.unknown),
}))

function setSimpleValue(value) {
  emit('update:modelValue', value)
}

function setUnknownValue(value) {
  emit('update:modelValue', { ...unknownState.value, value })
}

function setUnknown(checked) {
  emit('update:modelValue', { value: checked ? '' : unknownState.value.value, unknown: checked })
}

function toggleOption(value, checked) {
  const next = checked
    ? [...selectedValues.value, value]
    : selectedValues.value.filter((item) => item !== value)
  emit('update:modelValue', next)
}

function isSelected(value) {
  return selectedValues.value.includes(value)
}
</script>

<template>
  <div class="flex flex-col gap-1.5">
    <div class="flex flex-wrap items-center justify-between gap-2">
      <label v-if="field.type !== 'checkboxes'" :for="field.key" class="field-label">
        {{ field.label }}
      </label>
      <span v-else class="field-label">{{ field.label }}</span>

      <label v-if="field.unknown" class="inline-flex cursor-pointer items-center gap-1.5">
        <Checkbox :model-value="unknownState.unknown" @update:model-value="setUnknown" />
        <span class="font-body text-body-sm text-on-variant">{{ field.unknownLabel || 'Desconocido' }}</span>
      </label>
    </div>

    <template v-if="field.unknown">
      <Input
        :id="field.key"
        type="number"
        :model-value="unknownState.value"
        :placeholder="unknownState.unknown ? (field.unknownLabel || 'No disponible') : field.placeholder"
        :disabled="unknownState.unknown"
        @update:model-value="setUnknownValue"
      />
    </template>

    <template v-else-if="field.type === 'number'">
      <Input
        :id="field.key"
        type="number"
        :model-value="modelValue"
        :placeholder="field.placeholder"
        :min="field.min"
        :max="field.max"
        @update:model-value="setSimpleValue"
      />
    </template>

    <template v-else-if="field.type === 'textarea'">
      <Textarea
        :id="field.key"
        :model-value="modelValue"
        :placeholder="field.placeholder"
        rows="2"
        @update:model-value="setSimpleValue"
      />
    </template>

    <template v-else-if="field.type === 'select'">
      <Select
        :model-value="modelValue === '' ? undefined : modelValue"
        @update:model-value="setSimpleValue"
      >
        <SelectTrigger :id="field.key" :aria-label="field.label">
          <SelectValue :placeholder="field.placeholder || 'Selecciona una opción'" />
        </SelectTrigger>
        <SelectContent>
          <SelectItem v-for="option in field.options" :key="option.value" :value="option.value">
            {{ option.label }}
          </SelectItem>
        </SelectContent>
      </Select>
    </template>

    <template v-else-if="field.type === 'checkboxes'">
      <div
        :class="[
          'grid grid-cols-1 gap-2',
          field.columns === 3 ? 'sm:grid-cols-2 lg:grid-cols-3' : 'sm:grid-cols-2',
        ]"
      >
        <div
          v-for="option in field.options"
          :key="option.value"
          class="check-option"
          role="checkbox"
          :aria-checked="isSelected(option.value)"
          tabindex="0"
          @click="toggleOption(option.value, !isSelected(option.value))"
          @keydown.space.prevent="toggleOption(option.value, !isSelected(option.value))"
          @keydown.enter.prevent="toggleOption(option.value, !isSelected(option.value))"
        >
          <span @click.stop>
            <Checkbox
              :model-value="isSelected(option.value)"
              @update:model-value="(checked) => toggleOption(option.value, checked)"
            />
          </span>
          <span class="font-body text-body-md text-on-surface">{{ option.label }}</span>
        </div>
      </div>
    </template>

    <template v-else>
      <Input
        :id="field.key"
        type="text"
        :model-value="modelValue"
        :placeholder="field.placeholder"
        @update:model-value="setSimpleValue"
      />
    </template>
  </div>
</template>
