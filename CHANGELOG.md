# Changelog

Todos los cambios relevantes de ComuniLab se documentan en este archivo.

El formato sigue [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/)
y el proyecto usa [Versionado Semántico](https://semver.org/lang/es/).

## [1.0.0] - 2026-12-14

Primera versión estable de la plataforma: captura del levantamiento, generación
de informes con evidencia, auditoría automática y documentación completa.

### Añadido

- Autenticación con Clerk y validación de tokens en el backend.
- Gestión de proyectos por usuario con aislamiento de datos.
- Cuatro formularios de levantamiento: desarrollo humano, desarrollo
  comunitario, desarrollo económico y medio ambiente y hábitat.
- Guardado idempotente de formularios y planes en PostgreSQL (JSONB).
- Grafo de tres agentes con LangGraph: Diagnosticador, Diseñador y Auditor.
- Integración con GroqCloud y modelo configurable mediante `GROQ_MODEL`.
- Sistema RAG con BGE-M3, ChromaDB e ingesta de PDF con metadatos de página y
  sección.
- Informe normalizado con diagnóstico, objetivos, actividades, indicadores,
  resultados, riesgos, auditoría, fuentes y advertencias.
- Trazabilidad de fuentes: documento, página, sección, extracto y agentes que
  citan cada fragmento.
- Frontend Vue 3 con pantallas de proyectos, creación guiada, levantamiento,
  plan de trabajo y descarga en Markdown.
- Suite de 54 pruebas automatizadas: 32 de backend y 22 de frontend.
- Pipeline de CI con GitHub Actions para pruebas y compilación.
- Documentación de arquitectura, modelo de datos, estrategia de pruebas,
  issues y PRs.
- Dossier PDF con toda la documentación del proyecto.

### Cambiado

- El RAG usa imports perezosos: importar el paquete ya no carga torch,
  transformers ni ChromaDB.
- El tipo JSONB de PostgreSQL se declara con una variante JSON para permitir
  pruebas sobre SQLite sin cambiar el comportamiento en producción.
- El modelo por defecto de los agentes es `openai/gpt-oss-20b` para respetar
  los límites de la cuenta gratuita de Groq.

### Corregido

- El borrado de un proyecto elimina explícitamente formularios e informes
  hijos, ya que las tablas no declaran cascada.
- La generación de informes responde con errores controlados (503/502) cuando
  el modelo no está disponible o devuelve una respuesta inválida.
- Los proyectos antiguos sin `type_id` siguen pudiendo generar informes usando
  su primer formulario guardado.

### Seguridad

- Los tokens se validan en cada petición y las consultas siempre filtran por el
  usuario propietario del proyecto.
- Los secretos se leen de variables de entorno y los archivos `.env` están
  excluidos del repositorio.
- CORS restringido a los orígenes configurados.

## [Unreleased]

### Planeado

- Ampliar el corpus documental del RAG.
- Validar Google OAuth con una cuenta real.
- Exportación del informe a PDF y DOCX.
- Pruebas de componentes del frontend.
- Métricas de uso y observabilidad.

[1.0.0]: https://github.com/brustlinket12/comunilab/releases/tag/v1.0.0
[Unreleased]: https://github.com/brustlinket12/comunilab/compare/v1.0.0...HEAD
