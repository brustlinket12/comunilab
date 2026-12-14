#!/usr/bin/env python3
"""Genera los PDF de la documentación de ComuniLab con WeasyPrint.

Uso:
    python docs/build_pdf.py                  # todos los documentos y el dossier
    python docs/build_pdf.py --only Pruebas   # solo un documento
    python docs/build_pdf.py --no-dossier     # sin el dossier completo

Dependencias:
    pip install -r docs/requirements-docs.txt
"""

from __future__ import annotations

import argparse
import html
import re
import sys
from datetime import date
from pathlib import Path

try:
    import markdown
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

# (archivo fuente, nombre del PDF, etiqueta para el dossier)
DOCUMENTS = [
    ("ARQUITECTURA.md", "Arquitectura.pdf", "Arquitectura final"),
    ("MODELO_DE_DATOS.md", "Modelo-de-Datos.pdf", "Modelo de datos"),
    ("PRUEBAS.md", "Pruebas.pdf", "Pruebas automatizadas"),
    ("CHANGELOG.md", "Changelog.pdf", "Historial de cambios"),
    ("ISSUES.md", "Issues.pdf", "Issues del repositorio"),
    ("PRS_Y_COMMITS.md", "PRs-y-Commits.pdf", "Pull requests y commits"),
]

CSS = """
@page {
  size: A4;
  margin: 18mm 16mm 18mm 16mm;
  @bottom-center {
    content: "ComuniLab · " counter(page) " / " counter(pages);
    font-family: "DejaVu Sans", sans-serif;
    font-size: 8pt;
    color: #64748b;
  }
}
@page :first { @bottom-center { content: ""; } }
* { box-sizing: border-box; }
html { font-size: 10.4pt; }
body {
  font-family: "DejaVu Sans", Arial, sans-serif;
  line-height: 1.45;
  color: #1e293b;
  margin: 0;
}
h1 {
  font-size: 20pt;
  color: #0f172a;
  border-bottom: 3px solid #0f766e;
  padding-bottom: 6px;
  margin: 0 0 14px 0;
  break-after: avoid;
}
h2 {
  font-size: 14.5pt;
  color: #0f766e;
  margin: 20px 0 8px 0;
  border-bottom: 1px solid #cbd5e1;
  padding-bottom: 3px;
  break-after: avoid;
}
h3 { font-size: 12pt; color: #0f172a; margin: 14px 0 6px 0; break-after: avoid; }
h4 { font-size: 10.8pt; color: #334155; margin: 12px 0 4px 0; break-after: avoid; }
p { margin: 6px 0; text-align: left; }
ul, ol { margin: 6px 0 8px 0; padding-left: 22px; }
li { margin: 3px 0; }
a { color: #0369a1; text-decoration: none; }
code {
  font-family: "DejaVu Sans Mono", monospace;
  font-size: 8.7pt;
  background: #f1f5f9;
  padding: 1px 4px;
  border-radius: 3px;
}
pre {
  background: #0f172a;
  color: #e2e8f0;
  padding: 10px 12px;
  border-radius: 6px;
  font-size: 8.3pt;
  line-height: 1.35;
  white-space: pre-wrap;
  break-inside: avoid;
}
pre code { background: transparent; color: inherit; padding: 0; }
table {
  border-collapse: collapse;
  width: 100%;
  margin: 10px 0 14px 0;
  font-size: 9.1pt;
  break-inside: avoid;
}
th {
  background: #0f766e;
  color: #ffffff;
  text-align: left;
  padding: 6px 7px;
  border: 1px solid #0f766e;
}
td { padding: 5px 7px; border: 1px solid #cbd5e1; vertical-align: top; }
tr:nth-child(even) td { background: #f8fafc; }
img { max-width: 100%; height: auto; margin: 8px 0 4px 0; }
blockquote {
  border-left: 4px solid #0ea5e9;
  background: #f0f9ff;
  margin: 10px 0;
  padding: 7px 12px;
  color: #0c4a6e;
}
hr { border: 0; border-top: 1px solid #cbd5e1; margin: 18px 0; }
.section { break-before: page; }
.cover { break-after: page; padding-top: 22mm; }
.cover .kicker {
  font-size: 11pt;
  letter-spacing: 2px;
  text-transform: uppercase;
  color: #0f766e;
  font-weight: bold;
}
.cover h1 { font-size: 40pt; border: none; margin: 10px 0 6px 0; line-height: 1.05; }
.cover .subtitle { font-size: 15pt; color: #334155; margin: 0 0 30px 0; }
.cover .meta {
  font-size: 10.5pt;
  color: #475569;
  border-top: 1px solid #cbd5e1;
  border-bottom: 1px solid #cbd5e1;
  padding: 12px 0;
  margin: 26px 0;
}
.cover .meta p { margin: 3px 0; }
.cover .toc { font-size: 10.5pt; color: #334155; }
.cover .toc p { margin: 4px 0; }
.cover .toc strong { color: #0f172a; }
"""


def strip_details(text: str) -> str:
    """Quita bloques <details> para no incluir la fuente Mermaid en el PDF."""
    return re.sub(r"<details>.*?</details>", "", text, flags=re.DOTALL)


def resolve_source(source: str) -> Path:
    for base in (DOCS, ROOT):
        candidate = base / source
        if candidate.exists():
            return candidate
    return DOCS / source


def render_body(markdown_text: str) -> str:
    return markdown.markdown(
        strip_details(markdown_text),
        extensions=["extra", "tables", "fenced_code", "sane_lists"],
        output_format="html5",
    )


def wrap_html(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>
"""


def cover_html() -> str:
    sections = "".join(
        f"<p>{index}. <strong>{html.escape(label)}</strong></p>"
        for index, label in enumerate(
            [
                "Arquitectura final",
                "Modelo de datos",
                "Pruebas automatizadas y unitarias",
                "Historial de cambios",
                "Issues del repositorio",
                "Pull requests y commits",
            ],
            start=1,
        )
    )
    return f"""
<div class="cover">
  <div class="kicker">Documentación técnica</div>
  <h1>ComuniLab</h1>
  <div class="subtitle">Dossier de arquitectura, datos, pruebas y gestión del proyecto</div>
  <div class="meta">
    <p><strong>Versión:</strong> 1.0.0</p>
    <p><strong>Fecha:</strong> {date.today().strftime('%d/%m/%Y')}</p>
    <p><strong>Repositorio:</strong> {REPO_URL}</p>
    <p><strong>Licencia:</strong> MIT</p>
  </div>
  <div class="toc">
    <p><strong>Contenido</strong></p>
    {sections}
  </div>
</div>
"""


def write_pdf(html_path: Path, pdf_name: str) -> Path:
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    target = PDF_DIR / pdf_name
    HTML(filename=str(html_path), base_url=str(DOCS)).write_pdf(str(target))
    print(f"  ✓ {target.relative_to(ROOT)}")
    return target


def build_document(source: str, pdf_name: str) -> Path:
    md_path = resolve_source(source)
    if not md_path.exists():
        sys.exit(f"No existe {md_path.relative_to(ROOT)}")

    body = render_body(md_path.read_text(encoding="utf-8"))
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    html_path = BUILD_DIR / f"{md_path.stem}.html"
    html_path.write_text(wrap_html(pdf_name, body), encoding="utf-8")
    return write_pdf(html_path, pdf_name)


def build_dossier() -> Path:
    available = []
    for source, _, label in DOCUMENTS:
        md_path = resolve_source(source)
        if md_path.exists():
            available.append((label, render_body(md_path.read_text(encoding="utf-8"))))

    body = cover_html()
    for label, section in available:
        body += (
            f'<div class="section">'
            f'<p style="font-size:8.5pt;color:#0f766e;letter-spacing:1px;'
            f'text-transform:uppercase;margin-bottom:2px;">Sección · {html.escape(label)}</p>'
            f"{section}</div>"
        )

    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    html_path = BUILD_DIR / "ComuniLab-Dossier.html"
    html_path.write_text(wrap_html("ComuniLab · Dossier", body), encoding="utf-8")
    return write_pdf(html_path, "ComuniLab-Dossier.pdf")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--only",
        help="Genera solo el documento cuyo nombre de salida contiene este texto",
    )
    parser.add_argument(
        "--no-dossier",
        action="store_true",
        help="No genera el dossier completo",
    )
    args = parser.parse_args()

    PDF_DIR.mkdir(parents=True, exist_ok=True)
    print("Generando PDF de documentación…")

    built = 0
    for source, pdf_name, _ in DOCUMENTS:
        if args.only and args.only.lower() not in pdf_name.lower():
            continue
        if not resolve_source(source).exists():
            print(f"  · omitido {source} (todavía no existe)")
            continue
        build_document(source, pdf_name)
        built += 1

    if not args.no_dossier and not args.only:
        build_dossier()

    if built == 0:
        sys.exit("No se generó ningún PDF.")
    print(f"Listo: {PDF_DIR.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
