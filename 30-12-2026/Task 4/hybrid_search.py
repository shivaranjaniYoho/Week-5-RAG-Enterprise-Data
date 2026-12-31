
from search_baselines import bm25_search, vector_search


def hybrid_search(query, k=3, weight=0.5):
    """
    Combine BM25 and Vector Search using weighted
    Reciprocal Rank Fusion.

    weight = 1.0 means BM25 only.
    weight = 0.0 means Vector Search only.
    weight = 0.5 means equal contribution.
    """

    if not 0 <= weight <= 1:
        raise ValueError("Weight must be between 0 and 1.")

    # Retrieve candidates from both search methods.
    bm25_results = bm25_search(query, 10)
    vector_results = vector_search(query, 10)

    combined = {}

    # Add BM25 rankings.
    for rank, result in enumerate(bm25_results, start=1):
        key = (result["metadata"]["source"], result["text"])

        if key not in combined:
            combined[key] = {
                "text": result["text"],
                "metadata": result["metadata"],
                "score": 0.0
            }

        combined[key]["score"] += weight / (60 + rank)

    # Add Vector Search rankings.
    for rank, result in enumerate(vector_results, start=1):
        key = (result["metadata"]["source"], result["text"])

        if key not in combined:
            combined[key] = {
                "text": result["text"],
                "metadata": result["metadata"],
                "score": 0.0
            }

        combined[key]["score"] += (1 - weight) / (60 + rank)

    # Sort by combined RRF score.
    ranked_results = sorted(
        combined.values(),
        key=lambda item: item["score"],
        reverse=True
    )

    return ranked_results[:k]


if __name__ == "__main__":
    question = "How can employees apply for annual leave?"

    print("Hybrid Search Results:")

    for result in hybrid_search(question, k=3, weight=0.5):
        print(
            result["metadata"]["source"],
            "-",
            result["text"][:150],
            "- Score:",
            round(result["score"], 5)
        )
