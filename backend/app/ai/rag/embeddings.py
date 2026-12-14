"""Embeddings locales con BGE-M3 (CLS pooling + normalización L2)."""

import os
import threading

import numpy as np
import torch
from transformers import AutoModel, AutoTokenizer

MODEL_NAME = os.getenv("BGE_M3_MODEL", "BAAI/bge-m3")
MAX_LENGTH = int(os.getenv("BGE_M3_MAX_LENGTH", "1024"))
BATCH_SIZE = int(os.getenv("BGE_M3_BATCH_SIZE", "4"))

_lock = threading.Lock()
_tokenizer = None
_model = None


def _load():
    global _tokenizer, _model

    with _lock:
        if _model is None:
            _tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
            _model = AutoModel.from_pretrained(MODEL_NAME)
            _model.eval()
            torch.set_num_threads(max(1, os.cpu_count() or 1))

    return _tokenizer, _model


def embed_texts(texts: list[str]) -> np.ndarray:
    """Devuelve una matriz (n, 1024) normalizada."""
    if not texts:
        return np.empty((0, 1024), dtype=np.float32)

    tokenizer, model = _load()
    vectors = []

    with torch.no_grad():
        for start in range(0, len(texts), BATCH_SIZE):
            batch = texts[start:start + BATCH_SIZE]
            encoded = tokenizer(
                batch,
                padding=True,
                truncation=True,
                max_length=MAX_LENGTH,
                return_tensors="pt",
            )
            output = model(**encoded)
            cls = output.last_hidden_state[:, 0]
            cls = torch.nn.functional.normalize(cls, p=2, dim=1)
            vectors.append(cls.cpu().numpy().astype(np.float32))

    return np.vstack(vectors)


def is_model_available() -> bool:
    try:
        _load()
        return True
    except Exception:
        return False
