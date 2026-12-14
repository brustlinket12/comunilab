# Arquitectura de ComuniLab

**Versión:** 1.0.0 · **Fecha:** 14 de diciembre de 2026

ComuniLab es una aplicación web de tres capas: un frontend Vue, una API
FastAPI con PostgreSQL y una capa de inteligencia artificial que combina
LangGraph, GroqCloud y recuperación documental (RAG). La arquitectura está
diseñada para que cada afirmación del informe pueda rastrearse hasta una fuente
y para que los errores del modelo no se presenten como certezas.

![Arquitectura final de ComuniLab](diagrams/arquitectura.svg)

## 1. Vista general

| Capa | Responsabilidad | Tecnologías |
| --- | --- | --- |
| Presentación | Captura y revisión del expediente | Vue 3, Vite, Vue Router, Tailwind, reka-ui, Clerk SDK |
| Aplicación | Autenticación, validación, persistencia y orquestación | FastAPI, Pydantic, SQLAlchemy 2 |
| Datos | Usuarios, proyectos, levantamientos e informes | PostgreSQL, JSONB |
| Inteligencia | Diagnóstico, diseño y auditoría del plan | LangGraph, LangChain, GroqCloud |
| Evidencia | Recuperación de fragmentos metodológicos | BGE-M3, Transformers, ChromaDB, PyMuPDF |

## 2. Componentes

### 2.1 Frontend

- **Vue 3 con Composition API** y JavaScript.
- **Vite** como servidor de desarrollo y empaquetador.
- **Vue Router** con rutas de login, proyectos, creación guiada, levantamiento
  y plan de trabajo.
- **Tailwind CSS** y componentes accesibles basados en `reka-ui`.
- **Clerk SDK** para iniciar sesión y obtener el token que se envía al backend.
- **Cliente API** (`src/lib/api.js`) que centraliza `fetch`, el encabezado
  `Authorization` y el manejo de errores.
- **Modo demostración** con datos en `sessionStorage` para explorar la interfaz
  sin backend.

El frontend no conoce claves secretas: solo usa la clave pública de Clerk y la
URL del backend.

### 2.2 Backend

La API expone ocho grupos funcionales:

| Grupo | Rutas | Responsabilidad |
| --- | --- | --- |
| Salud | `GET /`, `GET /health` | Estado del servicio y de la base de datos |
| Identidad | `GET /auth/me` | Valida el token y registra al usuario |
| Proyectos | `GET/POST /projects`, `DELETE /projects/{id}` | CRUD con aislamiento por usuario |
| Levantamientos | `GET /projects/{id}/forms`, `PUT /projects/{id}/forms/{tipo}` | Guardado idempotente en JSONB |
| Informe | `GET/PUT /projects/{id}/plan` | Lectura y ajustes manuales |
| Generación | `POST /projects/{id}/generate` | RAG + tres agentes + persistencia |

Responsabilidades transversales:

- **Autenticación:** `app/auth.py` valida el token de Clerk con
  `authenticate_request` y extrae el `sub` como identificador de usuario.
- **Autorización:** todas las consultas de proyecto filtran por `user_id`; un
  proyecto ajeno responde `404` para no revelar su existencia.
- **CORS:** orígenes restringidos mediante `CORS_ORIGINS`.
- **Esquema:** `Base.metadata.create_all` al arrancar y una migración
  idempotente (`ALTER TABLE ... ADD COLUMN IF NOT EXISTS`) para `type_id`.
- **Errores:** `503` si el modelo no está configurado, `502` si Groq falla o
  devuelve JSON inválido, `404` si falta el levantamiento.

### 2.3 Base de datos

PostgreSQL guarda cuatro tablas: `users`, `projects`, `form_responses` y
`reports`. Los levantamientos y los informes completos viven en columnas
`JSONB`, lo que permite evolucionar la estructura del informe sin migraciones
por cada campo. El detalle está en [MODELO_DE_DATOS.md](MODELO_DE_DATOS.md).

### 2.4 Capa de inteligencia artificial

El grafo se define en `app/ai/graph.py` con tres nodos secuenciales:

1. **Diagnosticador:** identifica el problema principal, causas, necesidades,
   recursos y limitaciones.
2. **Diseñador:** construye objetivo general, objetivos específicos,
   actividades con responsables y cronograma, indicadores, resultados y
   riesgos.
3. **Auditor:** revisa coherencia, señala problemas, supuestos no confirmados y
   recomendaciones.

El estado compartido (`ComuniLabState`) contiene `context`, `evidence`,
`diagnosis`, `action_plan` y `audit`. Cada agente recibe la evidencia recuperada
y devuelve JSON. `app/ai/report.py` normaliza las respuestas, completa valores
por defecto, cruza las citas con la evidencia real y añade advertencias.

### 2.5 RAG

1. `app/ai/rag/ingest.py` extrae texto del PDF con PyMuPDF y lo divide en
   fragmentos con metadatos de página y sección.
2. Los fragmentos se vectorizan con **BGE-M3** (ejecutado localmente).
3. Los vectores se persisten en **ChromaDB** (`backend/chroma_db/`).
4. `build_retrieval_query` construye la consulta con las respuestas del
   levantamiento.
5. `retrieve_evidence` recupera los seis fragmentos más cercanos y los entrega
   a los agentes como `E1…E6`.
6. El informe registra documento, página, sección, extracto, puntuación y los
   agentes que citaron cada fuente.

Los imports de ChromaDB, PyMuPDF y torch son perezosos: la API puede arrancar y
ejecutar pruebas sin cargar el modelo de embeddings.

## 3. Flujo de generación

<details>
<summary>Diagrama de secuencia (fuente Mermaid)</summary>

```mermaid
sequenceDiagram
    autonumber
    participant U as Usuario
    participant F as Frontend Vue
    participant A as FastAPI
    participant D as PostgreSQL
    participant R as RAG (BGE-M3 + ChromaDB)
    participant G as LangGraph + Groq

    U->>F: Completa el levantamiento
    F->>A: PUT /projects/{id}/forms/{tipo} + Bearer
    A->>D: Guarda JSONB
    U->>F: Pulsa «Generar informe IA»
    F->>A: POST /projects/{id}/generate
    A->>D: Verifica propiedad y recupera formulario
    A->>R: build_retrieval_query + retrieve_evidence
    R-->>A: Seis fragmentos con página y sección
    A->>G: context + evidence
    G->>G: Diagnosticador → Diseñador → Auditor
    G-->>A: diagnosis, action_plan, audit
    A->>A: build_report normaliza y cruza citas
    A->>D: Guarda reports.data
    A-->>F: Informe completo
    F-->>U: Diagnóstico, plan, auditoría y fuentes
```

</details>

**Camino de error:** si el RAG falla, la generación continúa con una advertencia
y sin fuentes. Si Groq falla, se devuelve un error controlado y el informe
anterior no se sobrescribe porque la escritura ocurre al final.

## 4. Seguridad

| Riesgo | Mitigación |
| --- | --- |
| Suplantación de usuario | Validación criptográfica del token de Clerk en cada petición |
| Acceso a proyectos ajenos | Filtro por `user_id` en todas las consultas |
| Fuga de secretos | Variables de entorno; `.env` excluido de git |
| CORS abierto | Lista explícita de orígenes permitidos |
| Inyección SQL | ORM SQLAlchemy con consultas parametrizadas |
| Contenido inventado | Evidencia obligatoria, citas y advertencias explícitas |
| Respuestas inválidas del modelo | Extracción de JSON, reintento y error `502` |

## 5. Decisiones de diseño

| Decisión | Alternativa descartada | Motivo |
| --- | --- | --- |
| JSONB para levantamientos e informes | Una tabla por campo | El informe evoluciona rápido y se consume como documento completo |
| Grafo secuencial de tres agentes | Un único prompt monolítico | Separación de responsabilidades y auditoría independiente |
| Embeddings locales con BGE-M3 | API de embeddings externa | Evita coste por token y permite funcionar sin conexión para el índice |
| ChromaDB persistente | Búsqueda en memoria | El índice sobrevive reinicios y se reutiliza entre peticiones |
| Imports perezosos en el RAG | Importar todo al arrancar | Arranque rápido, pruebas ligeras y menor consumo de memoria |
| Borrado manual de hijos | `ON DELETE CASCADE` | Control explícito y compatibilidad con la base existente |
| Borrar con `404` en proyectos ajenos | `403` | No revela la existencia de recursos de otros usuarios |

## 6. Despliegue

### Desarrollo local

```text
Frontend  http://localhost:5173  ──►  Backend http://localhost:8000
                                            │
                                            ├──► PostgreSQL local
                                            └──► ChromaDB local
```

### Producción sugerida

- Frontend compilado (`npm run build`) servido como estáticos.
- Backend con `uvicorn` detrás de un proxy inverso con TLS.
- PostgreSQL gestionado con copias de seguridad.
- Índice de ChromaDB en un volumen persistente.
- Secretos en el gestor de la plataforma, nunca en la imagen.

## 7. Límites conocidos

- La calidad del informe depende de la calidad del levantamiento.
- El corpus RAG contiene actualmente una guía metodológica; ampliarlo mejora la
  cobertura.
- No hay pruebas de componentes Vue ni pruebas end-to-end con navegador.
- La generación tarda decenas de segundos porque ejecuta tres agentes.
- La migración de esquema es básica (`create_all` + `ALTER`); no hay Alembic.

## 8. Referencias

- Código: `backend/app/main.py`, `backend/app/ai/`, `frontend/src/`.
- [Modelo de datos](MODELO_DE_DATOS.md)
- [Estrategia de pruebas](PRUEBAS.md)
- [Changelog](../CHANGELOG.md)
