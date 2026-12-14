"""Normalización y ensamblado del informe final a partir de los agentes."""

import re
from datetime import datetime, timezone
from typing import Any

MAX_MONTH = 6
DEFAULT_DIAGNOSIS = "No se identificó un diagnóstico con la información del levantamiento."


def _pick(data: Any, *keys: str, default=None):
    if not isinstance(data, dict):
        return default
    lowered = {str(key).lower(): value for key, value in data.items()}
    for key in keys:
        for candidate in (key, key.lower()):
            if candidate in data and data[candidate] not in (None, ""):
                return data[candidate]
            if candidate.lower() in lowered and lowered[candidate.lower()] not in (None, ""):
                return lowered[candidate.lower()]
    return default


def _as_list(value: Any) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    if isinstance(value, tuple):
        return list(value)
    if isinstance(value, str):
        text = value.strip()
        if not text:
            return []
        return [part.strip() for part in text.splitlines() if part.strip()]
    if isinstance(value, dict):
        for key in ("items", "values", "list", "elements"):
            if key in value:
                return _as_list(value[key])
        return [f"{key}: {val}" for key, val in value.items() if val not in (None, "")]
    return [value]


def _as_string_list(value: Any) -> list[str]:
    result = []
    for item in _as_list(value):
        if isinstance(item, dict):
            item = _pick(item, "text", "description", "name", "label", "title", default="")
        text = str(item).strip()
        if text:
            result.append(text)
    return result


def _as_text(value: Any, fallback: str = "") -> str:
    if value is None:
        return fallback
    if isinstance(value, str):
        return value.strip() or fallback
    if isinstance(value, list):
        return "\n".join(_as_string_list(value)) or fallback
    if isinstance(value, dict):
        text = _pick(value, "text", "summary", "description", "content", default="")
        if text:
            return _as_text(text, fallback)
        return "\n".join(_as_string_list(value)) or fallback
    return str(value).strip() or fallback


def _as_month(value: Any, fallback: int) -> int:
    try:
        number = int(str(value).strip().split()[0])
    except (ValueError, IndexError, AttributeError):
        return fallback
    if 1 <= number <= MAX_MONTH:
        return number
    return fallback


def _evidence_ids(raw: Any, valid_ids: set[str]) -> list[str]:
    if raw is None:
        return []
    tokens: list[str] = []
    if isinstance(raw, (list, tuple, set)):
        for item in raw:
            tokens.extend(_evidence_ids(item, valid_ids))
    elif isinstance(raw, dict):
        for key in ("ids", "evidenceIds", "evidence_ids", "items", "value"):
            if key in raw:
                tokens.extend(_evidence_ids(raw[key], valid_ids))
    else:
        text = str(raw)
        for match in re.findall(r"E\s*\d+", text, re.IGNORECASE):
            tokens.append(match.replace(" ", "").upper())
        if not tokens and text.strip().isdigit():
            tokens.append(f"E{text.strip()}")

    seen = []
    for token in tokens:
        token = token.upper().replace(" ", "")
        if token in valid_ids and token not in seen:
            seen.append(token)
    return seen


def normalize_diagnosis(raw: Any) -> dict:
    if not isinstance(raw, dict):
        raw = {"summary": _as_text(raw)}
    return {
        "summary": _as_text(
            _pick(raw, "summary", "resumen", "mainProblem", "main_problem", "problema_principal"),
            "",
        ),
        "mainProblem": _as_text(
            _pick(raw, "mainProblem", "main_problem", "problema_principal", "problem"),
            "",
        ),
        "causes": _as_string_list(_pick(raw, "causes", "causas", "possibleCauses", "possible_causes")),
        "needs": _as_string_list(_pick(raw, "needs", "necesidades")),
        "resources": _as_string_list(_pick(raw, "resources", "recursos")),
        "limitations": _as_string_list(_pick(raw, "limitations", "limitaciones")),
        "evidenceIds": _as_list(
            _pick(raw, "evidenceIds", "evidence_ids", "evidence", "evidencia")
        ),
    }


def normalize_plan(raw: Any) -> dict:
    if not isinstance(raw, dict):
        raw = {}
    raw_activities = _as_list(
        _pick(raw, "activities", "actividades", "activitiesList", "plan_activities")
    )
    activities = []
    for index, item in enumerate(raw_activities):
        if not isinstance(item, dict):
            item = {"name": _as_text(item)}
        start = _as_month(
            _pick(item, "startMonth", "start_month", "mes_inicio", "start", "month_start"), 1
        )
        end = _as_month(
            _pick(item, "endMonth", "end_month", "mes_fin", "end", "month_end"), MAX_MONTH
        )
        if end < start:
            end = start
        activities.append(
            {
                "id": _as_text(_pick(item, "id"), f"act-{index + 1}"),
                "name": _as_text(
                    _pick(item, "name", "nombre", "title", "titulo", "activity"),
                    "Actividad por definir",
                ),
                "description": _as_text(
                    _pick(item, "description", "descripcion", "desc"),
                    "Descripción por completar con el equipo técnico.",
                ),
                "owner": _as_text(
                    _pick(item, "owner", "responsable", "responsible"),
                    "Por definir",
                ),
                "startMonth": start,
                "endMonth": end,
                "resources": _as_text(
                    _pick(item, "resources", "recursos"),
                    "Recursos por definir",
                ),
                "indicator": _as_text(
                    _pick(item, "indicator", "indicador"),
                    "Indicador por definir",
                ),
            }
        )

    raw_indicators = _as_list(
        _pick(raw, "indicators", "indicadores", "indicatorsList")
    )
    indicators = []
    for index, item in enumerate(raw_indicators):
        if not isinstance(item, dict):
            item = {"name": _as_text(item)}
        indicators.append(
            {
                "id": _as_text(_pick(item, "id"), f"ind-{index + 1}"),
                "name": _as_text(
                    _pick(item, "name", "nombre", "indicator", "indicador"),
                    "Indicador por definir",
                ),
                "target": _as_text(
                    _pick(item, "target", "meta", "goal"),
                    "Meta por definir",
                ),
                "baseline": _as_text(
                    _pick(item, "baseline", "linea_base", "lineaBase"),
                    "Línea base no disponible",
                ),
                "verification": _as_text(
                    _pick(
                        item,
                        "verification",
                        "medio_verificacion",
                        "medioVerificacion",
                        "means_of_verification",
                    ),
                    "Medio de verificación por definir",
                ),
            }
        )

    return {
        "generalObjective": _as_text(
            _pick(raw, "generalObjective", "general_objective", "objetivo_general", "objective"),
            "Objetivo general por definir a partir del diagnóstico.",
        ),
        "specificObjectives": _as_string_list(
            _pick(
                raw,
                "specificObjectives",
                "specific_objectives",
                "objetivos_especificos",
                "objectives",
            )
        ),
        "activities": activities,
        "indicators": indicators,
        "results": _as_string_list(
            _pick(raw, "results", "resultados", "expectedResults", "expected_results")
        ),
        "risks": _as_text(
            _pick(raw, "risks", "riesgos"),
            "Riesgos no identificados en el levantamiento.",
        ),
        "observations": _as_text(
            _pick(raw, "observations", "observaciones"),
            "Sin observaciones técnicas adicionales.",
        ),
        "evidenceIds": _as_list(
            _pick(raw, "evidenceIds", "evidence_ids", "evidence", "evidencia")
        ),
    }


def normalize_audit(raw: Any) -> dict:
    if not isinstance(raw, dict):
        raw = {"overall": _as_text(raw)}
    return {
        "strengths": _as_string_list(_pick(raw, "strengths", "fortalezas")),
        "issues": _as_string_list(
            _pick(raw, "issues", "problems", "problemas", "problemas_encontrados")
        ),
        "unconfirmedAssumptions": _as_string_list(
            _pick(
                raw,
                "unconfirmedAssumptions",
                "unconfirmed_assumptions",
                "supuestos_no_confirmados",
                "assumptions",
            )
        ),
        "recommendations": _as_string_list(
            _pick(raw, "recommendations", "recomendaciones")
        ),
        "overall": _as_text(
            _pick(raw, "overall", "resultado_general", "resultado", "conclusion"),
            "Auditoría no concluyente con la información disponible.",
        ),
        "evidenceIds": _as_list(
            _pick(raw, "evidenceIds", "evidence_ids", "evidence", "evidencia")
        ),
    }


def build_report(
    project_name: str,
    diagnosis_raw: Any,
    plan_raw: Any,
    audit_raw: Any,
    evidence: list[dict],
    warnings: list[str],
    model_name: str,
) -> dict:
    valid_ids = {item["id"] for item in evidence}
    diagnosis = normalize_diagnosis(diagnosis_raw)
    plan = normalize_plan(plan_raw)
    audit = normalize_audit(audit_raw)

    diagnosis_ids = _evidence_ids(diagnosis.pop("evidenceIds", []), valid_ids)
    plan_ids = _evidence_ids(plan.pop("evidenceIds", []), valid_ids)
    audit_ids = _evidence_ids(audit.pop("evidenceIds", []), valid_ids)

    cited_by: dict[str, list[str]] = {item["id"]: [] for item in evidence}
    for label, ids in (
        ("Diagnosticador", diagnosis_ids),
        ("Diseñador", plan_ids),
        ("Auditor", audit_ids),
    ):
        for item_id in ids:
            cited_by[item_id].append(label)

    sources = []
    for item in evidence:
        labels = cited_by.get(item["id"], [])
        sources.append(
            {
                "chunk_id": item.get("chunk_id", ""),
                "document": item.get("document", ""),
                "page": item.get("page", 0),
                "section": item.get("section", ""),
                "score": item.get("score", 0),
                "excerpt": (item.get("text", "") or "")[:500],
                "citedBy": labels,
                "cited": bool(labels),
            }
        )

    if not diagnosis["summary"]:
        diagnosis["summary"] = DEFAULT_DIAGNOSIS
        warnings.append("El Diagnosticador no devolvió un resumen; revise el levantamiento.")
    if not plan["activities"]:
        warnings.append("El Diseñador no devolvió actividades; el plan está incompleto.")
    if not audit["strengths"] and not audit["issues"] and not audit["recommendations"]:
        warnings.append("El Auditor no devolvió hallazgos; la auditoría está incompleta.")
    if not evidence:
        warnings.append("No se recuperó evidencia documental para este informe.")
    elif not any(source["cited"] for source in sources):
        warnings.append(
            "Los agentes no citaron evidencia explícita; las fuentes se listan como consultadas."
        )

    return {
        "version": 2,
        "source": "ai",
        "model": model_name,
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "title": project_name,
        "diagnosis": diagnosis["summary"],
        "diagnosisDetail": diagnosis,
        "generalObjective": plan["generalObjective"],
        "specificObjectives": plan["specificObjectives"],
        "activities": plan["activities"],
        "indicators": plan["indicators"],
        "results": plan["results"],
        "risks": plan["risks"],
        "observations": plan["observations"],
        "audit": audit,
        "sources": sources,
        "warnings": sorted(set(warnings)),
    }
