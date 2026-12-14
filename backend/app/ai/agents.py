"""Agentes de ComuniLab conectados a GroqCloud con evidencia RAG."""

import json
import os
import re
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq

from app.ai.state import ComuniLabState

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

MODEL_NAME = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
_llm = None


class ModelUnavailableError(RuntimeError):
    pass


class ModelResponseError(RuntimeError):
    pass


def get_llm():
    global _llm
    if _llm is None:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ModelUnavailableError(
                "Falta GROQ_API_KEY en el archivo .env del backend."
            )
        _llm = ChatGroq(
            model=MODEL_NAME,
            temperature=0.1,
            api_key=api_key,
            max_tokens=4096,
        )
    return _llm


def _content_to_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = []
        for part in content:
            if isinstance(part, dict):
                parts.append(str(part.get("text", "")))
            else:
                parts.append(str(part))
        return "".join(parts)
    return str(content)


def extract_json(text: str):
    text = (text or "").strip()
    if not text:
        raise ValueError("Respuesta vacía del modelo.")

    fenced = re.match(r"^```(?:json)?\s*(.*?)\s*```$", text, re.DOTALL)
    if fenced:
        text = fenced.group(1).strip()

    try:
        return json.loads(text)
    except ValueError:
        pass

    start = text.find("{")
    end = text.rfind("}")
    if start == -1 or end <= start:
        raise ValueError("La respuesta no contiene un objeto JSON.")
    return json.loads(text[start:end + 1])


def _invoke_json(system_prompt: str, payload: dict):
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=json.dumps(payload, ensure_ascii=False, indent=2)),
    ]

    last_error = None
    for attempt in range(2):
        try:
            response = get_llm().invoke(messages)
        except ModelUnavailableError:
            raise
        except Exception as exc:  # noqa: BLE001 - se reporta al endpoint
            raise ModelResponseError(
                f"Error al consultar GroqCloud: {str(exc)[:300]}"
            ) from exc

        content = _content_to_text(response.content)
        try:
            parsed = extract_json(content)
            if isinstance(parsed, dict):
                return parsed
            raise ValueError("El JSON devuelto no es un objeto.")
        except ValueError as exc:
            last_error = exc
            if attempt == 1:
                break
            messages.extend(
                [
                    AIMessage(content=content),
                    HumanMessage(
                        content=(
                            "Tu respuesta anterior no fue un objeto JSON válido. "
                            "Devuelve únicamente el objeto JSON solicitado, sin "
                            "texto adicional ni bloques de código."
                        )
                    ),
                ]
            )

    raise ModelResponseError(
        f"El modelo no devolvió JSON válido: {last_error}"
    )


def format_evidence(evidence: list[dict] | None) -> str:
    if not evidence:
        return "Sin evidencia documental recuperada."
    lines = []
    for item in evidence:
        lines.append(
            f"[{item['id']}] documento={item['document']} | "
            f"página={item['page']} | sección={item['section']}\n"
            f"{item['text']}"
        )
    return "\n\n".join(lines)


def _base_prompt(role: str, task: str, schema: str) -> str:
    return f"""
Eres el {role} de ComuniLab, sistema de diseño y auditoría de intervenciones comunitarias.

{task}

Reglas obligatorias:
- Responde en español.
- Devuelve EXCLUSIVAMENTE un objeto JSON válido, sin markdown ni texto extra.
- No inventes datos de la comunidad, recursos, presupuestos ni plazos que no aparezcan en el contexto o la evidencia.
- Los valores del levantamiento son códigos de opciones en español; interprétalos por su significado literal.
- Para afirmaciones metodológicas usa la evidencia documental disponible y cita sus identificadores en evidenceIds.
- Si no hay evidencia para una afirmación, dilo explícitamente; no la presentes como comprobada.
- Si falta información, usa textos como "No identificado en el levantamiento" o "Por definir".

Esquema JSON de salida:
{schema}
"""


DIAGNOSIS_SCHEMA = """{
  "summary": "string",
  "mainProblem": "string",
  "causes": ["string"],
  "needs": ["string"],
  "resources": ["string"],
  "limitations": ["string"],
  "evidenceIds": ["E1"]
}"""

PLAN_SCHEMA = """{
  "generalObjective": "string",
  "specificObjectives": ["string"],
  "activities": [
    {
      "name": "string",
      "description": "string",
      "owner": "string",
      "startMonth": 1,
      "endMonth": 6,
      "resources": "string",
      "indicator": "string"
    }
  ],
  "indicators": [
    {
      "name": "string",
      "target": "string",
      "baseline": "string",
      "verification": "string"
    }
  ],
  "results": ["string"],
  "risks": "string",
  "observations": "string",
  "evidenceIds": ["E1"]
}"""

AUDIT_SCHEMA = """{
  "strengths": ["string"],
  "issues": ["string"],
  "unconfirmedAssumptions": ["string"],
  "recommendations": ["string"],
  "overall": "string",
  "evidenceIds": ["E1"]
}"""


# Agente 1: Diagnosticador
def diagnosticar(state: ComuniLabState):
    prompt = _base_prompt(
        "Diagnosticador",
        (
            "Analiza el problema comunitario a partir del levantamiento y la evidencia. "
            "Identifica problema principal, posibles causas, necesidades, recursos "
            "disponibles y limitaciones."
        ),
        DIAGNOSIS_SCHEMA,
    )
    payload = {
        "levantamiento": state["context"],
        "evidencia_documental": format_evidence(state.get("evidence")),
    }
    return {"diagnosis": _invoke_json(prompt, payload)}


# Agente 2: Diseñador
def diseñar(state: ComuniLabState):
    prompt = _base_prompt(
        "Diseñador",
        (
            "Diseña un plan de intervención comunitaria usando el levantamiento, el "
            "diagnóstico y la evidencia. Incluye objetivo general, objetivos específicos, "
            "actividades con responsables, plazos (mes 1 a 6), recursos e indicadores, "
            "resultados esperados, riesgos y observaciones. Respeta los recursos y el "
            "presupuesto disponibles; no inventes montos ni recursos confirmados."
        ),
        PLAN_SCHEMA,
    )
    payload = {
        "levantamiento": state["context"],
        "diagnostico": state.get("diagnosis", {}),
        "evidencia_documental": format_evidence(state.get("evidence")),
    }
    return {"action_plan": _invoke_json(prompt, payload)}


# Agente 3: Auditor crítico
def auditar(state: ComuniLabState):
    prompt = _base_prompt(
        "Auditor Crítico",
        (
            "Evalúa la calidad del plan de intervención: coherencia problema-actividades, "
            "viabilidad presupuestaria, disponibilidad de recursos y responsables, "
            "coherencia de plazos, calidad de indicadores y datos o metas sin respaldo. "
            "Identifica fortalezas, problemas, supuestos no confirmados, recomendaciones "
            "y resultado general. No consideres los datos sugeridos como hechos confirmados."
        ),
        AUDIT_SCHEMA,
    )
    payload = {
        "levantamiento": state["context"],
        "diagnostico": state.get("diagnosis", {}),
        "plan": state.get("action_plan", {}),
        "evidencia_documental": format_evidence(state.get("evidence")),
    }
    return {"audit": _invoke_json(prompt, payload)}
