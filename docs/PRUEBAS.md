# Pruebas automatizadas y unitarias

**Versión:** 1.0.0 · **Última ejecución:** 14 de diciembre de 2026

ComuniLab tiene **54 pruebas automatizadas** que se ejecutan en cada push y en
cada pull request mediante GitHub Actions. La suite no necesita PostgreSQL,
Clerk, GroqCloud ni el modelo BGE-M3: usa SQLite en memoria, autenticación
simulada y datos de ejemplo.

```text
Backend  32 passed in 1.43s
Frontend 22 passed in 1.01s
Total    54 passed
```

## 1. Estrategia

La pirámide de pruebas se apoya en tres ideas:

1. **Lógica pura primero.** La normalización del informe, la construcción de la
   consulta RAG y las utilidades del frontend se prueban sin infraestructura.
2. **Integración con sustitutos.** La API se prueba con `TestClient`, SQLite en
   memoria y dependencias de autenticación y base de datos reemplazadas.
3. **Servicios externos fuera de la suite.** Clerk, GroqCloud y ChromaDB se
   aíslan para que las pruebas sean rápidas, deterministas y ejecutables sin
   red.

| Nivel | Qué cubre | Herramienta |
| --- | --- | --- |
| Unitario backend | Normalización, esquemas, auth, consulta RAG | pytest |
| Integración backend | Endpoints, persistencia, aislamiento por usuario | pytest + TestClient + SQLite |
| Unitario frontend | Datos, formularios, plan y utilidades | node:test |
| Compilación | Build de producción de Vite | `npm run build` |

## 2. Backend · 32 pruebas

Comando:

```bash
cd backend
pip install -r requirements-test.txt
python -m pytest
```

### 2.1 `tests/test_api.py` — 10 pruebas de integración

| Prueba | Verifica |
| --- | --- |
| `test_health_reporta_base_de_datos` | `/health` responde ok y consulta la base |
| `test_auth_me_devuelve_el_usuario_registrado` | `/auth/me` devuelve el usuario existente |
| `test_lista_de_proyectos_empieza_vacia` | Listado inicial vacío |
| `test_crear_y_listar_proyecto` | Creación `201`, persistencia y orden del listado |
| `test_nombre_de_proyecto_vacio_es_rechazado` | Validación Pydantic (`422`) |
| `test_guardar_formulario_es_idempotente` | `PUT` actualiza la misma fila |
| `test_plan_se_guarda_y_se_recupera` | `GET` nulo, `PUT` y lectura posterior |
| `test_generar_sin_levantamiento_devuelve_404` | Error controlado sin formulario |
| `test_eliminar_proyecto_borra_datos_hijos` | Borrado de formularios e informes |
| `test_cada_usuario_solo_ve_sus_proyectos` | Aislamiento y `404` en recursos ajenos |

La fixture `client` reemplaza `get_db` por una sesión SQLite y
`get_current_user` por un identificador fijo. El usuario se inserta antes de
cada prueba para no llamar a Clerk.

### 2.2 `tests/test_report.py` — 8 pruebas unitarias

| Prueba | Verifica |
| --- | --- |
| `test_normalize_diagnosis_acepta_claves_en_espanol` | Sinónimos en español del diagnóstico |
| `test_normalize_plan_limita_meses_y_completa_campos` | Cronograma 1–6 y valores por defecto |
| `test_normalize_audit_acepta_texto_plano` | Auditoría en texto libre |
| `test_build_report_cruza_evidencia_citada_por_agente` | Citas `E1`, deduplicación y descarte de ids inválidos |
| `test_build_report_genera_advertencias_sin_datos` | Advertencias por respuestas vacías |
| `test_build_report_avisa_si_no_hay_evidencia_citada` | Fuentes consultadas pero no citadas |
| `test_build_report_deduplica_advertencias` | Advertencias únicas y ordenadas |
| `test_evidencia_tiene_extracto_maximo_de_500_caracteres` | Límite del extracto |

### 2.3 `tests/test_auth.py` — 4 pruebas unitarias

- La clave secreta de Clerk es obligatoria y produce `500` si falta.
- La clave se lee del entorno.
- Los orígenes autorizados tienen valores por defecto.
- La lista de orígenes limpia espacios y entradas vacías.

### 2.4 `tests/test_rag.py` — 5 pruebas unitarias

- La consulta incluye las respuestas del levantamiento.
- Los campos marcados como desconocidos se omiten.
- El texto extra se agrega al final.
- Los contextos largos se recortan a 2500 caracteres.
- Importar la consulta no carga torch ni ChromaDB (imports perezosos).

### 2.5 `tests/test_schemas.py` — 5 pruebas unitarias

- `ProjectCreate` válido.
- Nombre vacío rechazado.
- Nombre de más de 200 caracteres rechazado.
- `PlanIn` exige un objeto.
- `FormResponseIn` acepta JSON arbitrario.

## 3. Frontend · 22 pruebas

Comando:

```bash
cd frontend
npm test
```

### 3.1 `tests/projects.test.js` — 8 pruebas

- Resolución del tipo de intervención y fallback.
- Catálogo de los cuatro tipos.
- Variantes de estado (`CON PLAN`, `NUEVO`, otros).
- Formato de fecha larga en español.
- Normalización de un proyecto de la API.
- Resumen por defecto y tipo por defecto.
- Ids únicos en los datos de demostración.

### 3.2 `tests/forms.test.js` — 6 pruebas

- Existencia de los cuatro formularios.
- Selección de formulario y fallback.
- Forma de las respuestas vacías (texto, desconocido, checkboxes).
- Detección de secciones con datos.
- Cálculo de progreso.
- División por cero con formularios sin secciones.

### 3.3 `tests/workplan.test.js` — 5 pruebas

- Copia profunda del plan.
- Asignación del nombre del proyecto.
- Estructura esperada por la vista.
- Meses dentro del cronograma 1–6.
- Responsables dentro del catálogo.

### 3.4 `tests/utils.test.js` — 3 pruebas

- Combinación de clases.
- Resolución de conflictos de Tailwind.
- Ignorar valores falsos.

## 4. Integración continua

`.github/workflows/ci.yml` define dos jobs que se ejecutan en paralelo:

| Job | Pasos |
| --- | --- |
| `Backend · pytest` | Python 3.12, instala `requirements-test.txt`, ejecuta pytest |
| `Frontend · node:test y build` | Node 22, `npm ci`, `npm test`, `npm run build` |

El backend instala solo dependencias ligeras. Gracias a los imports perezosos
del RAG, la CI no descarga torch, transformers ni ChromaDB.

## 5. Decisiones de prueba

| Decisión | Motivo |
| --- | --- |
| SQLite en memoria | Pruebas rápidas y aisladas sin PostgreSQL |
| Variante `JSON` del tipo `JSONB` | El mismo modelo funciona en PostgreSQL y SQLite |
| Autenticación simulada | Evita depender de Clerk y de tokens reales |
| Sin llamadas a Groq | Determinismo y ausencia de coste |
| `node:test` en lugar de Vitest | Cero dependencias adicionales para lógica pura |
| PDF fuera de CI | LibreOffice no es necesario para validar el código |

## 6. Brechas conocidas

- No hay pruebas de componentes Vue ni de interacción con el navegador.
- No hay pruebas end-to-end del flujo completo con Clerk y Groq reales.
- La generación de informes se prueba en su normalización, no contra el modelo.
- No se mide cobertura con una herramienta formal.
- La ingesta real de PDF y la búsqueda vectorial no se ejecutan en CI.

Estas brechas están registradas como issues y trabajo futuro.

## 7. Cómo añadir pruebas

1. Backend: crear `backend/tests/test_<área>.py`; usar las fixtures `client`,
   `db_session` y `user` de `conftest.py`.
2. Frontend: crear `frontend/tests/<área>.test.js`; importar módulos puros y usar
   `node:test` + `node:assert/strict`.
3. Ejecutar la suite completa antes de abrir un pull request.
4. Si la prueba necesita un servicio externo, sustituirlo con una fixture o un
   mock explícito.
