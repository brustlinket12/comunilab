# ComuniLab — Guion de presentación (5 minutos)

**Objetivo:** explicar qué es ComuniLab, cómo está construido y cómo funciona, en un tono natural.
**Duración:** ~5 minutos (≈700 palabras). Los tiempos son orientativos.

---

## 1. Apertura (40 s)

Buenos días. Les voy a presentar **ComuniLab**, una plataforma web que ayuda a equipos comunitarios a convertir el levantamiento de campo en un plan de intervención claro, viable y auditable.

La pregunta que nos motivó fue sencilla: ¿qué pasa después de recoger la información en el territorio? Muchas veces esa información se queda en formularios y no se traduce en un plan técnico que pueda revisarse, defenderse o ejecutarse.

---

## 2. El problema (45 s)

En el trabajo comunitario se recogen datos sobre población, servicios, organización, infraestructura y prioridades. Pero pasar de esos datos a un plan requiere tiempo, metodología y experiencia técnica.

Además, con la IA aparece un riesgo nuevo: que el plan suene muy bien pero esté inventado. Nosotros quisimos evitar exactamente eso. ComuniLab no genera texto porque sí: genera un informe apoyado en el levantamiento real y en una metodología documentada, y además lo somete a una auditoría crítica.

---

## 3. Qué es ComuniLab (40 s)

ComuniLab permite crear un proyecto, completar uno de cuatro formularios de levantamiento —desarrollo humano, desarrollo comunitario, desarrollo económico y medio ambiente— y, con esa información, generar un informe que incluye diagnóstico, objetivos, actividades, cronograma, indicadores, riesgos, una auditoría y las fuentes documentales consultadas.

Todo queda guardado en el proyecto y puede revisarse, editarse y descargarse en Markdown.

---

## 4. Arquitectura (70 s)

La arquitectura tiene tres capas.

La primera es el **frontend**, hecho en **Vue 3**, con **Tailwind** y componentes accesibles. Ahí están las pantallas de proyectos, los formularios y la vista del informe. La autenticación se resuelve con **Clerk**.

La segunda es el **backend**, en **FastAPI**, que expone la API y guarda todo en **PostgreSQL**: usuarios, proyectos, respuestas de los formularios e informes.

La tercera es la **capa de inteligencia artificial**. Usamos **LangGraph** para orquestar tres agentes y modelos de **Groq** para generar las respuestas. Y aquí está la pieza clave: un sistema **RAG**. Indexamos la guía metodológica de planes de desarrollo local con el modelo de embeddings **BGE-M3** y la almacenamos en **ChromaDB**. Así, cuando se genera el informe, el sistema recupera fragmentos reales del documento y se los entrega a los agentes como evidencia.

En una frase: el frontend captura el territorio, el backend lo guarda y la capa de IA lo interpreta con evidencia.

---

## 5. Cómo funciona (90 s)

El flujo es en tres pasos.

**Primero**, el usuario crea un proyecto y completa el levantamiento. Ese formulario se guarda como JSON en la base de datos.

**Segundo**, al pulsar *Generar informe IA*, el backend construye una consulta con las respuestas del levantamiento, recupera los fragmentos más relevantes del documento y ejecuta tres agentes en cadena:

- el **Diagnosticador** identifica el problema principal, sus causas, necesidades, recursos y limitaciones;
- el **Diseñador** construye el objetivo general, los objetivos específicos, las actividades con responsables y plazos, los indicadores y los riesgos;
- y el **Auditor** revisa la coherencia del plan, señala problemas, supuestos no confirmados y recomendaciones.

**Tercero**, todo se normaliza y se guarda como un único informe en PostgreSQL. En pantalla se ve el diagnóstico, el plan, la auditoría y las fuentes, con el documento, la página y la sección de cada fragmento. También se indica si una fuente fue citada por los agentes o solo consultada.

Si falta información, el sistema lo dice con advertencias; no rellena huecos con inventos.

---

## 6. Valor diferencial (40 s)

Lo que diferencia a ComuniLab no es solo que use IA, sino **cómo** la usa.

Primero, hay trazabilidad: podemos señalar de qué página del documento sale una afirmación metodológica. Segundo, hay auditoría: el propio sistema cuestiona el plan antes de entregarlo. Tercero, hay honestidad: cuando no hay datos o evidencia, se muestra una advertencia en lugar de una respuesta inventada.

Eso convierte a la herramienta en un apoyo para el equipo técnico, no en una caja negra que decide por la comunidad.

---

## 7. Cierre (30 s)

En resumen: ComuniLab conecta el levantamiento comunitario, una metodología documentada y la inteligencia artificial, manteniendo siempre la trazabilidad y el criterio humano en la revisión.

El proyecto ya está funcionando: se puede crear un proyecto, completar el formulario, generar el informe con evidencia real y descargarlo. Muchas gracias. ¿Tienen alguna pregunta?

---

## Anexo para preguntas

- **¿Dónde se ejecuta la IA?** Los agentes usan Groq; los embeddings se calculan localmente con BGE-M3, y el índice vive en ChromaDB.
- **¿Qué pasa si el modelo falla?** El backend responde con un error controlado y el frontend muestra el mensaje; el informe anterior no se pierde.
- **¿Se puede editar el informe?** Sí, el plan se puede ajustar y guardar; el informe es un documento del proyecto.
- **¿Cómo se evita inventar datos?** El prompt obliga a usar solo el levantamiento y la evidencia, a citar fragmentos y a marcar lo que no está confirmado.
- **¿Qué falta?** Probar Google OAuth con una cuenta real y ampliar el corpus documental.

**Consejo para la demo:** no generes el informe en vivo si tienes poco tiempo (tarda unos 40 segundos). Muestra un informe ya generado y, si quieres, señala las fuentes con página y sección. La descarga en Markdown sí es instantánea.
