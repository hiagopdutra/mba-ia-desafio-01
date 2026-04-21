from src.utils import get_vector_store


def search(query: str, k: int = 10) -> list[str]:
    store = get_vector_store()
    results = store.similarity_search_with_score(query, k=k)
    return [doc.page_content for doc, _score in results]


if __name__ == "__main__":
    import sys
    query = " ".join(sys.argv[1:]) or "O que é Bitcoin?"
    chunks = search(query)
    print(f"\nTop {len(chunks)} results for: '{query}'\n")
    for i, chunk in enumerate(chunks, 1):
        print(f"--- Result {i} ---")
        print(chunk)
        print()
