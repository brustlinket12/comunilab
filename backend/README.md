# ComuniLab · Backend

API en FastAPI para autenticar usuarios con Clerk, guardar proyectos y
levantamientos en PostgreSQL, y generar informes comunitarios con LangGraph,
GroqCloud y RAG (BGE-M3 + ChromaDB).

## Puesta en marcha

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
# En Python 3.15 onnxruntime no tiene rueda; ChromaDB funciona sin él porque
# los embeddings los genera BGE-M3:
pip install --no-deps chromadb
uvicorn app.main:app --reload --port 8000
```

La primera generación descarga el modelo `BAAI/bge-m3` (unos 2,3 GB) y crea el
índice persistente en `chroma_db/`. La ingesta se ejecuta automáticamente si el
índice está vacío o si cambia algún PDF de `app/ai/rag/documents/`.

Comandos útiles de RAG:

```bash
python -m app.ai.rag status
python -m app.ai.rag ingest --force
python -m app.ai.rag search "strategic goals and objectives"
```

Documentación interactiva: `http://localhost:8000/docs`.

## Variables de entorno

Copia `.env.example` como `.env` y completa `CLERK_SECRET_KEY` y `GROQ_API_KEY`.
La conexión a PostgreSQL se toma de `DATABASE_URL`. El modelo por defecto es
`openai/gpt-oss-20b` (configurable con `GROQ_MODEL`); se eligió porque
`qwen/qwen3.8-27b` agota el límite de tokens de salida por minuto de la cuenta
gratuita al ejecutar los tres agentes.

## Endpoints

| Método | Ruta | Descripción |
| --- | --- | --- |
| GET | `/health` | Estado de la API y de la base de datos |
| GET | `/auth/me` | Valida el token de Clerk y registra/actualiza al usuario |
| GET | `/projects` | Proyectos del usuario autenticado |
| POST | `/projects` | Crea un proyecto en la base de datos |
| DELETE | `/projects/{id}` | Elimina un proyecto y sus datos hijos |
| GET | `/projects/{id}/forms` | Formularios guardados del proyecto |
| PUT | `/projects/{id}/forms/{tipo}` | Guarda un formulario como JSONB |
| GET | `/projects/{id}/plan` | Devuelve el informe guardado (`reports.data`) |
| PUT | `/projects/{id}/plan` | Guarda ajustes manuales del plan en `reports.data` |
| POST | `/projects/{id}/generate` | Ejecuta RAG + Diagnosticador + Diseñador + Auditor y guarda el informe |

Todos los endpoints de `/auth` y `/projects` requieren el encabezado
`Authorization: Bearer <token de Clerk>`.

## Informe generado

`POST /projects/{id}/generate` guarda en `reports.data` un único JSON con:
`diagnosis`, `diagnosisDetail`, `generalObjective`, `specificObjectives`,
`activities`, `indicators`, `results`, `risks`, `observations`, `audit`,
`sources` (documento, página, sección y fragmento), `warnings`, `generatedAt` y
`model`. Las fuentes incluyen `cited`/`citedBy` para distinguir las citadas por
los agentes de las simplemente consultadas.
