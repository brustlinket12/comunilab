"""Pruebas unitarias de la consulta de recuperación RAG."""

import sys

from app.ai.rag.retriever import build_retrieval_query


def test_consulta_incluye_respuestas_del_levantamiento():
    query = build_retrieval_query(
        {
            "population_total": {"value": "2450", "unknown": False},
            "community_orgs": ["junta_comunal", "comites_agua"],
            "priority": "Agua segura",
        }
    )

    assert "population_total: 2450" in query
    assert "junta_comunal, comites_agua" in query
    assert "priority: Agua segura" in query
    assert "local development planning methodology" in query


def test_consulta_omite_campos_marcados_como_desconocidos():
    query = build_retrieval_query(
        {
            "population_total": {"value": "", "unknown": True},
            "priority": "Salud",
        }
    )

    assert "population_total" not in query
    assert "priority: Salud" in query


def test_consulta_agrega_texto_extra():
    query = build_retrieval_query({"priority": "Agua"}, extra="enfoque de género")

    assert query.endswith(". enfoque de género")


def test_consulta_recorta_contextos_muy_largos():
    query = build_retrieval_query({"descripcion": "x" * 6000})

    # El contexto se recorta a 2500 caracteres contando la clave.
    assert 2400 < query.count("x") < 2500
    assert len(query) < 3000


def test_importar_la_consulta_no_carga_dependencias_pesadas():
    # El paquete usa imports perezosos: consultar la firma no debe cargar
    # torch ni chromadb, lo que mantiene la suite rápida.
    assert "torch" not in sys.modules
    assert "chromadb" not in sys.modules
