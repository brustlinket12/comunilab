"""CLI de RAG: python -m app.ai.rag ingest|search "consulta"."""

import json
import os
import sys

from app.ai.rag.ingest import ingest
from app.ai.rag.retriever import collection_count, retrieve_evidence


def _finish(code: int) -> None:
    """Evita el cuelgue al salir con torch en Python 3.15."""
    sys.stdout.flush()
    sys.stderr.flush()
    os._exit(code)


def main() -> int:
    command = sys.argv[1] if len(sys.argv) > 1 else "status"

    if command == "ingest":
        force = "--force" in sys.argv
        print(json.dumps(ingest(force=force), ensure_ascii=False))
        _finish(0)

    if command == "search":
        query = " ".join(sys.argv[2:]).strip()
        if not query:
            print('Uso: python -m app.ai.rag search "consulta"')
            _finish(1)
        results = retrieve_evidence(query, limit=5)
        print(json.dumps(results, ensure_ascii=False, indent=2))
        _finish(0)

    print(
        json.dumps(
            {
                "collection": "comunilab_evidence",
                "chunks": collection_count(),
            },
            ensure_ascii=False,
        )
    )
    _finish(0)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
