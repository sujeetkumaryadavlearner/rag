"""Retrieval logic (placeholder)."""


def retrieve(query: str, top_k: int = 5):
    return [{"id": i, "text": f"doc snippet {i}"} for i in range(top_k)]
