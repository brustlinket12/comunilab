#!/usr/bin/env python3
"""Genera la presentación de 4 diapositivas de ComuniLab en un solo PDF.

Uso:
    python docs/build_slides.py

Dependencias:
    pip install -r docs/requirements-docs.txt

Salida:
    docs/pdf/ComuniLab-Presentacion-4-Diapositivas.pdf
"""

from __future__ import annotations

import sys
from datetime import date
from pathlib import Path

try:
    from weasyprint import HTML
except ImportError as exc:  # pragma: no cover - herramienta local
    raise SystemExit(
        "Faltan dependencias de documentación: "
        "pip install -r docs/requirements-docs.txt"
    ) from exc

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
PDF_DIR = DOCS / "pdf"
BUILD_DIR = DOCS / ".build"
REPO_URL = "https://github.com/brustlinket12/comunilab"

CSS = """
@page {
  size: 297mm 167mm;   /* 16:9 */
  margin: 0;
}
* { box-sizing: border-box; }
body {
  font-family: "DejaVu Sans", Arial, sans-serif;
  margin: 0;
  color: #1e293b;
  font-size: 9.6pt;
  line-height: 1.4;
}
.slide {
  width: 297mm;
  height: 167mm;
  padding: 11mm 14mm 9mm 14mm;
  page-break-after: always;
  position: relative;
  background: #ffffff;
  overflow: hidden;
}
.slide:last-child { page-break-after: auto; }
.slide::before {
  content: "";
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 5mm;
  background: #0f766e;
}
.kicker {
  font-size: 7.6pt;
  letter-spacing: 2.4px;
  text-transform: uppercase;
  color: #0f766e;
  font-weight: bold;
  margin: 2mm 0 0 0;
}
h1 {
  font-size: 22pt;
  color: #0f172a;
  margin: 1mm 0 2mm 0;
  line-height: 1.1;
}
h2 {
  font-size: 19pt;
  color: #0f172a;
  margin: 1mm 0 2mm 0;
  line-height: 1.1;
}
.subtitle {
  font-size: 11pt;
  color: #334155;
  margin: 0 0 5mm 0;
}
.rule {
  width: 26mm;
  height: 1.4mm;
  background: #0f766e;
  margin: 2mm 0 4mm 0;
}
.small { font-size: 8.4pt; color: #475569; }
.footer {
  position: absolute;
  left: 14mm; right: 14mm; bottom: 5mm;
  display: flex;
  justify-content: space-between;
  font-size: 7.4pt;
  color: #64748b;
  border-top: 0.3mm solid #e2e8f0;
  padding-top: 1.4mm;
}
.chips { margin-top: 3mm; }
.chip {
  display: inline-block;
  border: 0.35mm solid #99f6e4;
  background: #f0fdfa;
  color: #115e59;
  border-radius: 6mm;
  padding: 1.3mm 3.4mm;
  font-size: 8.2pt;
  font-weight: bold;
  margin: 0 1.6mm 1.6mm 0;
}
.cols { width: 100%; border-collapse: collapse; }
.cols td { vertical-align: top; padding: 0; }
.cols td.left { width: 58%; padding-right: 7mm; }
.cols td.right { width: 42%; }
.figure {
  width: 100%;
  border: 0.3mm solid #e2e8f0;
  border-radius: 2mm;
  background: #f8fafc;
  padding: 2mm;
}
.figure img { width: 100%; height: auto; display: block; }
ul { margin: 2mm 0; padding-left: 5mm; }
li { margin: 1.5mm 0; }
li strong { color: #0f172a; }
.note {
  border-left: 1.1mm solid #0ea5e9;
  background: #f0f9ff;
  color: #0c4a6e;
  padding: 2.2mm 3.4mm;
  font-size: 8.3pt;
  border-radius: 0 1.6mm 1.6mm 0;
  margin-top: 3mm;
}
.stats { width: 100%; border-collapse: separate; border-spacing: 2.4mm 0; margin: 4mm -2.4mm 2mm -2.4mm; }
.stats td {
  width: 25%;
  background: #f8fafc;
  border: 0.3mm solid #e2e8f0;
  border-radius: 2.2mm;
  padding: 3mm 2mm;
  text-align: center;
  vertical-align: middle;
}
.stat-number { font-size: 20pt; font-weight: bold; color: #0f766e; line-height: 1.05; }
.stat-label { font-size: 7.6pt; color: #475569; text-transform: uppercase; letter-spacing: 0.6px; margin-top: 1mm; }
.timeline { margin-top: 2mm; }
.timeline td { padding: 1.2mm 0; vertical-align: top; font-size: 8.6pt; }
.timeline td.dot { width: 5mm; }
.dot-mark {
  width: 2.4mm; height: 2.4mm; border-radius: 50%;
  background: #0f766e; margin-top: 1.2mm;
}
.mono { font-family: "DejaVu Sans Mono", monospace; font-size: 8pt; color: #334155; }
"""


def slide(content: str, footer_left: str) -> str:
    return f"""
<div class="slide">
  {content}
  <div class="footer">
    <span>{footer_left}</span>
    <span>ComuniLab · {REPO_URL.replace('https://', '')}</span>
  </div>
</div>
"""


def build_html() -> str:
    arch = (DOCS / "diagrams" / "arquitectura.svg").as_uri()
    erd = (DOCS / "diagrams" / "modelo-de-datos.svg").as_uri()
    today = date.today().strftime("%d/%m/%Y")

    cover = f"""
<p class="kicker">Presentación del proyecto</p>
<h1>ComuniLab</h1>
<p class="subtitle">Del levantamiento comunitario a un plan de intervención
trazable, auditable y basado en evidencia documental.</p>
<div class="rule"></div>
<div class="chips">
  <span class="chip">Vue 3 + FastAPI</span>
  <span class="chip">PostgreSQL</span>
  <span class="chip">LangGraph + Groq</span>
  <span class="chip">RAG · BGE-M3 + ChromaDB</span>
  <span class="chip">54 pruebas</span>
  <span class="chip">GitHub Actions</span>
</div>
<div class="note">
Cuatro formularios de levantamiento (desarrollo humano, comunitario, económico y
medio ambiente) se convierten en un informe con diagnóstico, objetivos,
actividades, indicadores, riesgos, auditoría y fuentes citadas por página.
</div>
"""

    architecture = f"""
<p class="kicker">Diapositiva 2 · Arquitectura</p>
<h2>Arquitectura final</h2>
<table class="cols">
  <tr>
    <td class="left">
      <div class="figure"><img src="{arch}" alt="Arquitectura de ComuniLab"></div>
    </td>
    <td class="right">
      <ul>
        <li><strong>Frontend Vue 3</strong> con Clerk para la sesión y un cliente API centralizado.</li>
        <li><strong>FastAPI + PostgreSQL</strong>: proyectos aislados por usuario y documentos JSONB.</li>
        <li><strong>LangGraph</strong>: Diagnosticador → Diseñador → Auditor sobre la misma evidencia.</li>
        <li><strong>RAG</strong>: BGE-M3 local y ChromaDB con metadatos de página y sección.</li>
        <li><strong>Trazabilidad</strong>: cada fuente indica qué agente la citó.</li>
      </ul>
    </td>
  </tr>
</table>
"""

    data_model = f"""
<p class="kicker">Diapositiva 3 · Datos</p>
<h2>Modelo de datos</h2>
<table class="cols">
  <tr>
    <td class="left">
      <div class="figure"><img src="{erd}" alt="Modelo de datos de ComuniLab"></div>
    </td>
    <td class="right">
      <ul>
        <li><strong>4 tablas</strong>: <span class="mono">users</span>,
            <span class="mono">projects</span>,
            <span class="mono">form_responses</span>,
            <span class="mono">reports</span>.</li>
        <li><strong>JSONB</strong> para levantamientos e informes: el documento evoluciona sin migraciones por campo.</li>
        <li><strong>Aislamiento por usuario</strong> en cada consulta y borrado explícito de datos hijos.</li>
        <li><strong>PostgreSQL</strong> en producción; SQLite en memoria para las pruebas.</li>
      </ul>
      <div class="note">Un proyecto ajeno responde 404: no se revela su existencia.</div>
    </td>
  </tr>
</table>
"""

    delivery = f"""
<p class="kicker">Diapositiva 4 · Calidad y entrega</p>
<h2>Pruebas, CI y entrega</h2>
<table class="stats">
  <tr>
    <td><div class="stat-number">54</div><div class="stat-label">pruebas en verde</div></td>
    <td><div class="stat-number">32</div><div class="stat-label">backend · pytest</div></td>
    <td><div class="stat-number">22</div><div class="stat-label">frontend · node:test</div></td>
    <td><div class="stat-number">4</div><div class="stat-label">PRs fusionados</div></td>
  </tr>
</table>
<table class="stats">
  <tr>
    <td><div class="stat-number">12</div><div class="stat-label">issues creados</div></td>
    <td><div class="stat-number">8</div><div class="stat-label">issues cerrados</div></td>
    <td><div class="stat-number">2</div><div class="stat-label">hitos</div></td>
    <td><div class="stat-number">v1.0.0</div><div class="stat-label">release publicada</div></td>
  </tr>
</table>
<table class="timeline">
  <tr><td class="dot"><div class="dot-mark"></div></td>
      <td><strong>CI en cada push y PR</strong>: pytest, node:test y build de Vite. Dos jobs en paralelo.</td></tr>
  <tr><td class="dot"><div class="dot-mark"></div></td>
      <td><strong>Changelog</strong> con Keep a Changelog y Versionado Semántico.</td></tr>
  <tr><td class="dot"><div class="dot-mark"></div></td>
      <td><strong>Documentación</strong>: arquitectura, modelo de datos, pruebas, issues y PRs en Markdown y PDF.</td></tr>
  <tr><td class="dot"><div class="dot-mark"></div></td>
      <td><strong>Roadmap v1.1.0</strong>: ampliar corpus RAG, OAuth real, pruebas E2E y exportación PDF/DOCX.</td></tr>
</table>
<div class="note">Repositorio público: {REPO_URL} · Dossier completo en docs/pdf/ComuniLab-Dossier.pdf</div>
"""

    slides = [
        slide(cover, f"ComuniLab · v1.0.0 · {today}"),
        slide(architecture, "Arquitectura · docs/ARQUITECTURA.md"),
        slide(data_model, "Datos · docs/MODELO_DE_DATOS.md"),
        slide(delivery, "Calidad · docs/PRUEBAS.md · CHANGELOG.md"),
    ]

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>ComuniLab · Presentación</title>
<style>{CSS}</style>
</head>
<body>
{''.join(slides)}
</body>
</html>
"""


def main() -> None:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    BUILD_DIR.mkdir(parents=True, exist_ok=True)

    html_path = BUILD_DIR / "ComuniLab-Presentacion.html"
    html_path.write_text(build_html(), encoding="utf-8")

    target = PDF_DIR / "ComuniLab-Presentacion-4-Diapositivas.pdf"
    HTML(filename=str(html_path), base_url=str(DOCS)).write_pdf(str(target))
    print(f"  ✓ {target.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
