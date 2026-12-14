# Modelo de datos de ComuniLab

**Versión:** 1.0.0 · **Motor:** PostgreSQL 14+ · **ORM:** SQLAlchemy 2

El modelo es deliberadamente pequeño: cuatro tablas relacionales y dos columnas
`JSONB` que guardan documentos completos. La integridad se apoya en claves
foráneas, restricciones `UNIQUE` y validación en la capa Pydantic.

![Modelo de datos de ComuniLab](diagrams/modelo-de-datos.svg)

## 1. Diagrama entidad-relación

<details>
<summary>Fuente Mermaid del ERD</summary>

```mermaid
erDiagram
    USERS ||--o{ PROJECTS : "posee"
    PROJECTS ||--o{ FORM_RESPONSES : "tiene"
    PROJECTS ||--o{ REPORTS : "genera"

    USERS {
        int id PK
        string clerk_id UK
        string name
        string email UK
        timestamptz created_at
    }

    PROJECTS {
        int id PK
        int user_id FK
        string name
        string description
        string type_id
        timestamptz created_at
    }

    FORM_RESPONSES {
        int id PK
        int project_id FK
        string form_type
        jsonb data
        timestamptz created_at
    }

    REPORTS {
        int id PK
        int project_id FK
        jsonb data
        timestamptz created_at
    }
```

</details>

## 2. Tablas

### 2.1 `users`

Usuario registrado a partir de un token válido de Clerk.

| Columna | Tipo | Nulo | Restricción | Descripción |
| --- | --- | --- | --- | --- |
| `id` | `INTEGER` | No | PK, índice | Identificador interno |
| `clerk_id` | `VARCHAR` | No | UNIQUE, índice | `sub` del token de Clerk |
| `name` | `VARCHAR` | Sí | — | Nombre tomado del perfil |
| `email` | `VARCHAR` | No | UNIQUE | Correo principal de Clerk |
| `created_at` | `TIMESTAMPTZ` | No | `now()` | Fecha de registro |

El registro ocurre en la primera llamada autenticada. Si el usuario ya existe,
se reutiliza sin consultar Clerk de nuevo.

### 2.2 `projects`

Expediente de intervención comunitaria.

| Columna | Tipo | Nulo | Restricción | Descripción |
| --- | --- | --- | --- | --- |
| `id` | `INTEGER` | No | PK, índice | Identificador |
| `user_id` | `INTEGER` | No | FK → `users.id` | Propietario |
| `name` | `VARCHAR` | No | Validado a 1–200 caracteres | Nombre del proyecto |
| `description` | `VARCHAR` | Sí | — | Descripción breve |
| `type_id` | `VARCHAR(80)` | Sí | — | Tipo de intervención |
| `created_at` | `TIMESTAMPTZ` | No | `now()` | Fecha de creación |

Valores de `type_id`:

- `desarrollo-humano`
- `desarrollo-comunitario`
- `desarrollo-economico`
- `medio-ambiente-habitat`

### 2.3 `form_responses`

Respuestas de un levantamiento. Hay como máximo una fila por
`(project_id, form_type)` por convención de la aplicación: el endpoint `PUT`
actualiza la existente o crea una nueva.

| Columna | Tipo | Nulo | Restricción | Descripción |
| --- | --- | --- | --- | --- |
| `id` | `INTEGER` | No | PK, índice | Identificador |
| `project_id` | `INTEGER` | No | FK → `projects.id` | Proyecto |
| `form_type` | `VARCHAR` | No | — | Tipo de levantamiento |
| `data` | `JSONB` | No | — | Respuestas por clave de campo |
| `created_at` | `TIMESTAMPTZ` | No | `now()` | Fecha de guardado |

> La unicidad `(project_id, form_type)` se garantiza en la lógica del endpoint,
> no con una restricción de base de datos. Una mejora futura es añadir
> `UNIQUE (project_id, form_type)`.

### 2.4 `reports`

Informe generado o ajustado manualmente.

| Columna | Tipo | Nulo | Restricción | Descripción |
| --- | --- | --- | --- | --- |
| `id` | `INTEGER` | No | PK, índice | Identificador |
| `project_id` | `INTEGER` | No | FK → `projects.id` | Proyecto |
| `data` | `JSONB` | No | — | Informe completo |
| `created_at` | `TIMESTAMPTZ` | No | `now()` | Fecha de generación |

Igual que en `form_responses`, se espera un informe por proyecto, pero la
restricción se aplica en la aplicación.

## 3. Relaciones y cardinalidad

```text
users (1) ──── (N) projects
projects (1) ── (N) form_responses
projects (1) ── (N) reports
```

- Un usuario puede tener muchos proyectos.
- Un proyecto puede tener hasta cuatro levantamientos, uno por tipo.
- Un proyecto puede tener un informe vigente.
- Todas las relaciones son obligatorias desde el lado hijo.

## 4. Integridad y borrado

Las claves foráneas **no** declaran `ON DELETE CASCADE`. El endpoint
`DELETE /projects/{id}` elimina primero formularios e informes y después el
proyecto, dentro de la misma transacción:

```python
db.query(models.FormResponse).filter(
    models.FormResponse.project_id == project.id
).delete()
db.query(models.Report).filter(
    models.Report.project_id == project.id
).delete()
db.delete(project)
db.commit()
```

Esto evita huérfanos y mantiene el comportamiento explícito y auditable.

## 5. Estructuras JSONB

### 5.1 `form_responses.data`

Las claves dependen del formulario. Los campos numéricos con opción
«desconocido» se guardan como objeto:

```json
{
  "location": "Cantón San Miguel, Sector El Mirador",
  "population_total": { "value": "3200", "unknown": false },
  "community_orgs": ["junta_comunal", "comites_agua"],
  "community_characteristics": "Asentamiento periurbano en ladera...",
  "intervention_needs": "Mejorar el acceso a agua segura..."
}
```

### 5.2 `reports.data`

Documento normalizado por `app/ai/report.py`:

```json
{
  "version": 2,
  "source": "ai",
  "model": "openai/gpt-oss-20b",
  "generatedAt": "2026-12-14T18:00:00+00:00",
  "title": "Fortalecimiento del desarrollo comunitario de San Miguel",
  "diagnosis": "Acceso limitado a oportunidades de formación técnica...",
  "diagnosisDetail": {
    "summary": "...",
    "mainProblem": "...",
    "causes": ["..."],
    "needs": ["..."],
    "resources": ["..."],
    "limitations": ["..."]
  },
  "generalObjective": "Fortalecer las capacidades...",
  "specificObjectives": ["..."],
  "activities": [
    {
      "id": "act-1",
      "name": "Identificar necesidades de capacitación",
      "description": "Mapeo participativo...",
      "owner": "Coordinación del proyecto",
      "startMonth": 1,
      "endMonth": 2,
      "resources": "Espacios comunitarios",
      "indicator": "Participantes capacitados"
    }
  ],
  "indicators": [
    {
      "id": "ind-1",
      "name": "Participantes capacitados",
      "target": "80 personas",
      "baseline": "Línea base: 12 personas",
      "verification": "Listas de asistencia"
    }
  ],
  "results": ["..."],
  "risks": "...",
  "observations": "...",
  "audit": {
    "strengths": ["..."],
    "issues": ["..."],
    "unconfirmedAssumptions": ["..."],
    "recommendations": ["..."],
    "overall": "..."
  },
  "sources": [
    {
      "chunk_id": "guia.pdf-12-2",
      "document": "guia-metodologica.pdf",
      "page": 12,
      "section": "Strategic goals",
      "score": 0.87,
      "excerpt": "Fragmento de hasta 500 caracteres...",
      "citedBy": ["Diagnosticador", "Auditor"],
      "cited": true
    }
  ],
  "warnings": []
}
```

Campos calculados:

- `version` y `source` identifican el formato del informe.
- `generatedAt` se genera en UTC.
- `sources[].cited` es verdadero si al menos un agente citó el fragmento.
- `warnings` se deduplica y ordena.

## 6. Índices y rendimiento

| Índice | Tabla | Uso |
| --- | --- | --- |
| PK | Todas | Búsquedas por identificador |
| `users.clerk_id` | `users` | Resolver usuario en cada petición |
| `users.email` | `users` | Restricción de unicidad |
| `projects.user_id` | `projects` | Listar proyectos del usuario (mejora recomendada) |

Con el volumen actual, las consultas son pequeñas. Si crece el número de
proyectos, conviene añadir un índice explícito en `projects.user_id` y en
`form_responses.project_id`.

## 7. Migraciones

El arranque ejecuta:

```python
Base.metadata.create_all(bind=engine)
```

y una migración idempotente para bases creadas antes de `type_id`:

```sql
ALTER TABLE projects
ADD COLUMN IF NOT EXISTS type_id VARCHAR(80);
```

Para evolucionar el esquema de forma controlada se recomienda incorporar
**Alembic** en la siguiente versión.

## 8. Consultas de referencia

```sql
-- Proyectos de un usuario
SELECT id, name, type_id, created_at
FROM projects
WHERE user_id = :user_id
ORDER BY created_at DESC;

-- Levantamientos de un proyecto
SELECT form_type, data
FROM form_responses
WHERE project_id = :project_id
ORDER BY form_type;

-- Informe vigente
SELECT data
FROM reports
WHERE project_id = :project_id
LIMIT 1;
```
