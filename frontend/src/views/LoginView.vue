<script setup>
import { ref, watch } from 'vue'
import { useRouter } from 'vue-router'
import { useSignIn, useAuth } from '@clerk/vue'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import AuthShell from '@/components/auth/AuthShell.vue'
import { loginDemo, logoutDemo, showToast } from '@/data/demoStore'

const router = useRouter()
const { isLoaded, signIn, setActive } = useSignIn()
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

function signInStatusMessage(status) {
  if (status === 'needs_second_factor' || status === 'needs_client_trust') {
    return 'Tu cuenta requiere verificación adicional. Revisa el código enviado a tu correo.'
  }
  if (status === 'needs_new_password') {
    return 'Debes establecer una nueva contraseña antes de continuar.'
  }
  if (status === 'needs_protect_check') {
    return 'Clerk necesita una verificación adicional. Recarga la página e intenta de nuevo.'
  }
  return 'No se pudo completar el inicio de sesión con estas credenciales.'
}

async function startEmailCodeChallenge(resource) {
  const emailFactor = resource.supportedSecondFactors?.find(
    (factor) => factor.strategy === 'email_code'
  )

  if (!emailFactor) {
    error.value = 'Tu cuenta requiere un método de verificación que esta pantalla aún no admite.'
    return false
  }

  await resource.prepareSecondFactor({ strategy: 'email_code' })
  codeSentTo.value = emailFactor.safeIdentifier || email.value.trim()
  code.value = ''
  pendingCode.value = true
  error.value = ''
  return true
}

watch([authLoaded, isSignedIn], ([loaded, signedIn]) => {
  if (loaded && signedIn && !isSubmitting.value) {
    router.replace('/projects')
  }
}, { immediate: true })

async function handleLogin() {
  error.value = ''

  if (!email.value.trim() || !email.value.includes('@')) {
    error.value = 'Ingresa un correo electrónico válido para continuar.'
    return
  }

  if (!password.value || password.value.length < 6) {
    error.value = 'La contraseña debe tener al menos 6 caracteres.'
    return
  }

  if (!isLoaded.value || !signIn.value) {
    error.value = 'El servicio de autenticación todavía está cargando. Intenta de nuevo.'
    return
  }

  isSubmitting.value = true

  try {
    const attempt = await signIn.value.create({
      identifier: email.value.trim(),
      password: password.value,
    })

    if (attempt.status === 'complete') {
      await setActive.value({ session: attempt.createdSessionId })
      logoutDemo()
      showToast('Sesión iniciada. Bienvenido a ComuniLab.')
      await router.replace('/projects')
      return
    }

    if (
      attempt.status === 'needs_second_factor' ||
      attempt.status === 'needs_client_trust'
    ) {
      const started = await startEmailCodeChallenge(attempt)

      if (!started) return
      showToast('Enviamos un código de verificación a tu correo.', 'info')
      return
    }

    error.value = signInStatusMessage(attempt.status)
  } catch (err) {
    error.value = clerkErrorMessage(err, 'No se pudo iniciar sesión.')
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

  if (!isLoaded.value || !signIn.value) {
    error.value = 'Clerk todavía está cargando. Intenta de nuevo.'
    return
  }

  isSubmitting.value = true

  try {
    const attempt = await signIn.value.attemptSecondFactor({
      strategy: 'email_code',
      code: code.value.trim(),
    })

    if (attempt.status === 'complete') {
      await setActive.value({ session: attempt.createdSessionId })
      logoutDemo()
      showToast('Sesión iniciada. Bienvenido a ComuniLab.')
      await router.replace('/projects')
      return
    }

    error.value = signInStatusMessage(attempt.status)
  } catch (err) {
    error.value = clerkErrorMessage(err, 'El código no es válido o ya expiró.')
  } finally {
    isSubmitting.value = false
  }
}

async function resendCode() {
  error.value = ''

  if (!isLoaded.value || !signIn.value) return

  isSubmitting.value = true

  try {
    await startEmailCodeChallenge(signIn.value)
    showToast('Enviamos un nuevo código a tu correo.', 'info')
  } catch (err) {
    error.value = clerkErrorMessage(err, 'No se pudo reenviar el código.')
  } finally {
    isSubmitting.value = false
  }
}

function restartLogin() {
  pendingCode.value = false
  code.value = ''
  error.value = ''
}

async function handleGoogleLogin() {
  error.value = ''

  if (!isLoaded.value || !signIn.value) {
    error.value = 'Clerk todavía está cargando. Intenta de nuevo.'
    return
  }

  isSubmitting.value = true
  logoutDemo()

  try {
    await signIn.value.authenticateWithRedirect({
      strategy: 'oauth_google',
      redirectUrl: '/sso-callback',
      redirectUrlComplete: '/projects',
    })
  } catch (err) {
    error.value = clerkErrorMessage(err, 'No se pudo iniciar sesión con Google.')
    isSubmitting.value = false
  }
}

function enterDemoMode() {
  loginDemo('Modo demostración', 'demo')
  showToast('Has entrado en modo demostración.')
  router.push('/projects')
}
</script>

<template>
  <AuthShell
    :title="pendingCode ? 'Verifica tu dispositivo' : 'Iniciar sesión'"
    :subtitle="pendingCode ? 'Por seguridad, confirma el código que enviamos a tu correo.' : 'Diseña y audita intervenciones comunitarias con evidencia'"
    aria-label="Formulario de acceso"
  >
    <form v-if="!pendingCode" class="flex flex-col gap-4" novalidate @submit.prevent="handleLogin">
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
                    autocomplete="current-password"
                    placeholder="Ingresa tu contraseña"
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
                  {{ isSubmitting ? 'Verificando credenciales...' : 'Iniciar sesión' }}
                </Button>

                <div class="flex w-full items-center gap-3 py-0.5" aria-hidden="true">
                  <div class="h-px flex-1 bg-outline" />
                  <span class="eyebrow text-on-variant">o</span>
                  <div class="h-px flex-1 bg-outline" />
                </div>

                <Button type="button" variant="outline" size="lg" class="w-full rounded-full" :disabled="isSubmitting" @click="handleGoogleLogin">
                  <svg class="h-4 w-4 shrink-0" viewBox="0 0 24 24" aria-hidden="true">
                    <path fill="#4285F4" d="M23.745 12.27c0-.79-.07-1.54-.19-2.27H12v4.51h6.6c-.29 1.52-1.14 2.82-2.4 3.68v3.05h3.88c2.27-2.09 3.665-5.17 3.665-8.97Z" />
                    <path fill="#34A853" d="M12 24c3.24 0 5.95-1.08 7.93-2.91l-3.88-3.05c-1.08.72-2.45 1.16-4.05 1.16-3.12 0-5.77-2.11-6.72-4.96H1.29v3.14C3.26 21.3 7.31 24 12 24Z" />
                    <path fill="#FBBC05" d="M5.28 14.24c-.24-.72-.38-1.49-.38-2.24s.14-1.52.38-2.24V6.62H1.29C.47 8.24 0 10.06 0 12s.47 3.76 1.29 5.38l3.99-3.14Z" />
                    <path fill="#EA4335" d="M12 4.75c1.77 0 3.35.61 4.6 1.8l3.42-3.42C17.95 1.19 15.24 0 12 0 7.31 0 3.26 2.7 1.29 6.62l3.99 3.14c.95-2.85 3.6-4.96 6.72-4.96Z" />
                  </svg>
                  Continuar con Google
                </Button>

                <Button type="button" variant="ghost" class="w-full rounded-full" @click="enterDemoMode">
                  Entrar en modo demostración
                </Button>

                <p class="text-center font-body text-body-sm text-on-variant">
                  ¿No tienes cuenta?
                  <RouterLink to="/signup" class="quiet-link">Crear cuenta</RouterLink>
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
                  <button type="button" class="quiet-link" :disabled="isSubmitting" @click="restartLogin">
                    Usar otro correo
                  </button>
                </div>
              </div>
            </template>
  </AuthShell>
</template>
