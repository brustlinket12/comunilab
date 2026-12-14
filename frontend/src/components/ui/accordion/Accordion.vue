<script setup>
import { AccordionRoot } from 'reka-ui'
</script>

<template>
  <AccordionRoot v-bind="$attrs" type="single" collapsible>
    <slot />
  </AccordionRoot>
</template>
