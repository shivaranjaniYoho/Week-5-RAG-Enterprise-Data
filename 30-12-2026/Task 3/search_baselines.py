
import json
import os
import re
import numpy as np

from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer


# Load all chunks from Task 1
DATA_FOLDER = os.path.join("..", "Task 1", "output")

documents = []

for filename in os.listdir(DATA_FOLDER):
    if filename.endswith(".json"):
        file_path = os.path.join(DATA_FOLDER, filename)

        with open(file_path, "r", encoding="utf-8") as file:
            chunks = json.load(file)

        for chunk in chunks:
            documents.append({
                "text": chunk["text"],
                "metadata": chunk["metadata"]
            })

print("Total chunks loaded:", len(documents))


# Tokenize text for BM25
def tokenize(text):
    return re.findall(r"\b[a-zA-Z0-9_-]+\b", text.lower())


# Build BM25 index
tokenized_documents = [
    tokenize(doc["text"]) for doc in documents
]

bm25_index = BM25Okapi(tokenized_documents)

print("BM25 index created successfully!")


# Build Vector index using a local embedding model
print("Loading sentence transformer model...")

model = SentenceTransformer("all-MiniLM-L6-v2")

document_texts = [
    doc["text"] for doc in documents
]

document_vectors = model.encode(
    document_texts,
    convert_to_numpy=True,
    normalize_embeddings=True,
    show_progress_bar=True
)

print("Vector index created successfully!")


# BM25 search function
def bm25_search(query, k=3):
    query_tokens = tokenize(query)

    scores = bm25_index.get_scores(query_tokens)

    top_indices = np.argsort(scores)[::-1][:k]

    results = []

    for index in top_indices:
        results.append({
            "text": documents[index]["text"],
            "metadata": documents[index]["metadata"],
            "score": float(scores[index])
        })

    return results


# Vector search function
def vector_search(query, k=3):
    query_vector = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )[0]

    scores = np.dot(document_vectors, query_vector)

    top_indices = np.argsort(scores)[::-1][:k]

    results = []

    for index in top_indices:
        results.append({
            "text": documents[index]["text"],
            "metadata": documents[index]["metadata"],
            "score": float(scores[index])
        })

    return results


# Basic test
if __name__ == "__main__":
    question = "What is the annual leave policy?"

    print("\nBM25 Search Results:")
    for result in bm25_search(question, 3):
        print(result["metadata"]["source"], "-", result["text"][:150])

    print("\nVector Search Results:")
    for result in vector_search(question, 3):
        print(result["metadata"]["source"], "-", result["text"][:150])
