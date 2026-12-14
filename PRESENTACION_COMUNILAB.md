# ComuniLab — Presentación (5 minutos máximo)

**Objetivo:** explicar qué es ComuniLab, cómo está construido y demostrarlo en vivo.
**Duración:** 5 minutos exactos: 3 min 45 s de diapositivas + 1 min 15 s de demo.
**Regla de oro:** si el tiempo aprieta, se recortan los detalles de las diapositivas 3 y 4, nunca la demo.

## ¿Para qué sirve ComuniLab?

En una frase: **para que el levantamiento comunitario se convierta en un plan de intervención útil, revisable y defendible**, en lugar de quedarse en formularios.

- **Capturar** el territorio con cuatro formularios estructurados (desarrollo humano, comunitario, económico y medio ambiente).
- **Guardar** el expediente completo del proyecto: usuarios, levantamientos e informes.
- **Interpretar** los datos con tres agentes de IA: diagnóstico, diseño del plan y auditoría.
- **Fundamentar** cada recomendación con fragmentos reales de una guía metodológica, citando documento, página y sección.
- **Advertir** lo que no está confirmado en vez de inventarlo.
- **Entregar** un informe editable y descargable que el equipo técnico puede revisar y ejecutar.

---

## 1. Diapositiva 1 · Portada (30 s)

**Mensaje:** ComuniLab convierte el levantamiento comunitario en un plan de intervención trazable, auditable y basado en evidencia.

Qué decir:

> «Buenos días. Les presento ComuniLab, una plataforma web que ayuda a equipos comunitarios a convertir el levantamiento de campo en un plan de intervención claro, viable y auditable. La pregunta que nos motivó fue sencilla: ¿qué pasa después de recoger la información en el territorio? Muchas veces se queda en formularios y no se traduce en un plan técnico que pueda revisarse, defenderse o ejecutarse.»

Puntos de apoyo:

- Cuatro tipos de levantamiento: desarrollo humano, comunitario, económico y medio ambiente.
- El resultado es un informe con diagnóstico, objetivos, actividades, cronograma, indicadores, riesgos, auditoría y fuentes.
- Todo queda guardado en el proyecto y se puede editar y descargar.

---

## 2. Diapositiva 2 · Arquitectura final (75 s)

**Mensaje:** tres capas y una idea: el frontend captura el territorio, el backend lo guarda y la IA lo interpreta con evidencia.

Qué decir:

> «La arquitectura tiene tres capas. El frontend está hecho en Vue 3 con Tailwind, componentes accesibles y Clerk para la autenticación. El backend es FastAPI y guarda todo en PostgreSQL: usuarios, proyectos, levantamientos e informes. Y la tercera capa es la inteligencia artificial: usamos LangGraph para orquestar tres agentes que se ejecutan en cadena y modelos de Groq para generar las respuestas.
>
> La pieza clave es el RAG. Indexamos la guía metodológica de planes de desarrollo local con el modelo de embeddings BGE-M3 y la almacenamos en ChromaDB. Cuando se genera el informe, el sistema recupera fragmentos reales del documento y se los entrega a los agentes como evidencia.»

Puntos de apoyo:

- Diagnosticador: problema principal, causas, necesidades, recursos y limitaciones.
- Diseñador: objetivo general, objetivos específicos, actividades con responsables y plazos, indicadores y riesgos.
- Auditor: revisa la coherencia, señala problemas, supuestos no confirmados y recomendaciones.
- Trazabilidad: cada fuente muestra documento, página, sección y qué agente la citó.

---

## 3. Diapositiva 3 · Modelo de datos (45 s)

**Mensaje:** el expediente completo vive en cuatro tablas y dos documentos JSONB.

Qué decir:

> «El modelo de datos es deliberadamente pequeño: cuatro tablas. Usuarios, proyectos, respuestas de formularios e informes. Los levantamientos y los informes se guardan como JSONB, así el documento puede evolucionar sin una migración por cada campo. Cada usuario solo ve sus proyectos: todas las consultas filtran por propietario, y un proyecto ajeno responde 404 para no revelar que existe. Las pruebas corren sobre SQLite en memoria, así que no necesitamos PostgreSQL para validar el código.»

Puntos de apoyo:

- `users` → `projects` → `form_responses` y `reports`.
- Sin cascada en la base: el borrado de hijos es explícito y transaccional.
- Índices por clave primaria y `users.clerk_id`.

---

## 4. Diapositiva 4 · Pruebas y entrega (60 s)

**Mensaje:** no entregamos una caja negra: hay pruebas, integración continua y documentación.

Qué decir:

> «La calidad está cubierta con 54 pruebas automatizadas: 32 de backend con pytest y 22 de frontend con node:test. Se ejecutan en GitHub Actions en cada push y en cada pull request, junto con la compilación de producción del frontend. El trabajo se gestionó con 12 issues, 4 pull requests fusionados tras pasar la CI y dos hitos. La documentación incluye arquitectura, modelo de datos, estrategia de pruebas, changelog y este dossier en PDF. La versión 1.0.0 está etiquetada y publicada como release.»

Puntos de apoyo:

- 54 pruebas: integración de la API, aislamiento por usuario, normalización del informe, RAG y utilidades del frontend.
- CI en verde sobre `main`.
- Roadmap v1.1.0: ampliar el corpus, OAuth real, pruebas end-to-end y exportación PDF/DOCX.

---

## 5. Demo (75 s)

### Cómo funciona el modo demostración

- En `/login`, el botón **«Entrar en modo demostración»** inicia sesión sin Clerk ni backend.
- Los datos viven en `sessionStorage`: proyectos de ejemplo, un levantamiento completo de San Miguel y un plan de trabajo ya generado.
- Nada se envía a un servidor y todo se reinicia al cerrar la pestaña.
- Si hay backend y sesión real, la misma interfaz crea proyectos y guarda formularios en PostgreSQL.

### Guion de la demo (75 s)

| Tiempo | Qué hacer | Qué destacar |
| --- | --- | --- |
| 0–10 s | Abrir la app y pulsar **Entrar en modo demostración** | La autenticación se resuelve con Clerk en producción |
| 10–25 s | En **Proyectos**, señalar los cuatro proyectos y los filtros | Cada proyecto tiene su tipo de intervención |
| 25–40 s | Abrir **Fortalecimiento del desarrollo comunitario de San Miguel** | El proyecto muestra su levantamiento completo |
| 40–55 s | Abrir el **Plan de trabajo** | Diagnóstico, objetivos, cronograma de 6 meses, indicadores, riesgos y referencias |
| 55–68 s | Descargar el plan en **Markdown** | El informe es un documento del proyecto, editable y reutilizable |
| 68–75 s | Cerrar con una frase | «En un minuto pasamos del territorio al plan descargable» |

**Consejo:** no generes un informe en vivo; tarda unos 40 segundos. Muestra uno ya generado y, si quieres, señala las fuentes con página y sección.

**Frase de cierre:**

> «ComuniLab conecta el levantamiento comunitario, una metodología documentada y la inteligencia artificial, manteniendo siempre la trazabilidad y el criterio humano en la revisión. Muchas gracias. ¿Tienen alguna pregunta?»

---

## 6. Reparto del tiempo

| Bloque | Tiempo | Acumulado |
| --- | --- | --- |
| Diapositiva 1 · Portada | 30 s | 0:30 |
| Diapositiva 2 · Arquitectura | 75 s | 1:45 |
| Diapositiva 3 · Modelo de datos | 45 s | 2:30 |
| Diapositiva 4 · Pruebas y entrega | 60 s | 3:30 |
| Demo | 75 s | 4:45 |
| Cierre y margen | 15 s | 5:00 |

---

## 7. Anexo para preguntas

- **¿Dónde se ejecuta la IA?** Los agentes usan Groq; los embeddings se calculan localmente con BGE-M3 y el índice vive en ChromaDB.
- **¿Qué pasa si el modelo falla?** El backend responde con un error controlado y el frontend muestra el mensaje; el informe anterior no se pierde.
- **¿Se puede editar el informe?** Sí, el plan se puede ajustar y guardar; el informe es un documento del proyecto.
- **¿Cómo se evita inventar datos?** El prompt obliga a usar solo el levantamiento y la evidencia, a citar fragmentos y a marcar lo que no está confirmado.
- **¿Qué falta?** Probar Google OAuth con una cuenta real, ampliar el corpus documental y añadir pruebas end-to-end.
- **¿Por qué JSONB?** El informe evoluciona como documento; JSONB evita migraciones por cada campo y PostgreSQL permite consultarlo.
