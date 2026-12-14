# Cambios realizados

Resumen de lo que se modificó para arreglar el login y conectar la interfaz con el
backend y PostgreSQL.

## 1. Login con Clerk

**Problema:** la pantalla usaba métodos que no existen en `@clerk/vue@2.5.35`
(`signIn.password()` y `signIn.finalize()`) y no activaba la sesión.

**Cambios en `LoginView.vue`:**

- Se usa `signIn.create({ identifier, password })`.
- La sesión se activa con `setActive({ session: createdSessionId })`.
- Se agregó el paso **“Verifica tu dispositivo”** para el estado
  `needs_client_trust`: Clerk envía un código de 6 dígitos al correo y se valida con
  `prepareSecondFactor` / `attemptSecondFactor`.
- Los errores ahora se leen de `err.errors[0].longMessage`, `.message` o `err.message`.

**Google:** se mantiene `authenticateWithRedirect` con `/sso-callback` como retorno y
`/projects` como destino. `SsoCallbackView.vue` limpia la sesión de demostración y
muestra una pantalla de espera con la identidad de ComuniLab.

## 2. Pantallas de acceso

Se conservó la identidad visual existente (panel editorial, ilustración SVG, tipografía
Onest, botones cápsula y colores del sistema de diseño). El panel compartido quedó en
`components/auth/AuthShell.vue` y lo usan las dos pantallas.

**Iniciar sesión:** se agregó el subtítulo
**“Diseña y audita intervenciones comunitarias con evidencia”**, el segundo paso de
verificación y los mensajes de error dentro del formulario.

**Crear cuenta (nueva, `/signup`):**

- Formulario de correo y contraseña (mínimo 8 caracteres).
- Clerk envía un código de 6 dígitos al correo; la cuenta se activa al verificarlo.
- Si Clerk Protect pide una verificación adicional, se carga su SDK y se envía la prueba
  con `submitProtectCheck`.
- Enlace **“¿No tienes cuenta? Crear cuenta”** en el login y **“Iniciar sesión”** en el
  registro.

## 3. Backend y PostgreSQL

- `database.py`: sesión de SQLAlchemy por petición (`get_db`) con `pool_pre_ping`.
- `auth.py`: valida el token de Clerk y obtiene el correo y nombre del usuario.
- `main.py`: CORS, `/health`, `/auth/me`, `GET/POST/DELETE /projects`,
  `GET/PUT /projects/{id}/forms` y `GET/PUT /projects/{id}/plan`. Todo se filtra por
  usuario.
- Los formularios se guardan como **JSONB** en `form_responses`, una fila por
  `proyecto + tipo de formulario`.
- Los planes de trabajo se guardan como **JSONB** en `reports` (columnas `diagnosis` y
  `action_plan`), una fila por proyecto.
- Al borrar un proyecto también se borran sus formularios y reportes (las tablas no
  tienen borrado en cascada).
- `models.py`: se agregó `type_id` a `Project`.
- Migración automática al arrancar, sin borrar datos:
  `ALTER TABLE projects ADD COLUMN IF NOT EXISTS type_id VARCHAR(80);`
- `requirements.txt`: `clerk-backend-api>=7.0`.

## 4. Conexión de la UI con la API

- **Nuevo** `frontend/src/lib/api.js`: obtiene el token con `getToken()` y envía
  `Authorization: Bearer <token>`.
- `router/index.js`: rutas protegidas, carga de `/auth/me` + `/projects` y carga de los
  formularios y planes guardados al entrar a un proyecto, levantamiento o plan.
- `projects.js`: `mapApiProject()` traduce la respuesta de la API al formato que ya
  usaban las pantallas.
- `CreateStep3View.vue`: crea el proyecto en la API y lo agrega al store.
- `ProjectsView.vue` y `ProjectDetailView.vue`: eliminan el proyecto en la API antes de
  quitarlo del store.
- `IntakeFormView.vue` + `demoStore.js`: al guardar el levantamiento se envía el JSON a
  la API y, al recargar, se recupera desde PostgreSQL.
- `WorkPlanView.vue` + `demoStore.js`: “Guardar cambios” envía el plan a
  `PUT /projects/{id}/plan` y, al recargar, el plan se recupera desde PostgreSQL.
- El modo demostración sigue funcionando sin Clerk y sin llamadas a la API.

## 5. Archivos modificados

**Backend:** `database.py`, `auth.py`, `models.py`, `schemas.py`, `main.py`,
`requirements.txt`, `.env.example`, `README.md`.

**Frontend:** `.env`, `lib/api.js` (nuevo), `components/auth/AuthShell.vue` (nuevo),
`SignUpView.vue` (nuevo), `App.vue`, `router/index.js`, `LoginView.vue`,
`SsoCallbackView.vue`, `ProjectsView.vue`, `ProjectDetailView.vue`,
`intake/IntakeFormView.vue`, `WorkPlanView.vue`, `create/CreateStep3View.vue`,
`data/demoStore.js`, `data/projects.js`, `README.md`.

## 6. Variables de entorno

```env
# backend/.env
DATABASE_URL=postgresql+psycopg://comunilab:12345@localhost:5432/comunilab
CLERK_SECRET_KEY=sk_test_...
CLERK_AUTHORIZED_PARTIES=http://localhost:5173,http://127.0.0.1:5173
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

```env
# frontend/.env
VITE_PUBLIC_CLERK_PUBLISHABLE_KEY=pk_test_...
VITE_API_URL=http://localhost:8000
```

## 7. Verificación

- `npm run build` compila sin errores.
- `GET /health` responde `{"status":"ok","database":"connected"}`.
- `/projects`, `/auth/me`, `/projects/{id}/forms` y `/projects/{id}/plan` responden
  `401` sin token.
- Se probó el registro completo con un usuario temporal de Clerk: crear cuenta, código
  de verificación, llegada a `/projects`.
- Se creó un proyecto, se llenó el levantamiento, se guardó con `PUT /forms` y se
  recargó la página: los valores volvieron desde PostgreSQL.
- Se editó el plan de trabajo, se guardó con `PUT /plan` y se recargó la página: el
  diagnóstico volvió desde PostgreSQL.
- Se borró el proyecto con su formulario y su plan: el `DELETE` respondió `204` y dejó
  la base sin registros huérfanos.
- El usuario y sus datos de prueba se eliminaron al terminar.

Para automatizar el registro se usó un **Testing Token** de Clerk, que evita el desafío
anti-bots. En un navegador normal, ese desafío lo resuelve el SDK de Clerk Protect que
la pantalla ya carga.

**Pendiente:** probar Google OAuth con una cuenta real.

## 3. Generación de informes con IA y RAG

**Implementado:**

- `app/ai/rag/`: extracción del PDF con `pymupdf`, detección de secciones,
  fragmentos con solapamiento y metadatos (`document`, `page`, `section`,
  `chunk_id`), embeddings locales con **BGE-M3** (CLS + normalización L2) y
  colección persistente en **ChromaDB** (`backend/chroma_db/`).
- `GET/PUT /projects/{id}/plan` ahora leen y escriben `reports.data`; el
  `POST /projects/{id}/generate` recupera evidencia, ejecuta el grafo
  Diagnosticador → Diseñador → Auditor y guarda un único informe JSON.
- `app/ai/report.py` normaliza la salida de los agentes (claves en español o
  inglés, listas, meses fuera de rango) y agrega `sources` con documento,
  página, sección, extracto y agentes que la citaron, además de `warnings`.
- Los agentes reintentan una vez si el modelo no devuelve JSON y se controlan
  los errores (`503` sin `GROQ_API_KEY`, `502` si Groq falla o responde mal).
- El modelo por defecto es `openai/gpt-oss-20b`; `qwen/qwen3.8-27b` agotaba el
  límite de tokens de salida por minuto de la cuenta gratuita al ejecutar los
  tres agentes.
- Frontend: botón **Generar informe IA** en el proyecto y en el plan, estados de
  carga/error, secciones de auditoría y fuentes, y exportación a **Markdown**
  (descarga real).

**Comandos:**

```bash
cd backend
python -m app.ai.rag status          # fragmentos indexados
python -m app.ai.rag ingest --force  # reconstruir el índice
python -m app.ai.rag search "strategic goals and objectives"
uvicorn app.main:app --port 8000
```

**Pruebas reales (14/12/2026):**

- Ingesta del PDF de 78 páginas: **191 fragmentos** en 75 páginas.
- Búsqueda semántica: recupera secciones reales (p. ej. página 27,
  “2. Integrated Local Development Plan”, score 0.716).
- Generación completa con Groq: **200 OK**, 5 actividades, 6 fuentes
  documentales (3 citadas por los agentes), auditoría y diagnóstico en español.
- Persistencia: tras recargar `/projects/{id}/plan`, el informe volvió desde
  PostgreSQL; GET `/plan` devolvió el mismo JSON.
- Exportación Markdown: archivo de **11 492 caracteres** con diagnóstico,
  actividades, auditoría y fuentes.
- E2E Playwright: inicio de sesión con Testing Token, creación de proyecto,
  guardado del levantamiento, generación desde la UI, verificación del informe y
  borrado del proyecto y del usuario de prueba.
- `npm run build` y `python -m compileall app` sin errores.
- **Pendiente:** Google OAuth con una cuenta real.
