"""Pruebas unitarias de la normalización del informe de los agentes."""

from app.ai.report import (
    build_report,
    normalize_audit,
    normalize_diagnosis,
    normalize_plan,
)

EVIDENCE = [
    {
        "id": "E1",
        "chunk_id": "guia.pdf-3-1",
        "document": "guia.pdf",
        "page": 3,
        "section": "Introducción",
        "text": "Contenido metodológico de referencia.",
        "score": 0.91,
    }
]


def test_normalize_diagnosis_acepta_claves_en_espanol():
    result = normalize_diagnosis(
        {
            "resumen": "Falta de acceso a agua segura",
            "problema_principal": "Red de agua deteriorada",
            "causas": ["Tuberías antiguas", "Mantenimiento insuficiente"],
            "necesidades": ["Filtros comunitarios"],
            "recursos": ["Comité de agua"],
            "limitaciones": ["Presupuesto"],
        }
    )

    assert result["summary"] == "Falta de acceso a agua segura"
    assert result["mainProblem"] == "Red de agua deteriorada"
    assert result["causes"] == ["Tuberías antiguas", "Mantenimiento insuficiente"]
    assert result["needs"] == ["Filtros comunitarios"]
    assert result["resources"] == ["Comité de agua"]
    assert result["limitations"] == ["Presupuesto"]


def test_normalize_plan_limita_meses_y_completa_campos():
    result = normalize_plan(
        {
            "objetivo_general": "Mejorar el acceso a agua segura",
            "activities": [
                {
                    "nombre": "Instalar filtros",
                    "startMonth": 9,
                    "endMonth": 1,
                    "responsable": "Comité",
                }
            ],
            "indicators": [{"nombre": "Familias con filtro", "meta": "80"}],
        }
    )

    assert result["generalObjective"] == "Mejorar el acceso a agua segura"
    assert result["activities"][0]["startMonth"] == 1
    assert result["activities"][0]["endMonth"] == 1
    assert result["activities"][0]["owner"] == "Comité"
    assert result["activities"][0]["description"].startswith("Descripción")
    assert result["indicators"][0]["target"] == "80"
    assert result["indicators"][0]["baseline"].startswith("Línea base")


def test_normalize_audit_acepta_texto_plano():
    result = normalize_audit("El plan es coherente, pero falta presupuesto.")

    assert result["overall"] == "El plan es coherente, pero falta presupuesto."
    assert result["strengths"] == []
    assert result["issues"] == []


def test_build_report_cruza_evidencia_citada_por_agente():
    report = build_report(
        project_name="Agua segura",
        diagnosis_raw={"summary": "Problema", "evidenceIds": ["E1"]},
        plan_raw={
            "generalObjective": "Objetivo",
            "activities": [{"name": "Actividad", "startMonth": 1, "endMonth": 2}],
            "evidenceIds": ["E 1", "E99"],
        },
        audit_raw={"overall": "Correcto", "evidenceIds": [1]},
        evidence=EVIDENCE,
        warnings=[],
        model_name="modelo-prueba",
    )

    assert report["version"] == 2
    assert report["source"] == "ai"
    assert report["title"] == "Agua segura"
    assert report["model"] == "modelo-prueba"
    assert report["generatedAt"]
    assert report["sources"][0]["cited"] is True
    assert report["sources"][0]["citedBy"] == [
        "Diagnosticador",
        "Diseñador",
        "Auditor",
    ]
    # E99 no existe en la evidencia recuperada y se descarta.
    assert report["sources"][0]["chunk_id"] == "guia.pdf-3-1"


def test_build_report_genera_advertencias_sin_datos():
    report = build_report(
        project_name="Proyecto vacío",
        diagnosis_raw={},
        plan_raw={},
        audit_raw={},
        evidence=[],
        warnings=[],
        model_name="modelo-prueba",
    )

    warnings = report["warnings"]
    assert report["diagnosis"].startswith("No se identificó")
    assert any("Diagnosticador" in warning for warning in warnings)
    assert any("actividades" in warning for warning in warnings)
    assert any("Auditor" in warning for warning in warnings)
    assert any("evidencia documental" in warning for warning in warnings)


def test_build_report_avisa_si_no_hay_evidencia_citada():
    report = build_report(
        project_name="Sin citas",
        diagnosis_raw={"summary": "Problema"},
        plan_raw={"activities": ["Actividad única"]},
        audit_raw={"strengths": ["Fortaleza"]},
        evidence=EVIDENCE,
        warnings=[],
        model_name="modelo-prueba",
    )

    assert report["sources"][0]["cited"] is False
    assert any("no citaron evidencia" in warning for warning in report["warnings"])


def test_build_report_deduplica_advertencias():
    duplicate = "No se pudo recuperar evidencia"
    report = build_report(
        project_name="Duplicadas",
        diagnosis_raw={"summary": "Problema"},
        plan_raw={"activities": ["Actividad"]},
        audit_raw={"overall": "Correcto"},
        evidence=[],
        warnings=[duplicate, duplicate, "otra"],
        model_name="modelo-prueba",
    )

    assert report["warnings"].count(duplicate) == 1


def test_evidencia_tiene_extracto_maximo_de_500_caracteres():
    evidence = [dict(EVIDENCE[0], text="x" * 900)]
    report = build_report(
        project_name="Extracto",
        diagnosis_raw={"summary": "Problema"},
        plan_raw={"activities": ["Actividad"]},
        audit_raw={"overall": "Correcto"},
        evidence=evidence,
        warnings=[],
        model_name="modelo-prueba",
    )

    assert len(report["sources"][0]["excerpt"]) == 500
