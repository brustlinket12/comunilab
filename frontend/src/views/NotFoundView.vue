<script setup>
import { useRouter } from 'vue-router'
import BrandLogo from '@/components/common/BrandLogo.vue'
import { Button } from '@/components/ui/button'

const router = useRouter()
</script>

<template>
  <div class="page-shell items-center justify-center px-4 py-12">
    <div class="flex w-full max-w-lg flex-col items-center gap-5 rounded-lg border border-outline bg-surface p-6 text-center sm:p-10">
      <BrandLogo size="lg" />
      <span class="eyebrow text-terracotta">ERROR 404 · PÁGINA NO ENCONTRADA</span>
      <h1 class="font-display text-display-lg-mobile text-on-surface text-balance sm:text-display-lg">
        Esta ruta no forma parte del archivo
      </h1>
      <p class="font-body text-body-md text-on-variant text-pretty">
        El enlace puede estar incompleto o el expediente ya no existe en esta demostración.
      </p>
      <div class="flex flex-col gap-2 pt-1 sm:flex-row">
        <Button size="lg" @click="router.push('/projects')">Volver a proyectos</Button>
        <Button variant="outline" size="lg" @click="router.push('/login')">Ir al inicio de sesión</Button>
      </div>
    </div>
  </div>
</template>
