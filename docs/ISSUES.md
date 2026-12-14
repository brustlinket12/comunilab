# Issues del repositorio

**Repositorio:** [brustlinket12/comunilab](https://github.com/brustlinket12/comunilab)  
**Generado:** 14/12/2026 22:25 UTC  
**Resumen:** 12 issues · 4 abiertas · 8 cerradas

Este catálogo se genera automáticamente desde la API de GitHub con `docs/generate_github_docs.py`. Cada issue enlaza a su conversación y al pull request que la resolvió.

## Índice

| # | Estado | Título | Etiquetas | Hito |
| --- | --- | --- | --- | --- |
| [#1](https://github.com/brustlinket12/comunilab/issues/1) | ✅ Cerrada | test: cubrir el backend con pruebas unitarias y de integración | enhancement, tests | v1.0.0 |
| [#2](https://github.com/brustlinket12/comunilab/issues/2) | ✅ Cerrada | test: cubrir la lógica del frontend con node:test | tests | v1.0.0 |
| [#3](https://github.com/brustlinket12/comunilab/issues/3) | ✅ Cerrada | docs: documentar la arquitectura final y el modelo de datos | documentation | v1.0.0 |
| [#4](https://github.com/brustlinket12/comunilab/issues/4) | ✅ Cerrada | ci: ejecutar pruebas y build en GitHub Actions | tests, ci | v1.0.0 |
| [#5](https://github.com/brustlinket12/comunilab/issues/5) | ✅ Cerrada | docs: publicar changelog y dossier PDF del proyecto | documentation | v1.0.0 |
| [#6](https://github.com/brustlinket12/comunilab/issues/6) | ✅ Cerrada | perf: evitar cargar torch y ChromaDB al importar el RAG | enhancement, tests | v1.0.0 |
| [#7](https://github.com/brustlinket12/comunilab/issues/7) | ✅ Cerrada | test: verificar el aislamiento de proyectos por usuario | tests, security | v1.0.0 |
| [#8](https://github.com/brustlinket12/comunilab/issues/8) | ✅ Cerrada | docs: generar PDFs de toda la documentación | documentation | v1.0.0 |
| [#9](https://github.com/brustlinket12/comunilab/issues/9) | 🟢 Abierta | feat: ampliar el corpus documental del RAG | enhancement, good first issue | v1.1.0 |
| [#10](https://github.com/brustlinket12/comunilab/issues/10) | 🟢 Abierta | feat: validar Google OAuth con una cuenta real | enhancement | v1.1.0 |
| [#11](https://github.com/brustlinket12/comunilab/issues/11) | 🟢 Abierta | test: añadir pruebas de componentes Vue y end-to-end | enhancement, tests | v1.1.0 |
| [#12](https://github.com/brustlinket12/comunilab/issues/12) | 🟢 Abierta | feat: exportar el informe a PDF y DOCX | enhancement | v1.1.0 |

## Detalle

### #1 · test: cubrir el backend con pruebas unitarias y de integración

**Estado:** Cerrada · **Etiquetas:** `enhancement`, `tests` · **Hito:** v1.0.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** 14/12/2026 22:21 UTC

## Contexto

El backend no tenía una suite automatizada que validara los endpoints, la
normalización del informe, la autenticación ni la consulta RAG. Cualquier cambio
en esos módulos se verificaba manualmente.

## Alcance

- Configurar pytest y una lista ligera de dependencias de prueba.
- Probar la API con `TestClient`, SQLite en memoria y autenticación simulada.
- Probar la normalización del informe y el cruce de evidencia citada.
- Probar la configuración de Clerk, los esquemas Pydantic y la consulta RAG.

## Criterios de aceptación

- [x] La suite corre sin PostgreSQL, Clerk, Groq ni ChromaDB.
- [x] Cubre creación, listado, guardado y borrado de proyectos.
- [x] Verifica que un usuario no accede a proyectos ajenos.
- [x] Documenta cómo ejecutar las pruebas.

## Resultado esperado

32 pruebas de backend que se ejecutan en pocos segundos y en CI.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/1)

---

### #2 · test: cubrir la lógica del frontend con node:test

**Estado:** Cerrada · **Etiquetas:** `tests` · **Hito:** v1.0.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** 14/12/2026 22:21 UTC

## Contexto

La lógica de proyectos, formularios, plan de trabajo y utilidades del frontend
no tenía pruebas. Un cambio en los tipos de intervención o en el cálculo del
progreso podía romper las vistas sin aviso.

## Alcance

- Probar los tipos de intervención y la normalización de proyectos.
- Probar respuestas vacías, detección de datos y progreso de formularios.
- Probar la copia del plan de trabajo y sus catálogos.
- Probar la combinación de clases Tailwind.

## Criterios de aceptación

- [x] Se ejecuta con `npm test` sin dependencias adicionales.
- [x] No requiere navegador ni backend.
- [x] Cubre los cuatro tipos de levantamiento.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/2)

---

### #3 · docs: documentar la arquitectura final y el modelo de datos

**Estado:** Cerrada · **Etiquetas:** `documentation` · **Hito:** v1.0.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** 14/12/2026 22:24 UTC

## Contexto

La arquitectura existía en el código y en una presentación breve, pero no había
un documento técnico que explicara componentes, flujos, seguridad, decisiones y
límites del sistema.

## Alcance

- Diagrama de arquitectura con frontend, API, PostgreSQL, agentes y RAG.
- Modelo entidad-relación y descripción de las cuatro tablas.
- Estructuras JSONB de levantamientos e informes.
- Decisiones de diseño, seguridad, despliegue y límites conocidos.
- Estrategia y catálogo de pruebas.

## Criterios de aceptación

- [x] Los diagramas se ven en GitHub y en PDF.
- [x] El modelo de datos coincide con `backend/app/models.py`.
- [x] Se explica el flujo de generación y el manejo de errores.
- [x] Se documentan las brechas conocidas.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/3)

---

### #4 · ci: ejecutar pruebas y build en GitHub Actions

**Estado:** Cerrada · **Etiquetas:** `tests`, `ci` · **Hito:** v1.0.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** 14/12/2026 22:22 UTC

## Contexto

Las pruebas existían, pero nada impedía fusionar un cambio que las rompiera.
Tampoco se verificaba que el frontend compilara en un entorno limpio.

## Alcance

- Job de backend con Python 3.12 y `requirements-test.txt`.
- Job de frontend con Node 22, `npm ci`, `npm test` y `npm run build`.
- Ejecución en cada push a `main` y en cada pull request.
- Plantillas de issue para errores y funcionalidades.

## Criterios de aceptación

- [x] La CI no descarga torch ni ChromaDB.
- [x] Los dos jobs corren en paralelo.
- [x] El estado se muestra como badge en el README.
- [x] Un fallo de pruebas bloquea la fusión.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/4)

---

### #5 · docs: publicar changelog y dossier PDF del proyecto

**Estado:** Cerrada · **Etiquetas:** `documentation` · **Hito:** v1.0.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** 14/12/2026 22:25 UTC

## Contexto

La documentación estaba dispersa en Markdown. Se necesita una versión PDF
equivalente para revisión, entrega y presentación, además de un changelog
formal de la versión 1.0.0.

## Alcance

- Changelog siguiendo Keep a Changelog y Versionado Semántico.
- Catálogo de issues y de pull requests generado desde GitHub.
- PDFs individuales de arquitectura, modelo de datos, pruebas, changelog,
  issues y PRs/commits.
- Dossier único que reúne todos los documentos.

## Criterios de aceptación

- [x] Todos los documentos, salvo el README, existen en Markdown y PDF.
- [x] Los PDFs se pueden regenerar con un comando.
- [x] El catálogo refleja el estado real del repositorio.
- [x] El changelog enlaza a la release v1.0.0.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/5)

---

### #6 · perf: evitar cargar torch y ChromaDB al importar el RAG

**Estado:** Cerrada · **Etiquetas:** `enhancement`, `tests` · **Hito:** v1.0.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** 14/12/2026 22:21 UTC

## Contexto

Importar `app.ai.rag` cargaba ChromaDB, PyMuPDF, torch y transformers incluso
para usar solo `build_retrieval_query`. Eso hacía lento el arranque y obligaba a
instalar más de 2 GB de dependencias para ejecutar pruebas.

## Alcance

- Exponer el paquete con imports perezosos (PEP 562).
- Mover las dependencias pesadas dentro de las funciones que las usan.
- Añadir una prueba que verifique que torch y ChromaDB no se importan.

## Criterios de aceptación

- [x] `build_retrieval_query` funciona sin cargar el modelo de embeddings.
- [x] La suite de backend corre solo con `requirements-test.txt`.
- [x] El comportamiento de recuperación no cambia.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/6)

---

### #7 · test: verificar el aislamiento de proyectos por usuario

**Estado:** Cerrada · **Etiquetas:** `tests`, `security` · **Hito:** v1.0.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** 14/12/2026 22:21 UTC

## Contexto

La autorización se aplica filtrando por `user_id`, pero no había una prueba que
demostrara que un usuario no puede listar, leer, modificar ni borrar proyectos
de otra cuenta.

## Alcance

- Crear un segundo usuario y un proyecto ajeno en la base de prueba.
- Verificar que el listado solo devuelve proyectos propios.
- Verificar `404` al consultar formularios o borrar el proyecto ajeno.
- Verificar `404` al intentar guardar un plan ajeno.

## Criterios de aceptación

- [x] La prueba falla si se elimina el filtro por `user_id`.
- [x] El recurso ajeno responde `404`, no `403`, para no revelar su existencia.
- [x] La prueba corre en CI.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/7)

---

### #8 · docs: generar PDFs de toda la documentación

**Estado:** Cerrada · **Etiquetas:** `documentation` · **Hito:** v1.0.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** 14/12/2026 22:25 UTC

## Contexto

Los entregables se solicitan tanto en GitHub como en PDF. Convertir manualmente
Markdown a PDF es propenso a errores y pierde los diagramas.

## Alcance

- Pipeline reproducible con Markdown + WeasyPrint.
- PDFs individuales por documento y un dossier consolidado.
- Diagramas SVG incrustados con buena resolución.
- Portada, numeración de páginas y estilos de tablas y código.

## Criterios de aceptación

- [x] Un solo comando regenera todos los PDFs.
- [x] Los diagramas se ven nítidos.
- [x] El dossier incluye todas las secciones menos el README.
- [x] Los PDFs quedan versionados en `docs/pdf/`.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/8)

---

### #9 · feat: ampliar el corpus documental del RAG

**Estado:** Abierta · **Etiquetas:** `enhancement`, `good first issue` · **Hito:** v1.1.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** —

## Contexto

El índice contiene una guía metodológica. La calidad y cobertura de las citas
mejoran si se incorporan otros documentos de planificación local, participación
y gestión de riesgos.

## Alcance propuesto

- Añadir PDFs a `backend/app/ai/rag/documents/`.
- Verificar la ingesta automática y los metadatos de página/sección.
- Añadir consultas de evaluación con fuentes esperadas.
- Documentar el origen y la licencia de cada documento.

## Criterios de aceptación

- [ ] La ingesta detecta los nuevos documentos.
- [ ] Las búsquedas devuelven fragmentos pertinentes.
- [ ] El informe cita páginas y secciones correctas.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/9)

---

### #10 · feat: validar Google OAuth con una cuenta real

**Estado:** Abierta · **Etiquetas:** `enhancement` · **Hito:** v1.1.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** —

## Contexto

El flujo de Clerk está integrado, pero Google OAuth no se ha probado con una
cuenta real en un entorno desplegado.

## Alcance propuesto

- Configurar el proveedor de Google en Clerk.
- Probar registro, inicio de sesión y cierre de sesión.
- Verificar la creación del usuario en PostgreSQL.
- Documentar los orígenes autorizados y las variables necesarias.

## Criterios de aceptación

- [ ] Un usuario nuevo puede registrarse con Google.
- [ ] `/auth/me` devuelve el perfil correcto.
- [ ] El cierre de sesión invalida el acceso al backend.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/10)

---

### #11 · test: añadir pruebas de componentes Vue y end-to-end

**Estado:** Abierta · **Etiquetas:** `enhancement`, `tests` · **Hito:** v1.1.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** —

## Contexto

La lógica pura del frontend está cubierta, pero no hay pruebas de componentes ni
del flujo completo en un navegador.

## Alcance propuesto

- Incorporar Vitest y Vue Test Utils.
- Probar creación de proyecto, guardado de formulario y vista del plan.
- Añadir una prueba end-to-end con Playwright.
- Ejecutar ambas suites en CI.

## Criterios de aceptación

- [ ] Los componentes críticos tienen pruebas.
- [ ] El flujo de creación y generación se prueba de extremo a extremo.
- [ ] La CI publica los artefactos de las pruebas.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/11)

---

### #12 · feat: exportar el informe a PDF y DOCX

**Estado:** Abierta · **Etiquetas:** `enhancement` · **Hito:** v1.1.0

**Creada:** 14/12/2026 22:17 UTC · **Cerrada:** —

## Contexto

Hoy el plan se descarga en Markdown. Los equipos técnicos suelen necesitar un
documento listo para imprimir o editar en Word.

## Alcance propuesto

- Generar PDF con portada, secciones y fuentes.
- Generar DOCX editable.
- Incluir fecha, proyecto, modelo y advertencias.
- Añadir pruebas de los generadores.

## Criterios de aceptación

- [ ] El PDF conserva tablas y jerarquía del informe.
- [ ] El DOCX se abre correctamente en LibreOffice y Word.
- [ ] Las fuentes citadas incluyen página y sección.

[Ver conversación en GitHub](https://github.com/brustlinket12/comunilab/issues/12)

---
