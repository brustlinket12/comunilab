<script setup>
import { AuthenticateWithRedirectCallback } from '@clerk/vue'
import BrandLogo from '@/components/common/BrandLogo.vue'
import { logoutDemo } from '@/data/demoStore'

logoutDemo()
</script>

<template>
  <div class="page-shell items-center justify-center gap-4 px-6 text-center">
    <BrandLogo size="lg" />
    <p class="eyebrow text-on-variant">Completando inicio de sesión…</p>
    <AuthenticateWithRedirectCallback
      sign-in-fallback-redirect-url="/projects"
      sign-up-fallback-redirect-url="/projects"
    />
  </div>
</template>
