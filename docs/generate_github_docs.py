#!/usr/bin/env python3
"""Genera docs/ISSUES.md y docs/PRS_Y_COMMITS.md desde la API de GitHub.

Uso:
    GH_TOKEN=github_pat_xxx python docs/generate_github_docs.py

El token solo se lee del entorno y nunca se escribe en los documentos.
"""

from __future__ import annotations

import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REPO = os.getenv("GITHUB_REPO", "brustlinket12/comunilab")
TOKEN = os.getenv("GH_TOKEN") or os.getenv("GITHUB_TOKEN")


def api(path: str) -> object:
    request = Request(
        f"https://api.github.com/repos/{REPO}{path}",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {TOKEN}",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "comunilab-docs",
        },
    )
    with urlopen(request, timeout=30) as response:
        return json.loads(response.read().decode("utf-8"))


def clean(text: str | None) -> str:
    """Quita HTML de detalles que el generador de PDF elimina."""
    if not text:
        return "_Sin descripción._"
    return re.sub(r"<details>.*?</details>", "", text, flags=re.DOTALL).strip()


def fmt_date(value: str | None) -> str:
    if not value:
        return "—"
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    return parsed.strftime("%d/%m/%Y %H:%M UTC")


def labels_of(item: dict) -> list[str]:
    return [label["name"] for label in item.get("labels", [])]


def commit_type(message: str) -> str:
    match = re.match(r"^([a-z]+)(\([^)]+\))?:", message)
    return match.group(1) if match else "otros"


def generate_issues() -> str:
    issues = [item for item in api("/issues?state=all&per_page=100") if "pull_request" not in item]
    issues.sort(key=lambda item: item["number"])

    open_count = sum(1 for item in issues if item["state"] == "open")
    closed_count = len(issues) - open_count

    lines = [
        "# Issues del repositorio",
        "",
        f"**Repositorio:** [{REPO}](https://github.com/{REPO})  ",
        f"**Generado:** {datetime.now(timezone.utc).strftime('%d/%m/%Y %H:%M UTC')}  ",
        f"**Resumen:** {len(issues)} issues · {open_count} abiertas · {closed_count} cerradas",
        "",
        "Este catálogo se genera automáticamente desde la API de GitHub con "
        "`docs/generate_github_docs.py`. Cada issue enlaza a su conversación y "
        "al pull request que la resolvió.",
        "",
        "## Índice",
        "",
        "| # | Estado | Título | Etiquetas | Hito |",
        "| --- | --- | --- | --- | --- |",
    ]

    for item in issues:
        state = "🟢 Abierta" if item["state"] == "open" else "✅ Cerrada"
        labels = ", ".join(labels_of(item)) or "—"
        milestone = item.get("milestone", {}).get("title", "—") if item.get("milestone") else "—"
        title = item["title"].replace("|", "\\|")
        lines.append(
            f"| [#{item['number']}]({item['html_url']}) | {state} | {title} | {labels} | {milestone} |"
        )

    lines.extend(["", "## Detalle", ""])

    for item in issues:
        state = "Abierta" if item["state"] == "open" else "Cerrada"
        labels = ", ".join(f"`{label}`" for label in labels_of(item)) or "sin etiquetas"
        milestone = item.get("milestone", {}).get("title") if item.get("milestone") else None
        meta = f"**Estado:** {state} · **Etiquetas:** {labels}"
        if milestone:
            meta += f" · **Hito:** {milestone}"
        lines.extend(
            [
                f"### #{item['number']} · {item['title']}",
                "",
                meta,
                "",
                f"**Creada:** {fmt_date(item.get('created_at'))} · "
                f"**Cerrada:** {fmt_date(item.get('closed_at'))}",
                "",
                clean(item.get("body")),
                "",
                f"[Ver conversación en GitHub]({item['html_url']})",
                "",
                "---",
                "",
            ]
        )

    return "\n".join(lines)


def generate_prs() -> str:
    pulls = api("/pulls?state=all&per_page=100&sort=created&direction=asc")
    pulls.sort(key=lambda item: item["number"])
    merged = sum(1 for item in pulls if item.get("merged_at"))

    lines = [
        "# Pull requests y commits",
        "",
        f"**Repositorio:** [{REPO}](https://github.com/{REPO})  ",
        f"**Generado:** {datetime.now(timezone.utc).strftime('%d/%m/%Y %H:%M UTC')}  ",
        f"**Resumen:** {len(pulls)} pull requests · {merged} fusionados",
        "",
        "## Pull requests",
        "",
        "| # | Estado | Título | Rama | Fusionado |",
        "| --- | --- | --- | --- | --- |",
    ]

    for pull in pulls:
        if pull.get("merged_at"):
            state = "✅ Fusionado"
        elif pull["state"] == "open":
            state = "🟢 Abierto"
        else:
            state = "⚪ Cerrado"
        title = pull["title"].replace("|", "\\|")
        branch = pull["head"]["ref"]
        lines.append(
            f"| [#{pull['number']}]({pull['html_url']}) | {state} | {title} | `{branch}` | "
            f"{fmt_date(pull.get('merged_at'))} |"
        )

    lines.extend(["", "## Detalle de los pull requests", ""])

    for pull in pulls:
        state = "fusión" if pull.get("merged_at") else pull["state"]
        lines.extend(
            [
                f"### PR #{pull['number']} · {pull['title']}",
                "",
                f"**Estado:** {state} · **Rama:** `{pull['head']['ref']}` → "
                f"`{pull['base']['ref']}` · **Autor:** @{pull['user']['login']}",
                "",
                clean(pull.get("body")),
                "",
                f"[Ver pull request]({pull['html_url']})",
                "",
                "---",
                "",
            ]
        )

    commits = api("/commits?per_page=100")
    commits.reverse()
    lines.extend(
        [
            "## Historial de commits",
            "",
            f"**Total en la rama principal:** {len(commits)}",
            "",
            "| Commit | Tipo | Mensaje | Autor | Fecha |",
            "| --- | --- | --- | --- | --- |",
        ]
    )

    for commit in commits:
        message = commit["commit"]["message"].splitlines()[0]
        author = commit.get("author") or {}
        login = f"@{author['login']}" if author.get("login") else commit["commit"]["author"]["name"]
        sha = commit["sha"][:7]
        safe_message = message.replace("|", "\\|")
        lines.append(
            f"| [`{sha}`]({commit['html_url']}) | `{commit_type(message)}` | "
            f"{safe_message} | {login} | "
            f"{fmt_date(commit['commit']['author']['date'])} |"
        )

    lines.extend(
        [
            "",
            "### Convención de commits",
            "",
            "El repositorio usa [Conventional Commits](https://www.conventionalcommits.org/es/):",
            "",
            "| Tipo | Uso |",
            "| --- | --- |",
            "| `feat` | Nueva funcionalidad |",
            "| `fix` | Corrección de errores |",
            "| `docs` | Documentación |",
            "| `test` | Pruebas |",
            "| `ci` | Integración continua |",
            "| `refactor` | Cambio interno sin alterar comportamiento |",
            "| `chore` | Mantenimiento y configuración |",
            "",
        ]
    )

    return "\n".join(lines)


def main() -> None:
    if not TOKEN:
        sys.exit("Define GH_TOKEN o GITHUB_TOKEN para consultar la API de GitHub.")

    try:
        issues_md = generate_issues()
        prs_md = generate_prs()
    except HTTPError as error:
        sys.exit(f"La API de GitHub respondió {error.code}: {error.reason}")

    (DOCS / "ISSUES.md").write_text(issues_md, encoding="utf-8")
    (DOCS / "PRS_Y_COMMITS.md").write_text(prs_md, encoding="utf-8")
    print("  ✓ docs/ISSUES.md")
    print("  ✓ docs/PRS_Y_COMMITS.md")


if __name__ == "__main__":
    main()
