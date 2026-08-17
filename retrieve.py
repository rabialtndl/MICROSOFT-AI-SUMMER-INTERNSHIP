"""
retrieve.py
-----------
Week 3 - "Building the Retrieval Function"

Embeds the user's query, computes cosine similarity against all stored
chunk embeddings in SQLite, and returns the top-K most relevant chunks.

For small/medium datasets (up to a few thousand chunks), a brute-force
"load everything into memory and compare" approach is fine and fast with
numpy. At much larger scale you'd need a dedicated vector database.
"""

import numpy as np

from db import fetch_all_chunks
from foundry_client import embed_text


def cosine_similarity_matrix(query_vec: np.ndarray, matrix: np.ndarray) -> np.ndarray:
    """Vectorized cosine similarity between one query vector and a matrix of
    chunk vectors (rows). Much faster than a Python loop for large datasets."""
    query_norm = np.linalg.norm(query_vec)
    matrix_norms = np.linalg.norm(matrix, axis=1)
    denom = query_norm * matrix_norms
    denom[denom == 0] = 1e-10  # avoid division by zero
    return (matrix @ query_vec) / denom


def get_top_chunks(query: str, top_k: int = 3) -> list[dict]:
    """Returns the top_k chunks most relevant to the query (source, content, score)."""
    all_chunks = fetch_all_chunks()
    if not all_chunks:
        return []

    query_vec = np.array(embed_text(query))
    matrix = np.array([c["embedding"] for c in all_chunks])

    scores = cosine_similarity_matrix(query_vec, matrix)

    for chunk, score in zip(all_chunks, scores):
        chunk["score"] = float(score)

    all_chunks.sort(key=lambda c: c["score"], reverse=True)
    return all_chunks[:top_k]


if __name__ == "__main__":
    # Quick manual test: python retrieve.py "your question here"
    import sys

    test_query = " ".join(sys.argv[1:]) or "What is a subnet mask?"
    results = get_top_chunks(test_query)
    print(f"Query: {test_query}\n")
    for r in results:
        print(f"[{r['score']:.3f}] ({r['source']}) {r['content'][:120]}...")
