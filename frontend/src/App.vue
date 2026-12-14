<script setup>
import { watchEffect } from 'vue'
import { RouterView, useRoute, useRouter } from 'vue-router'
import { useAuth } from '@clerk/vue'
import AppToast from '@/components/common/AppToast.vue'
import { store } from '@/data/demoStore'

const route = useRoute()
const router = useRouter()
const { isLoaded, isSignedIn } = useAuth()

watchEffect(() => {
  if (!isLoaded.value) return

  if (!isSignedIn.value) {
    store.remoteLoaded = false
    store.formsLoaded = {}
    store.plansLoaded = {}
    store.planDrafts = {}
  }

  if (!route.meta.requiresAuth) return
  if (isSignedIn.value || store.session) return

  router.replace({ name: 'login' })
})
</script>

<template>
  <RouterView />
  <AppToast />
</template>
