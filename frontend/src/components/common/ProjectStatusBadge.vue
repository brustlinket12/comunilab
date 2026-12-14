<script setup>
import { computed } from 'vue'
import { Badge } from '@/components/ui/badge'
import { getProjectStatusVariant } from '@/data/projects'

const props = defineProps({
  status: { type: String, default: 'NUEVO' },
})

const variant = computed(() => getProjectStatusVariant(props.status))
</script>

<template>
  <Badge :variant="variant">{{ status }}</Badge>
</template>
