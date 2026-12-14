# Pull requests y commits

**Repositorio:** [brustlinket12/comunilab](https://github.com/brustlinket12/comunilab)  
**Generado:** 14/12/2026 22:25 UTC  
**Resumen:** 4 pull requests · 4 fusionados

## Pull requests

| # | Estado | Título | Rama | Fusionado |
| --- | --- | --- | --- | --- |
| [#13](https://github.com/brustlinket12/comunilab/pull/13) | ✅ Fusionado | ci: ejecutar pruebas y build en GitHub Actions | `ci/github-actions` | 14/12/2026 22:22 UTC |
| [#14](https://github.com/brustlinket12/comunilab/pull/14) | ✅ Fusionado | test: añadir suites automatizadas de backend y frontend | `test/automated-suites` | 14/12/2026 22:21 UTC |
| [#15](https://github.com/brustlinket12/comunilab/pull/15) | ✅ Fusionado | docs: documentar la arquitectura final y el modelo de datos | `docs/architecture-and-data-model` | 14/12/2026 22:24 UTC |
| [#16](https://github.com/brustlinket12/comunilab/pull/16) | ✅ Fusionado | docs: publicar changelog y dossier PDF del proyecto | `docs/comunilab-dossier` | 14/12/2026 22:25 UTC |

## Detalle de los pull requests

### PR #13 · ci: ejecutar pruebas y build en GitHub Actions

**Estado:** fusión · **Rama:** `ci/github-actions` → `main` · **Autor:** @brustlinket12

## Resumen

Añade integración continua para pruebas y compilación.

## Cambios

- Job de backend con Python 3.12 y `requirements-test.txt`.
- Job de frontend con Node 22, `npm ci`, `npm test` y `npm run build`.
- Ejecución en push a `main` y en pull requests.
- Plantillas de issue para errores y funcionalidades.

## Cómo probar

Este pull request ejecuta los dos jobs. El badge del README refleja el resultado de `main`.

Closes #4

[Ver pull request](https://github.com/brustlinket12/comunilab/pull/13)

---

### PR #14 · test: añadir suites automatizadas de backend y frontend

**Estado:** fusión · **Rama:** `test/automated-suites` → `main` · **Autor:** @brustlinket12

## Resumen

Añade las suites automatizadas de backend y frontend, sin dependencias pesadas.

## Cambios

- 32 pruebas de backend con pytest, `TestClient`, SQLite en memoria y auth simulada.
- 22 pruebas de frontend con `node:test` para datos, formularios, plan y utilidades.
- Configuración de pytest y `requirements-test.txt` para una CI ligera.
- Prueba explícita de aislamiento de proyectos por usuario.
- Prueba que garantiza que el RAG no carga torch ni ChromaDB al importar.

## Cómo probar

```bash
cd backend && pip install -r requirements-test.txt && python -m pytest
cd frontend && npm test
```

## Resultado

54 pruebas en verde. No requiere PostgreSQL, Clerk, Groq ni el modelo BGE-M3.

Closes #1
Closes #2
Closes #6
Closes #7

[Ver pull request](https://github.com/brustlinket12/comunilab/pull/14)

---

### PR #15 · docs: documentar la arquitectura final y el modelo de datos

**Estado:** fusión · **Rama:** `docs/architecture-and-data-model` → `main` · **Autor:** @brustlinket12

## Resumen

Documenta la arquitectura final, el modelo de datos y la estrategia de pruebas.

## Cambios

- `docs/ARQUITECTURA.md` con diagrama, componentes, flujo, seguridad y decisiones.
- `docs/MODELO_DE_DATOS.md` con ERD, tablas, relaciones y estructuras JSONB.
- `docs/PRUEBAS.md` con estrategia, inventario de las 54 pruebas y brechas.
- Diagramas SVG para GitHub y PDF.
- Pipeline reproducible de PDF con Markdown + WeasyPrint.

## Cómo revisar

- Abrir los enlaces del README.
- Verificar que los diagramas se renderizan en GitHub.
- Comparar el modelo con `backend/app/models.py`.

Closes #3

[Ver pull request](https://github.com/brustlinket12/comunilab/pull/15)

---

### PR #16 · docs: publicar changelog y dossier PDF del proyecto

**Estado:** fusión · **Rama:** `docs/comunilab-dossier` → `main` · **Autor:** @brustlinket12

## Resumen

Publica el changelog de la versión 1.0.0, los catálogos de GitHub y todos los PDF de documentación.

## Cambios

- `CHANGELOG.md` con formato Keep a Changelog y Versionado Semántico.
- `docs/ISSUES.md` y `docs/PRS_Y_COMMITS.md` generados desde la API de GitHub.
- PDFs individuales: arquitectura, modelo de datos, pruebas, changelog, issues y PRs/commits.
- `docs/pdf/ComuniLab-Dossier.pdf` con todas las secciones.
- Script reproducible `docs/generate_github_docs.py`.

## Cómo revisar

- Ejecutar `python docs/build_pdf.py` y comprobar los PDFs.
- Verificar que el dossier incluye todas las secciones, salvo el README.

Closes #5
Closes #8

[Ver pull request](https://github.com/brustlinket12/comunilab/pull/16)

---

## Historial de commits

**Total en la rama principal:** 11

| Commit | Tipo | Mensaje | Autor | Fecha |
| --- | --- | --- | --- | --- |
| [`2f3d179`](https://github.com/brustlinket12/comunilab/commit/2f3d1798845ae4c9dc1e02f619f142e3983bf238) | `chore` | chore: initialize repository with license and ignore rules | @brustlinket12 | 14/12/2026 21:13 UTC |
| [`ed0b337`](https://github.com/brustlinket12/comunilab/commit/ed0b337e64ff6d49e814cd9da56b17984bd5d25e) | `feat` | feat(ai): add LangGraph agents, report normalization and RAG pipeline | @brustlinket12 | 14/12/2026 21:13 UTC |
| [`c4f126c`](https://github.com/brustlinket12/comunilab/commit/c4f126c17f7da1880f35a66a035c2a291673ec35) | `feat` | feat(backend): add FastAPI API with Clerk auth and PostgreSQL persistence | @brustlinket12 | 14/12/2026 21:13 UTC |
| [`80a121a`](https://github.com/brustlinket12/comunilab/commit/80a121aaad3f378cb3b9a2581d4a5e9c431ae75a) | `feat` | feat(frontend): add Vue 3 interface with Clerk and API client | @brustlinket12 | 14/12/2026 21:13 UTC |
| [`bb5a322`](https://github.com/brustlinket12/comunilab/commit/bb5a32275f2042a1b8d3f445b99e3b85f53c8e84) | `docs` | docs: add project README, presentation script and UI reference | @brustlinket12 | 14/12/2026 21:13 UTC |
| [`5115832`](https://github.com/brustlinket12/comunilab/commit/51158321b459eafe97abd252f17f54f5a08b3f5b) | `chore` | chore(test): configure pytest and lightweight test dependencies | @brustlinket12 | 14/12/2026 21:13 UTC |
| [`58b9052`](https://github.com/brustlinket12/comunilab/commit/58b90529922a96f2cfb8781dfb00490297da5174) | `test` | test(backend): add 32 unit and integration tests | @brustlinket12 | 14/12/2026 21:13 UTC |
| [`bc3aaa1`](https://github.com/brustlinket12/comunilab/commit/bc3aaa1b0ab048de60783a39963b8ec3fcd36009) | `test` | test(frontend): add 22 unit tests with node:test | @brustlinket12 | 14/12/2026 21:13 UTC |
| [`468566d`](https://github.com/brustlinket12/comunilab/commit/468566d2d7ce4e2fb8e65019b446d3e416a11508) | `ci` | ci: run backend tests, frontend tests and build on GitHub Actions | @brustlinket12 | 14/12/2026 22:18 UTC |
| [`e422226`](https://github.com/brustlinket12/comunilab/commit/e422226fb7b9ac5b67162e9e92c36cd987543649) | `docs` | docs: document the final architecture, data model and test strategy | @brustlinket12 | 14/12/2026 22:23 UTC |
| [`452c5ae`](https://github.com/brustlinket12/comunilab/commit/452c5ae832dff8d0d3bc366962bb6bef5e0badf0) | `docs` | docs: publish the 1.0.0 changelog and PDF dossier | @brustlinket12 | 14/12/2026 22:24 UTC |

### Convención de commits

El repositorio usa [Conventional Commits](https://www.conventionalcommits.org/es/):

| Tipo | Uso |
| --- | --- |
| `feat` | Nueva funcionalidad |
| `fix` | Corrección de errores |
| `docs` | Documentación |
| `test` | Pruebas |
| `ci` | Integración continua |
| `refactor` | Cambio interno sin alterar comportamiento |
| `chore` | Mantenimiento y configuración |
