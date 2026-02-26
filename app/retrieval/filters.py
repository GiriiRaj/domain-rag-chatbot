# app/retrieval/filters.py

def filter_by_score(results, threshold: float = 0.3):
    """
    Filters FAISS results by similarity threshold.
    """
    filtered = []

    for doc, score in results:
        if score >= threshold:
            filtered.append((doc, score))

    return filtered