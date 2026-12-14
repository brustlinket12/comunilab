"""Recuperación de evidencia documental desde ChromaDB.

El módulo no importa torch, transformers ni chromadb al cargarse: esas
dependencias se resuelven dentro de las funciones que las necesitan.
"""


def _flatten(value) -> str:
    if value is None:
        return ""
    if isinstance(value, str):
        return value.strip()
    if isinstance(value, (int, float, bool)):
        return str(value)
    if isinstance(value, dict):
        if value.get("unknown"):
            return ""
        if "value" in value:
            return _flatten(value["value"])
        return " ".join(_flatten(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return ", ".join(_flatten(v) for v in value if _flatten(v))
    return str(value)


def build_retrieval_query(context: dict, extra: str = "") -> str:
    parts = []
    for key, value in (context or {}).items():
        text = _flatten(value)
        if text:
            parts.append(f"{key}: {text}")
    joined = " | ".join(parts)
    base = (
        "local development planning methodology diagnosis strategic goals "
        "objectives programmes measures activities projects indicators budget "
        "monitoring evaluation risks"
    )
    query = f"{base}. {joined[:2500]}"
    if extra:
        query = f"{query}. {extra}"
    return query


def retrieve_evidence(query: str, limit: int = 6) -> list[dict]:
    from app.ai.rag.embeddings import embed_texts
    from app.ai.rag.ingest import ensure_index

    collection = ensure_index()
    query_embedding = embed_texts([query])[0].tolist()
    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=max(1, limit),
        include=["documents", "metadatas", "distances"],
    )

    documents = (result.get("documents") or [[]])[0]
    metadatas = (result.get("metadatas") or [[]])[0]
    distances = (result.get("distances") or [[]])[0]

    evidence = []
    for index, text in enumerate(documents):
        metadata = metadatas[index] if index < len(metadatas) else {}
        distance = distances[index] if index < len(distances) else 1.0
        evidence.append(
            {
                "id": f"E{index + 1}",
                "chunk_id": metadata.get("chunk_id", ""),
                "document": metadata.get("document", "documento"),
                "page": metadata.get("page", 0),
                "section": metadata.get("section", "Sin sección"),
                "text": text,
                "score": round(1.0 - float(distance), 4),
            }
        )
    return evidence


def collection_count() -> int:
    from app.ai.rag.ingest import COLLECTION_NAME, get_client

    client = get_client()
    names = [c.name for c in client.list_collections()]
    if COLLECTION_NAME not in names:
        return 0
    return client.get_collection(COLLECTION_NAME).count()
