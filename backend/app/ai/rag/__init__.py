"""Sistema RAG de ComuniLab: ingesta PDF, BGE-M3 y ChromaDB.

Las dependencias pesadas (ChromaDB, PyMuPDF, torch y transformers) se cargan
de forma perezosa. Importar este paquete para usar ``build_retrieval_query``
no descarga modelos ni abre el índice vectorial.
"""

from typing import Any, Callable

__all__ = [
    "build_retrieval_query",
    "collection_count",
    "ingest",
    "retrieve_evidence",
]

_LAZY_EXPORTS: dict[str, tuple[str, str]] = {
    "build_retrieval_query": ("app.ai.rag.retriever", "build_retrieval_query"),
    "collection_count": ("app.ai.rag.retriever", "collection_count"),
    "retrieve_evidence": ("app.ai.rag.retriever", "retrieve_evidence"),
    "ingest": ("app.ai.rag.ingest", "ingest"),
}


def __getattr__(name: str) -> Callable[..., Any]:
    try:
        module_name, attribute = _LAZY_EXPORTS[name]
    except KeyError as exc:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}") from exc

    from importlib import import_module

    value = getattr(import_module(module_name), attribute)
    globals()[name] = value
    return value
