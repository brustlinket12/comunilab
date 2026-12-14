<script setup>
import { ref, watch } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useSignUp, useAuth } from '@clerk/vue'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import AuthShell from '@/components/auth/AuthShell.vue'
import { logoutDemo, showToast } from '@/data/demoStore'

const router = useRouter()
const { isLoaded, signUp, setActive } = useSignUp()
const { isLoaded: authLoaded, isSignedIn } = useAuth()

const email = ref('')
const password = ref('')
const showPassword = ref(false)
const error = ref('')
const isSubmitting = ref(false)
const pendingCode = ref(false)
const code = ref('')
const codeSentTo = ref('')

function clerkErrorMessage(err, fallback) {
  return (
    err?.errors?.[0]?.longMessage ||
    err?.errors?.[0]?.message ||
    err?.message ||
    fallback
  )
}

function signUpStatusMessage(status) {
  if (status === 'missing_requirements') {
    return 'Faltan datos para completar la cuenta. Revisa el correo y la contraseña.'
  }
  if (status === 'abandoned') {
    return 'El registro expiró. Vuelve a intentarlo.'
  }
  return 'No se pudo completar el registro.'
}

// Clerk Protect puede pedir una verificación adicional. El SDK se carga desde
// la URL que devuelve Clerk y entrega un token de prueba.
async function solveProtectCheck(resource) {
  if (!resource?.missingFields?.includes('protect_check') || !resource.protectCheck) {
    return resource
  }

  const container = document.getElementById('clerk-protect-check')
  if (!container) return resource

  const { default: speedBump } = await import(
    /* @vite-ignore */ resource.protectCheck.sdkUrl
  )

  const proofToken = await speedBump(container, {
    protectCheck: resource.protectCheck,
    setWidgetVisible: async (visible) => {
      container.style.display = visible ? 'block' : 'none'
    },
  })

  return signUp.value.submitProtectCheck({ proofToken })
}

watch([authLoaded, isSignedIn], ([loaded, signedIn]) => {
  if (loaded && signedIn && !isSubmitting.value) {
    router.replace('/projects')
  }
}, { immediate: true })

async function finishSignUp(sessionId) {
  await setActive.value({ session: sessionId })
  logoutDemo()
  showToast('Cuenta creada. Bienvenido a ComuniLab.')
  await router.replace('/projects')
}

async function handleSignUp() {
  error.value = ''

  if (!email.value.trim() || !email.value.includes('@')) {
    error.value = 'Ingresa un correo electrónico válido para continuar.'
    return
  }

  if (!password.value || password.value.length < 8) {
    error.value = 'La contraseña debe tener al menos 8 caracteres.'
    return
  }

  if (!isLoaded.value || !signUp.value) {
    error.value = 'El servicio de autenticación todavía está cargando. Intenta de nuevo.'
    return
  }

  isSubmitting.value = true

  try {
    let attempt = await signUp.value.create({
      emailAddress: email.value.trim(),
      password: password.value,
    })

    attempt = await solveProtectCheck(attempt)

    if (attempt.status === 'complete' && attempt.createdSessionId) {
      await finishSignUp(attempt.createdSessionId)
      return
    }

    await signUp.value.prepareEmailAddressVerification({ strategy: 'email_code' })
    codeSentTo.value = email.value.trim()
    code.value = ''
    pendingCode.value = true
    showToast('Enviamos un código de verificación a tu correo.', 'info')
  } catch (err) {
    error.value = clerkErrorMessage(err, 'No se pudo crear la cuenta.')
  } finally {
    isSubmitting.value = false
  }
}

async function handleVerifyCode() {
  error.value = ''

  if (!/^\d{6}$/.test(code.value.trim())) {
    error.value = 'Ingresa el código de seis dígitos que enviamos a tu correo.'
    return
  }

  if (!isLoaded.value || !signUp.value) {
    error.value = 'Clerk todavía está cargando. Intenta de nuevo.'
    return
  }

  isSubmitting.value = true

  try {
    let attempt = await signUp.value.attemptEmailAddressVerification({
      strategy: 'email_code',
      code: code.value.trim(),
    })

    attempt = await solveProtectCheck(attempt)

    if (attempt.status === 'complete' && attempt.createdSessionId) {
      await finishSignUp(attempt.createdSessionId)
      return
    }

    error.value = signUpStatusMessage(attempt.status)
  } catch (err) {
    error.value = clerkErrorMessage(err, 'El código no es válido o ya expiró.')
  } finally {
    isSubmitting.value = false
  }
}

async function resendCode() {
  error.value = ''

  if (!isLoaded.value || !signUp.value) return

  isSubmitting.value = true

  try {
    await signUp.value.prepareEmailAddressVerification({ strategy: 'email_code' })
    showToast('Enviamos un nuevo código a tu correo.', 'info')
  } catch (err) {
    error.value = clerkErrorMessage(err, 'No se pudo reenviar el código.')
  } finally {
    isSubmitting.value = false
  }
}

function restartSignUp() {
  pendingCode.value = false
  code.value = ''
  error.value = ''
}
</script>

<template>
  <AuthShell
    :title="pendingCode ? 'Verifica tu correo' : 'Crear cuenta'"
    :subtitle="pendingCode
      ? 'Por seguridad, confirma el código que enviamos a tu correo.'
      : 'Empieza a documentar tu territorio con evidencia'"
    aria-label="Formulario de registro"
  >
    <form v-if="!pendingCode" class="flex flex-col gap-4" novalidate @submit.prevent="handleSignUp">
      <label class="flex flex-col gap-1.5">
        <span class="eyebrow text-on-variant">Correo electrónico</span>
        <Input
          v-model="email"
          type="email"
          inputmode="email"
          autocomplete="email"
          placeholder="coordinador@organizacion.org"
          class="min-h-[48px]"
        />
      </label>

      <label class="flex flex-col gap-1.5">
        <span class="eyebrow text-on-variant">Contraseña</span>
        <div class="relative flex items-center">
          <Input
            v-model="password"
            :type="showPassword ? 'text' : 'password'"
            autocomplete="new-password"
            placeholder="Mínimo 8 caracteres"
            class="min-h-[48px] pr-11"
          />
          <button
            type="button"
            class="absolute right-2 inline-flex min-h-[36px] min-w-[36px] items-center justify-center rounded text-on-variant hover:text-on-surface"
            aria-label="Mostrar u ocultar contraseña"
            @click="showPassword = !showPassword"
          >
            <svg v-if="!showPassword" viewBox="0 0 24 24" class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7Z" />
              <circle cx="12" cy="12" r="3" />
            </svg>
            <svg v-else viewBox="0 0 24 24" class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="m3 3 18 18" />
              <path d="M10.6 10.6a2 2 0 0 0 2.8 2.8" />
              <path d="M9.9 5.2A10.8 10.8 0 0 1 12 5c6.5 0 10 7 10 7a17.8 17.8 0 0 1-3.2 4.1" />
              <path d="M6.6 6.6C3.6 8.3 2 12 2 12s3.5 7 10 7a10.8 10.8 0 0 0 5.4-1.6" />
            </svg>
          </button>
        </div>
      </label>

      <div
        v-if="error"
        role="alert"
        aria-live="polite"
        class="rounded-lg border border-outline bg-error-container px-3 py-2 font-body text-body-sm text-on-error-container"
      >
        {{ error }}
      </div>

      <div class="flex flex-col items-center gap-3 pt-1">
        <Button type="submit" size="lg" class="w-full rounded-full" :disabled="isSubmitting">
          {{ isSubmitting ? 'Creando cuenta...' : 'Crear cuenta' }}
        </Button>

        <p class="text-center font-body text-body-sm text-on-variant">
          ¿Ya tienes cuenta?
          <RouterLink to="/login" class="quiet-link">Iniciar sesión</RouterLink>
        </p>
      </div>
    </form>

    <template v-else>
      <div class="rounded-lg border border-outline bg-surface-low px-3 py-2.5 font-body text-body-sm text-on-variant">
        Enviamos un código de seis dígitos a
        <span class="font-body font-medium text-on-surface">{{ codeSentTo }}</span>.
      </div>

      <label class="flex flex-col gap-1.5">
        <span class="eyebrow text-on-variant">Código de verificación</span>
        <Input
          v-model="code"
          type="text"
          inputmode="numeric"
          autocomplete="one-time-code"
          maxlength="6"
          placeholder="000000"
          class="min-h-[48px] text-center text-headline-md tracking-[0.35em]"
        />
      </label>

      <div
        v-if="error"
        role="alert"
        aria-live="polite"
        class="rounded-lg border border-outline bg-error-container px-3 py-2 font-body text-body-sm text-on-error-container"
      >
        {{ error }}
      </div>

      <div class="flex flex-col items-center gap-3 pt-1">
        <Button type="button" size="lg" class="w-full rounded-full" :disabled="isSubmitting" @click="handleVerifyCode">
          {{ isSubmitting ? 'Verificando código…' : 'Verificar código' }}
        </Button>

        <div class="flex w-full items-center justify-between gap-3">
          <button type="button" class="quiet-link" :disabled="isSubmitting" @click="resendCode">
            Reenviar código
          </button>
          <button type="button" class="quiet-link" :disabled="isSubmitting" @click="restartSignUp">
            Usar otro correo
          </button>
        </div>
      </div>
    </template>

    <div id="clerk-protect-check" class="flex justify-center" aria-hidden="true" />
  </AuthShell>
</template>
