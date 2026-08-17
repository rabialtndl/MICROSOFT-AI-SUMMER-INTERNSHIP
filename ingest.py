"""
ingest.py
---------
Week 3 - "Data Ingestion & Retrieval Pipeline"

Reads .txt / .md files from sample_docs/, splits them into paragraph-level
chunks, computes an embedding for each chunk, and writes everything to the
SQLite database.

Usage:
    python ingest.py
"""

import os
import glob

from db import init_db, clear_documents, insert_chunk, count_chunks
from foundry_client import embed_texts

DOCS_DIR = os.path.join(os.path.dirname(__file__), "sample_docs")

# Maximum number of characters per chunk (splits very long paragraphs further)
MAX_CHUNK_CHARS = 800

# How many chunks to send to the embedding model in a single call. Large
# course PDFs can produce hundreds of chunks per file, so we sub-batch to
# keep each request small and show incremental progress.
EMBED_BATCH_SIZE = 32


def read_documents(docs_dir: str = DOCS_DIR) -> list[tuple[str, str]]:
    """Returns a list of (filename, full_text) pairs."""
    paths = sorted(glob.glob(os.path.join(docs_dir, "*.txt")) + glob.glob(os.path.join(docs_dir, "*.md")))
    docs = []
    for path in paths:
        with open(path, "r", encoding="utf-8") as f:
            docs.append((os.path.basename(path), f.read()))
    return docs


def split_into_chunks(text: str, max_chars: int = MAX_CHUNK_CHARS) -> list[str]:
    """First splits on blank lines into paragraphs, then further splits any
    paragraph longer than max_chars at word boundaries."""
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

    chunks = []
    for para in paragraphs:
        if len(para) <= max_chars:
            chunks.append(para)
        else:
            words = para.split()
            current = []
            current_len = 0
            for word in words:
                current.append(word)
                current_len += len(word) + 1
                if current_len >= max_chars:
                    chunks.append(" ".join(current))
                    current = []
                    current_len = 0
            if current:
                chunks.append(" ".join(current))
    return chunks


def embed_in_batches(chunks: list[str], batch_size: int = EMBED_BATCH_SIZE) -> list[list[float]]:
    """Embeds a (possibly long) list of chunks in smaller sub-batches, so a
    single large file doesn't send one huge request to the local model."""
    all_embeddings = []
    for i in range(0, len(chunks), batch_size):
        batch = chunks[i:i + batch_size]
        embeddings = embed_texts(batch)
        all_embeddings.extend(embeddings)
        done = min(i + batch_size, len(chunks))
        print(f"\r    embedding {done}/{len(chunks)} chunks...", end="", flush=True)
    print()
    return all_embeddings


def run_ingestion(docs_dir: str = DOCS_DIR, reset: bool = True) -> None:
    init_db()
    if reset:
        clear_documents()

    docs = read_documents(docs_dir)
    if not docs:
        print(f"WARNING: no .txt/.md files found in '{docs_dir}'.")
        return

    total_chunks = 0
    for filename, text in docs:
        chunks = split_into_chunks(text)
        if not chunks:
            continue

        print(f"  - {filename}: {len(chunks)} chunks to embed")
        embeddings = embed_in_batches(chunks)

        for chunk, embedding in zip(chunks, embeddings):
            insert_chunk(source=filename, content=chunk, embedding=embedding)
            total_chunks += 1

    print(f"\nTotal chunks written to the database: {total_chunks}")
    print(f"Total rows in the database: {count_chunks()}")


if __name__ == "__main__":
    print("Starting ingestion (scanning sample_docs/)...\n")
    run_ingestion()
