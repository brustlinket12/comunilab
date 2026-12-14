# ComuniLab

[![CI](https://github.com/brustlinket12/comunilab/actions/workflows/ci.yml/badge.svg)](https://github.com/brustlinket12/comunilab/actions/workflows/ci.yml)
[![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-blue.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-54%20passing-brightgreen.svg)](docs/PRUEBAS.md)

Plataforma web para convertir el levantamiento comunitario en un plan de
intervención trazable, auditable y respaldado por evidencia documental.

ComuniLab permite crear un proyecto, completar uno de los cuatro formularios de
levantamiento, generar un informe con agentes de IA y revisar cada afirmación
contra una guía metodológica indexada. El objetivo no es producir texto
convincente, sino un plan que pueda revisarse, corregirse y defenderse.

---

## ¿Qué resuelve?

El trabajo comunitario produce datos valiosos —población, servicios,
organización, infraestructura y prioridades— que con frecuencia se quedan en
formularios. ComuniLab cierra esa brecha:

1. **Captura** el territorio con formularios estructurados.
2. **Guarda** el expediente completo en PostgreSQL.
3. **Interpreta** la información con tres agentes especializados.
4. **Fundamenta** las recomendaciones con fragmentos reales de la guía
   metodológica.
5. **Audita** el plan antes de entregarlo y declara lo que no está confirmado.

El resultado es un informe con diagnóstico, objetivos, actividades,
cronograma, indicadores, riesgos, auditoría y fuentes citadas por documento y
página.

## Funcionalidades

- Autenticación con **Clerk** (sesión y validación de token en el backend).
- **Proyectos** por usuario con aislamiento de datos y borrado en cascada
  controlado.
- **Cuatro levantamientos**: desarrollo humano, desarrollo comunitario,
  desarrollo económico y medio ambiente y hábitat.
- Guardado **idempotente** de formularios como JSONB.
- **Informe de IA** con tres agentes: Diagnosticador, Diseñador y Auditor.
- **RAG** con BGE-M3 y ChromaDB sobre una guía metodológica en PDF.
- **Trazabilidad**: cada fuente muestra documento, página, sección, extracto y
  qué agente la citó.
- **Advertencias honestas** cuando falta información o evidencia.
- Edición y descarga del plan en Markdown desde el frontend.
- Suite de **54 pruebas automatizadas** y pipeline de CI.

## Arquitectura

```text
Navegador
   │
   ▼
Frontend Vue 3 + Vite + Tailwind + Clerk
   │ HTTPS / REST (Bearer token)
   ▼
FastAPI ──────────────► PostgreSQL
   │                      users · projects
   │                      form_responses · reports
   ▼
LangGraph
   ├─ Diagnosticador ─┐
   ├─ Diseñador       ├─► GroqCloud
   └─ Auditor ────────┘
   │
   ▼
RAG: BGE-M3 + ChromaDB + guía metodológica PDF
```

El diagrama final, las decisiones de diseño y el flujo detallado están en
[docs/ARQUITECTURA.md](docs/ARQUITECTURA.md). El modelo de datos completo está
en [docs/MODELO_DE_DATOS.md](docs/MODELO_DE_DATOS.md).

## Tecnologías

| Capa | Tecnología |
| --- | --- |
| Frontend | Vue 3, Vite, Vue Router, Tailwind CSS, reka-ui, Clerk |
| Backend | Python 3.12+, FastAPI, SQLAlchemy 2, Pydantic |
| Base de datos | PostgreSQL (JSONB) |
| Agentes | LangGraph, LangChain, GroqCloud |
| RAG | BGE-M3, Transformers, ChromaDB, PyMuPDF |
| Pruebas | pytest, FastAPI TestClient, node:test |
| CI | GitHub Actions |

## Estructura del repositorio

```text
.
├── backend/
│   ├── app/
│   │   ├── ai/            # agentes, grafo LangGraph, informe y RAG
│   │   ├── auth.py        # validación de tokens de Clerk
│   │   ├── database.py    # engine y sesiones SQLAlchemy
│   │   ├── main.py        # endpoints FastAPI
│   │   ├── models.py      # modelo de datos
│   │   └── schemas.py     # contratos Pydantic
│   ├── tests/             # 32 pruebas de backend
│   ├── requirements.txt
│   └── requirements-test.txt
├── frontend/
│   ├── src/               # vistas, componentes, datos y cliente API
│   └── tests/             # 22 pruebas de frontend
├── docs/                  # arquitectura, modelo de datos, pruebas, PDFs
├── .github/workflows/     # integración continua
├── CHANGELOG.md
└── README.md
```

## Puesta en marcha

### Requisitos

- Python 3.12 o superior
- Node.js 20 o superior
- PostgreSQL 14 o superior
- Claves de Clerk y GroqCloud

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # completa DATABASE_URL, CLERK_SECRET_KEY y GROQ_API_KEY
uvicorn app.main:app --reload --port 8000
```

La primera generación descarga el modelo `BAAI/bge-m3` (unos 2,3 GB) y crea el
índice en `backend/chroma_db/`. La ingesta se ejecuta automáticamente si el
índice está vacío o si cambia algún PDF de `app/ai/rag/documents/`.

Documentación interactiva: <http://localhost:8000/docs>.

### Frontend

```bash
cd frontend
npm install
cp .env.example .env        # si existe; si no, crea VITE_API_URL y la clave pública de Clerk
npm run dev
```

Aplicación disponible en <http://localhost:5173>.

### Variables de entorno

| Variable | Dónde | Descripción |
| --- | --- | --- |
| `DATABASE_URL` | backend | Cadena de conexión PostgreSQL |
| `CLERK_SECRET_KEY` | backend | Clave secreta de Clerk |
| `CLERK_AUTHORIZED_PARTIES` | backend | Orígenes permitidos por Clerk |
| `CORS_ORIGINS` | backend | Orígenes permitidos por CORS |
| `GROQ_API_KEY` | backend | Clave de GroqCloud |
| `GROQ_MODEL` | backend | Modelo de los agentes (por defecto `openai/gpt-oss-20b`) |
| `BGE_M3_MODEL` | backend | Modelo de embeddings (por defecto `BAAI/bge-m3`) |
| `VITE_API_URL` | frontend | URL pública del backend |
| `VITE_PUBLIC_CLERK_PUBLISHABLE_KEY` | frontend | Clave pública de Clerk |

> Los archivos `.env` están ignorados por git. Nunca se versionan secretos.

## API

Todos los endpoints de `/auth` y `/projects` requieren
`Authorization: Bearer <token de Clerk>`.

| Método | Ruta | Descripción |
| --- | --- | --- |
| GET | `/` | Mensaje de bienvenida |
| GET | `/health` | Estado de la API y la base de datos |
| GET | `/auth/me` | Valida el token y registra/actualiza al usuario |
| GET | `/projects` | Proyectos del usuario autenticado |
| POST | `/projects` | Crea un proyecto |
| DELETE | `/projects/{id}` | Elimina un proyecto y sus datos hijos |
| GET | `/projects/{id}/forms` | Formularios guardados del proyecto |
| PUT | `/projects/{id}/forms/{tipo}` | Guarda un formulario como JSONB |
| GET | `/projects/{id}/plan` | Devuelve el informe guardado |
| PUT | `/projects/{id}/plan` | Guarda ajustes manuales del informe |
| POST | `/projects/{id}/generate` | Ejecuta RAG + agentes y guarda el informe |

## Pruebas

```bash
# Backend (32 pruebas)
cd backend
pip install -r requirements-test.txt
python -m pytest

# Frontend (22 pruebas)
cd frontend
npm test

# Compilación de producción
npm run build
```

La estrategia, el inventario de pruebas y las brechas conocidas están en
[docs/PRUEBAS.md](docs/PRUEBAS.md).

## Documentación

| Documento | Contenido |
| --- | --- |
| [Arquitectura](docs/ARQUITECTURA.md) | Componentes, flujo, seguridad y decisiones |
| [Modelo de datos](docs/MODELO_DE_DATOS.md) | ERD, tablas, relaciones y estructuras JSON |
| [Pruebas](docs/PRUEBAS.md) | Estrategia, inventario y ejecución |
| [Issues](docs/ISSUES.md) | Catálogo de incidencias y tareas del repositorio |
| [PRs y commits](docs/PRS_Y_COMMITS.md) | Historial de cambios revisable |
| [Changelog](CHANGELOG.md) | Cambios por versión |
| [Presentación de 4 diapositivas](docs/pdf/ComuniLab-Presentacion-4-Diapositivas.pdf) | Resumen visual para exponer el proyecto |
| [Dossier PDF](docs/pdf/ComuniLab-Dossier.pdf) | Toda la documentación en un solo PDF |

## Roadmap

- Ampliar el corpus documental del RAG.
- Validar Google OAuth con una cuenta real.
- Añadir exportación del informe a PDF y DOCX.
- Incorporar métricas de uso y observabilidad.
- Cubrir el frontend con pruebas de componentes.

Las tareas abiertas se gestionan en
[Issues](https://github.com/brustlinket12/comunilab/issues).

## Licencia

[MIT](LICENSE) © 2026 brustlinket12
