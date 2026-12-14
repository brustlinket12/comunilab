<script setup>
import BrandLogo from '@/components/common/BrandLogo.vue'

defineProps({
  title: { type: String, required: true },
  subtitle: { type: String, default: '' },
  ariaLabel: { type: String, default: 'Formulario de acceso' },
})
</script>

<template>
  <div class="page-shell">
    <main class="flex min-h-screen items-stretch justify-center px-0 py-0 sm:px-4 sm:py-4 lg:items-center lg:px-8 lg:py-8">
      <div class="grid min-h-screen w-full max-w-6xl grid-cols-1 overflow-hidden bg-surface sm:min-h-0 sm:rounded-lg sm:border sm:border-outline lg:min-h-[680px] lg:grid-cols-12">
        <!-- Bloque editorial oscuro: marca, manifiesto territorial e ilustración -->
        <header class="flex flex-col justify-between gap-5 border-b border-outline bg-surface-container px-4 pb-0 pt-6 sm:gap-6 sm:px-6 sm:pt-8 lg:col-span-7 lg:border-b-0 lg:border-r lg:px-8">
          <div class="flex flex-col items-center gap-5 sm:gap-6 lg:items-start">
            <BrandLogo size="lg" class="w-full justify-center lg:justify-start" />

            <div class="flex max-w-xl flex-col items-center gap-2.5 text-center lg:items-start lg:text-left">
              <h1 class="font-display text-display-lg-mobile text-on-surface text-balance sm:text-display-lg">
                Empieza por entender el territorio
              </h1>
              <p class="font-body text-body-md text-on-variant text-pretty">
                Somos una plataforma para equipos comunitarios que transforma diagnósticos en campo en planes de intervención claros, viables y auditables con evidencia.
              </p>
            </div>
          </div>

          <div class="mx-auto w-3/4 max-w-xs pt-1 sm:w-full sm:max-w-md lg:max-w-none" aria-hidden="true">
            <svg class="block h-auto w-full" viewBox="0 0 560 300" fill="none" xmlns="http://www.w3.org/2000/svg">
              <path d="M16 32H544M16 96H544M16 160H544M16 224H544" stroke="#3D3A34" stroke-width="0.75" stroke-dasharray="3 3" />
              <path d="M64 16V292M160 16V292M256 16V292M352 16V292M448 16V292" stroke="#3D3A34" stroke-width="0.75" stroke-dasharray="3 3" />
              <path d="M8 300V228L78 188L154 218L236 164L322 200L414 156L496 196L552 178V300H8Z" fill="#27272A" />
              <rect x="26" y="128" width="84" height="172" fill="#EDE7DC" />
              <path d="M16 128L68 82L120 128H16Z" fill="#FBBF24" />
              <rect x="40" y="148" width="18" height="24" fill="#18181B" />
              <rect x="76" y="148" width="18" height="24" fill="#18181B" />
              <rect x="40" y="190" width="18" height="24" fill="#18181B" />
              <rect x="76" y="190" width="18" height="24" fill="#FBBF24" />
              <rect x="40" y="232" width="18" height="24" fill="#18181B" />
              <rect x="76" y="232" width="18" height="24" fill="#18181B" />
              <rect x="132" y="54" width="122" height="246" fill="#FAF8F5" />
              <rect x="132" y="54" width="122" height="16" fill="#C18A42" />
              <rect x="148" y="90" width="22" height="32" fill="#18181B" />
              <rect x="182" y="90" width="22" height="32" fill="#18181B" />
              <rect x="216" y="90" width="22" height="32" fill="#FBBF24" />
              <rect x="148" y="142" width="22" height="32" fill="#18181B" />
              <rect x="182" y="142" width="22" height="32" fill="#FBBF24" />
              <rect x="216" y="142" width="22" height="32" fill="#18181B" />
              <rect x="148" y="194" width="90" height="10" fill="#D6D0C4" />
              <rect x="178" y="226" width="30" height="74" fill="#18181B" />
              <rect x="272" y="102" width="88" height="198" fill="#D6D0C4" />
              <rect x="286" y="122" width="24" height="20" fill="#18181B" />
              <rect x="322" y="122" width="24" height="20" fill="#18181B" />
              <rect x="286" y="160" width="60" height="16" fill="#747A55" />
              <rect x="286" y="194" width="24" height="22" fill="#18181B" />
              <rect x="322" y="194" width="24" height="22" fill="#18181B" />
              <rect x="286" y="234" width="60" height="14" fill="#18181B" />
              <rect x="376" y="136" width="70" height="164" fill="#EDE7DC" />
              <rect x="388" y="156" width="46" height="12" fill="#FBBF24" />
              <rect x="388" y="186" width="18" height="26" fill="#18181B" />
              <rect x="416" y="186" width="18" height="26" fill="#18181B" />
              <rect x="388" y="228" width="46" height="12" fill="#D6D0C4" />
              <rect x="462" y="76" width="80" height="224" fill="#FAF8F5" />
              <rect x="462" y="76" width="80" height="14" fill="#747A55" />
              <rect x="476" y="110" width="20" height="24" fill="#18181B" />
              <rect x="508" y="110" width="20" height="24" fill="#FBBF24" />
              <rect x="476" y="152" width="20" height="24" fill="#18181B" />
              <rect x="508" y="152" width="20" height="24" fill="#18181B" />
              <rect x="476" y="196" width="52" height="10" fill="#D6D0C4" />
              <rect x="488" y="228" width="28" height="72" fill="#18181B" />
              <path d="M112 44H126M119 37V51" stroke="#FBBF24" stroke-width="1.5" />
              <path d="M342 36H356M349 29V43" stroke="#C18A42" stroke-width="1.5" />
              <path d="M438 46H452M445 39V53" stroke="#FBBF24" stroke-width="1.5" />
              <circle cx="193" cy="24" r="4" fill="#FBBF24" />
              <path d="M193 28V54" stroke="#FBBF24" stroke-width="1.25" stroke-dasharray="2 2" />
              <circle cx="502" cy="40" r="4" fill="#C18A42" />
              <path d="M502 44V76" stroke="#C18A42" stroke-width="1.25" stroke-dasharray="2 2" />
              <path d="M16 280H544" stroke="#FBBF24" stroke-width="1.75" />
            </svg>
          </div>
        </header>

        <!-- Hoja de acceso superpuesta -->
        <section :aria-label="ariaLabel" class="relative z-10 -mt-6 flex flex-col justify-center gap-4 rounded-t-3xl bg-surface px-5 pb-8 pt-6 sm:gap-6 sm:px-8 sm:pt-8 sm:pb-8 lg:col-span-5 lg:-ml-6 lg:mt-0 lg:rounded-l-3xl lg:rounded-t-none">
          <div class="mx-auto flex w-full max-w-sm flex-col gap-4 sm:gap-6">
            <div class="flex flex-col items-center gap-1.5 text-center lg:items-start lg:text-left">
              <h2 class="font-display text-headline-lg text-on-surface">{{ title }}</h2>
              <p v-if="subtitle" class="font-body text-body-sm text-on-variant">{{ subtitle }}</p>
            </div>

            <slot />
          </div>
        </section>
      </div>
    </main>
  </div>
</template>
