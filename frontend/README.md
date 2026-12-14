# ComuniLab · Frontend

Interfaz web para la gestión de proyectos de intervención comunitaria. Reproduce los diseños de ComuniLab e integra autenticación con Clerk, un backend FastAPI y una base de datos PostgreSQL.

## Tecnologías

- Vue 3 (Composition API) + JavaScript
- Vite
- Vue Router
- Tailwind CSS
- Componentes estilo shadcn-vue sobre `reka-ui`
- Tipografía Onest (`@fontsource-variable/onest`)

## Puesta en marcha

```bash
npm install
npm run dev
```

La aplicación queda disponible en `http://localhost:5173`.

Para compilar la versión de producción:

```bash
npm run build
npm run preview
```

## Rutas principales

| Ruta | Pantalla |
| --- | --- |
| `/login` | Inicio de sesión y modo demostración |
| `/projects` | Lista de proyectos con búsqueda y filtros |
| `/projects/new` | Creación de proyecto, paso 1 |
| `/projects/new/type` | Creación de proyecto, paso 2 (tipo de intervención) |
| `/projects/new/confirm` | Creación de proyecto, paso 3 (confirmación) |
| `/projects/:id` | Información del proyecto |
| `/projects/:id/levantamiento/:tipo` | Formulario de levantamiento según el tipo |
| `/projects/:id/plan` | Informe IA: diagnóstico, plan, auditoría, fuentes y exportación |

Tipos de levantamiento: `desarrollo-humano`, `desarrollo-comunitario`, `desarrollo-economico` y `medio-ambiente`.

## Datos y autenticación

- En `/login` se inicia sesión con Clerk usando correo/contraseña o Google. Las cuentas deben existir en la instancia de Clerk configurada.
- Con una sesión de Clerk, los proyectos se cargan desde la API y se guardan en PostgreSQL.
- El botón **Entrar en modo demostración** usa los datos locales de `src/data/` sin llamar al backend.
- Completar las cinco secciones de un levantamiento cambia el estado del proyecto a **CON PLAN** (comportamiento local).

## Estructura

```
src/
├── assets/            Recursos estáticos
├── components/
│   ├── common/        Marca, avisos, insignias, iconos y piezas reutilizables
│   ├── layout/        Encabezado de la aplicación
│   └── ui/            Componentes base estilo shadcn-vue
├── data/              Proyectos, formularios, plan y estado de demostración
├── lib/               Utilidad para combinar clases de Tailwind
├── router/            Definición de rutas
├── views/             Pantallas de la aplicación
│   ├── create/        Pasos de creación de proyecto
│   └── intake/        Formularios de levantamiento
├── App.vue
├── main.js
└── style.css          Tokens de diseño y estilos globales
```

## Notas

- El inicio de sesión usa Clerk (correo/contraseña y Google). La sesión de Clerk protege las rutas de proyectos.
- Los proyectos, formularios y el informe se leen/guardan en el backend FastAPI y PostgreSQL.
- El botón **Entrar en modo demostración** mantiene los datos locales de `src/data/` sin llamar al backend.
- **Generar informe IA** ejecuta el backend (`POST /projects/{id}/generate`): RAG con BGE-M3 + ChromaDB, Diagnosticador, Diseñador y Auditor. El resultado se guarda en `reports.data` y se muestra en `/projects/:id/plan`.
- El informe muestra diagnóstico, plan de acción, auditoría crítica, fuentes con documento/página/sección y advertencias de generación.
- **Exportar** permite descargar el informe en Markdown.
- Los estados de carga y los errores del backend se muestran en `ProjectDetailView.vue` y `WorkPlanView.vue`.
- El modo demostración usa la plantilla local de `src/data/workplan.js`; la generación con IA requiere sesión de Clerk.
