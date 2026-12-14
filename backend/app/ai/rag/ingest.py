"""Ingestión de documentos PDF a ChromaDB con metadatos de página y sección."""

import hashlib
import json
import re
from pathlib import Path

import chromadb
from chromadb.config import Settings

from app.ai.rag.embeddings import embed_texts

BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_DIR = Path(
    __import__("os").getenv("RAG_DOCUMENTS_DIR", str(BASE_DIR / "documents"))
)
CHROMA_DIR = Path(
    __import__("os").getenv(
        "CHROMA_DIR", str(BASE_DIR.parents[2] / "chroma_db")
    )
)
COLLECTION_NAME = "comunilab_evidence"
MAX_CHARS = 1200
OVERLAP_CHARS = 200

_NUMBERED_HEADING = re.compile(r"^(\d+(?:\.\d+)*)\.?\t+\s*([A-ZÁÉÍÓÚÑ].{2,140})$")
_LETTER_HEADING = re.compile(r"^([A-Z])\)\t+\s*(.{3,140})$")
_NAMED_HEADINGS = {
    "foreword",
    "contents",
    "list of abbreviations",
    "introduction",
}
_REPEATED_HEADER = re.compile(
    r"^(METHODOLOGICAL GUIDELINES FOR PREPARATION OF|"
    r"INTEGRATED LOCAL DEVELOPMENT PLANS)\s*$"
)
_QUESTION_WORDS = {
    "what",
    "which",
    "how",
    "is",
    "are",
    "does",
    "do",
    "will",
    "can",
    "should",
    "who",
    "why",
    "when",
    "where",
}


def _slug(value: str) -> str:
    value = re.sub(r"[^a-zA-Z0-9]+", "-", value).strip("-").lower()
    return value[:60] or "documento"


def _valid_heading_title(title: str) -> bool:
    title = title.strip()
    if not title or len(title) > 110:
        return False
    if title.endswith("?") or "?" in title:
        return False
    lower = title.lower()
    if "|" in title or "http" in lower:
        return False
    if re.search(r"\.(eu|org|com|net|gov|edu)\b", lower):
        return False
    first_word = re.split(r"\s+", title)[0].strip(".,;:").lower()
    return first_word not in _QUESTION_WORDS


def _clean_heading(line: str) -> str | None:
    line = line.strip()

    match = _NUMBERED_HEADING.match(line)
    if match and _valid_heading_title(match.group(2)):
        number = match.group(1)
        title = match.group(2).strip()
        # Los ítems de listas numeradas ("5. Time Bound...") no son secciones.
        if "." not in number and len(title) > 60:
            return None
        return f"{number}. {title}"

    match = _LETTER_HEADING.match(line)
    if match and _valid_heading_title(match.group(2)):
        return f"{match.group(1)}) {match.group(2).strip()}"

    plain = re.sub(r"\s+", " ", line)
    if plain.lower() in _NAMED_HEADINGS:
        return plain.title()

    if re.match(r"^Annex\s+\d+", plain, re.IGNORECASE):
        return plain

    return None


def _remove_repeated_lines(lines: list[str]) -> list[str]:
    cleaned = []
    for line in lines:
        stripped = line.strip()
        if not stripped:
            cleaned.append("")
            continue
        if _REPEATED_HEADER.match(stripped):
            continue
        if re.fullmatch(r"\d{1,3}", stripped):
            continue
        cleaned.append(line)
    return cleaned


def extract_segments(pdf_path: Path) -> list[dict]:
    """Extrae segmentos {page, section, text} conservando la página."""
    import pymupdf

    document = pymupdf.open(pdf_path)
    segments: list[dict] = []
    current_section = "Documento"

    for page_index in range(document.page_count):
        page_number = page_index + 1
        raw_text = document[page_index].get_text("text")
        if len(raw_text.strip()) < 80:
            continue

        lines = _remove_repeated_lines(raw_text.splitlines())
        body: list[str] = []

        def flush(section: str, chunk_lines: list[str]):
            text = "\n".join(chunk_lines).strip()
            if len(text) >= 80:
                segments.append(
                    {"page": page_number, "section": section, "text": text}
                )

        for line in lines:
            heading = _clean_heading(line)
            # Dentro de los anexos, los ítems numerados son ejemplos, no secciones.
            if (
                heading
                and current_section.lower().startswith("annex")
                and re.match(r"^\d+\.\s", heading)
            ):
                heading = None
            if heading:
                flush(current_section, body)
                body = [heading]
                current_section = heading
            else:
                body.append(line)

        flush(current_section, body)

    document.close()
    return segments


def chunk_text(
    text: str, max_chars: int = MAX_CHARS, overlap_chars: int = OVERLAP_CHARS
) -> list[str]:
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    if not text:
        return []

    words = text.split()
    chunks: list[str] = []
    start = 0

    while start < len(words):
        end = start
        length = 0
        while end < len(words):
            addition = len(words[end]) + 1
            if length + addition > max_chars and end > start:
                break
            length += addition
            end += 1

        chunks.append(" ".join(words[start:end]))
        if end >= len(words):
            break

        overlap_length = 0
        back = end - 1
        while back > start and overlap_length < overlap_chars:
            overlap_length += len(words[back]) + 1
            back -= 1
        start = max(back + 1, start + 1)

    return chunks


def build_chunks(documents_dir: Path = DOCUMENTS_DIR) -> list[dict]:
    chunks: list[dict] = []

    for pdf_path in sorted(documents_dir.glob("*.pdf")):
        document_name = pdf_path.name
        segments = extract_segments(pdf_path)

        for segment in segments:
            page = segment["page"]
            section = segment["section"]
            for chunk_index, text in enumerate(chunk_text(segment["text"])):
                chunk_id = (
                    f"{_slug(pdf_path.stem)}-p{page}-"
                    f"{_slug(section)}-{chunk_index}"
                )
                chunks.append(
                    {
                        "id": chunk_id,
                        "document": document_name,
                        "page": page,
                        "section": section,
                        "chunk_index": chunk_index,
                        "text": text,
                    }
                )

    return chunks


def _manifest_path() -> Path:
    return CHROMA_DIR / "manifest.json"


def _fingerprint(documents_dir: Path) -> dict:
    files = {}
    for pdf_path in sorted(documents_dir.glob("*.pdf")):
        digest = hashlib.sha256(pdf_path.read_bytes()).hexdigest()
        files[pdf_path.name] = digest
    return files


def get_client():
    CHROMA_DIR.mkdir(parents=True, exist_ok=True)
    return chromadb.PersistentClient(
        path=str(CHROMA_DIR),
        settings=Settings(anonymized_telemetry=False),
    )


def ensure_index(force: bool = False):
    """Crea/actualiza la colección si los documentos cambiaron."""
    client = get_client()
    fingerprint = _fingerprint(DOCUMENTS_DIR)
    manifest_file = _manifest_path()
    stored = {}
    if manifest_file.exists():
        try:
            stored = json.loads(manifest_file.read_text(encoding="utf-8"))
        except (ValueError, OSError):
            stored = {}

    if not fingerprint:
        raise RuntimeError("No hay documentos PDF en la carpeta de RAG.")

    up_to_date = (
        not force
        and stored == fingerprint
        and COLLECTION_NAME in [c.name for c in client.list_collections()]
    )

    if up_to_date:
        collection = client.get_collection(COLLECTION_NAME)
        if collection.count() > 0:
            return collection

    chunks = build_chunks(DOCUMENTS_DIR)
    if not chunks:
        raise RuntimeError("No se extrajo texto de los documentos PDF.")

    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.get_or_create_collection(
        COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
    )

    batch_size = 32
    for start in range(0, len(chunks), batch_size):
        batch = chunks[start:start + batch_size]
        texts = [item["text"] for item in batch]
        embeddings = embed_texts(texts)
        collection.add(
            ids=[item["id"] for item in batch],
            documents=texts,
            metadatas=[
                {
                    "document": item["document"],
                    "page": item["page"],
                    "section": item["section"],
                    "chunk_id": item["id"],
                    "chunk_index": item["chunk_index"],
                }
                for item in batch
            ],
            embeddings=embeddings.tolist(),
        )

    manifest_file.parent.mkdir(parents=True, exist_ok=True)
    manifest_file.write_text(
        json.dumps(fingerprint, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    return collection


def ingest(force: bool = False) -> dict:
    collection = ensure_index(force=force)
    return {"collection": COLLECTION_NAME, "chunks": collection.count()}
