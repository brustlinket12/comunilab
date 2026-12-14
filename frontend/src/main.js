import { createApp } from 'vue'
import { clerkPlugin } from '@clerk/vue'

import './style.css'
import App from './App.vue'
import router from './router'

const app = createApp(App)

app.use(router)

app.use(clerkPlugin, {
  publishableKey: import.meta.env.VITE_PUBLIC_CLERK_PUBLISHABLE_KEY
})

app.mount('#app')