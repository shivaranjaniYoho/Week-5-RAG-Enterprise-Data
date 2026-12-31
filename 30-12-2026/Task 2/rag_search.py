
import json
import os
import re

TASK1_OUTPUT = os.path.join("..", "Task 1", "output")


def search_policy(question):
    question_words = set(
        re.findall(r"\b[a-zA-Z]{3,}\b", question.lower())
    )

    question_lower = question.lower()
    results = []

    if not os.path.exists(TASK1_OUTPUT):
        return {
            "answer": "Policy documents were not found.",
            "sources": []
        }

    for filename in os.listdir(TASK1_OUTPUT):
        if not filename.endswith(".json"):
            continue

        file_path = os.path.join(TASK1_OUTPUT, filename)

        with open(file_path, "r", encoding="utf-8") as file:
            chunks = json.load(file)

        for chunk in chunks:
            content = chunk.get("text", "").strip()

            content_words = set(
                re.findall(r"\b[a-zA-Z]{3,}\b", content.lower())
            )

            score = len(
                question_words.intersection(content_words)
            )

            # Give extra priority to the matching policy document.
            if "leave" in question_lower and "leave_policy" in filename:
                score += 10

            if "hr" in question_lower and "hr_policy" in filename:
                score += 10

            if (
                "safety" in question_lower
                or "security" in question_lower
                or "workplace" in question_lower
            ) and "company_policy" in filename:
                score += 10

            if "professional behaviour" in question_lower and "hr_policy" in filename:
                score += 10

            if score > 0:
                results.append({
                    "content": content,
                    "source": filename,
                    "score": score
                })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    if not results:
        return {
            "answer": "I don't know based on the available policy documents.",
            "sources": []
        }

    # Select the best matching document.
    best_source = results[0]["source"]

    best_chunks = [
        item for item in results
        if item["source"] == best_source
    ]

    # Use the best matching chunk only.
    best_chunk = best_chunks[0]["content"]

    # Remove repeated sentences.
    sentences = []
    parts = re.split(r"(?<=[.!?])\s+", best_chunk)

    for part in parts:
        part = part.strip()

        if part and part not in sentences:
            sentences.append(part)

    answer = " ".join(sentences)

    return {
        "answer": answer,
        "sources": [best_source]
    }


if __name__ == "__main__":
    result = search_policy("What does the HR policy say?")
    print("Answer:", result["answer"])
    print("Sources:", result["sources"])
