"""
foundry_client.py
------------------
Single central place to connect to Foundry Local.

IMPORTANT (as of the GA / July 2026 release): Foundry Local's official
package/module name is 'foundry_local_sdk' (not the old experimental
'foundry_local' module). This file uses the current official API:

    from foundry_local_sdk import Configuration, FoundryLocalManager
    manager.catalog.get_model(alias) -> model.download() -> model.load()
    model.get_embedding_client() / model.get_chat_client()

References:
    https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current
    https://pypi.org/project/foundry-local-sdk/
    https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-generate-embeddings

Models used (as suggested in the plan):
    - Embedding model : qwen3-embedding-0.6b
    - Chat/LLM model  : phi-3.5-mini

Note: This file assumes the Foundry Local runtime is installed on your own
machine (Windows/macOS). It cannot run in a sandboxed environment.
"""

from foundry_local_sdk import Configuration, FoundryLocalManager

EMBEDDING_ALIAS = "qwen3-embedding-0.6b"
CHAT_ALIAS = "phi-3.5-mini"

_manager = None
_models = {}  # alias -> loaded model handle
_embedding_client = None
_chat_client = None


def _get_manager() -> FoundryLocalManager:
    global _manager
    if _manager is None:
        config = Configuration(app_name="local_rag_summer_school")
        FoundryLocalManager.initialize(config)
        _manager = FoundryLocalManager.instance
    return _manager


def _get_loaded_model(alias: str):
    """Fetches the model from the catalog, downloads it if needed, and loads
    it into memory (idempotent)."""
    if alias not in _models:
        manager = _get_manager()
        model = manager.catalog.get_model(alias)
        print(f"Preparing model '{alias}' (first run may take a while to download)...")
        model.download(
            lambda progress: print(f"\r  Downloading: {progress:.1f}%", end="", flush=True)
        )
        print()
        model.load()
        print(f"Model '{alias}' loaded.")
        _models[alias] = model
    return _models[alias]


def _get_embedding_client():
    global _embedding_client
    if _embedding_client is None:
        model = _get_loaded_model(EMBEDDING_ALIAS)
        _embedding_client = model.get_embedding_client()
    return _embedding_client


def _get_chat_client():
    global _chat_client
    if _chat_client is None:
        model = _get_loaded_model(CHAT_ALIAS)
        _chat_client = model.get_chat_client()
    return _chat_client


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Returns embedding vectors for a list of texts (batch)."""
    client = _get_embedding_client()
    response = client.generate_embeddings(texts)
    return [item.embedding for item in response.data]


def embed_text(text: str) -> list[float]:
    client = _get_embedding_client()
    response = client.generate_embedding(text)
    return response.data[0].embedding


def chat_completion(system_prompt: str, user_prompt: str, temperature: float = 0.2) -> str:
    """Asks the local chat model (via Foundry Local) a single-turn question."""
    client = _get_chat_client()
    client.settings.temperature = temperature
    response = client.complete_chat(
        [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]
    )
    return response.choices[0].message.content
