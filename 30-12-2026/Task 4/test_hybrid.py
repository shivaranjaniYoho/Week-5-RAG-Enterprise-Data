
import csv
from search_baselines import bm25_search, vector_search
from hybrid_search import hybrid_search

tests = [
    {
        "question": "What does company policy say about workplace safety?",
        "source": "company_policy.pdf",
        "keyword": "workplace safety"
    },
    {
        "question": "Which HR rules describe professional behaviour?",
        "source": "hr_policy.pdf",
        "keyword": None
    },
    {
        "question": "How can employees apply for annual leave?",
        "source": "leave_policy.pdf",
        "keyword": "annual leave"
    },
    {
        "question": "Find employee_id 1 in Chennai",
        "source": "employees.csv",
        "keyword": "employee_id: 1",
        "extra": "Chennai"
    },
    {
        "question": "What is the leave status for employee_id 1?",
        "source": "leave_records.csv",
        "keyword": "employee_id: 1"
    },
    {
        "question": "Find the exact employee name Employee_1",
        "source": "employees.csv",
        "keyword": "Employee_1"
    },
    {
        "question": "Find policy code HR-204",
        "source": None,
        "keyword": "HR-204"
    },
    {
        "question": "Where can staff request time off?",
        "source": "leave_policy.pdf",
        "keyword": "annual leave"
    },
    {
        "question": "What rules should staff follow to keep the workplace secure?",
        "source": "company_policy.pdf",
        "keyword": "workplace safety"
    },
    {
        "question": "Find the record with leave_id 1",
        "source": "leave_records.csv",
        "keyword": "leave_id: 1"
    }
]


def check_hit(search_results, test):
    for result in search_results:
        text = result["text"]
        source = result["metadata"]["source"]

        if test["source"] is not None and source != test["source"]:
            continue

        keyword = test["keyword"]

        if keyword and keyword not in text:
            continue

        if test.get("extra") and test["extra"] not in text:
            continue

        if keyword == "employee_id: 1":
            import re
            if not re.search(r"employee_id:\s*1(?:,|$)", text):
                continue

        if keyword == "leave_id: 1":
            import re
            if not re.search(r"leave_id:\s*1(?:,|$)", text):
                continue

        return True

    return False


rows = []

for test in tests:
    question = test["question"]

    bm25_results = bm25_search(question, 3)
    vector_results = vector_search(question, 3)
    hybrid_results = hybrid_search(question, 3, weight=0.5)

    bm25_hit = check_hit(bm25_results, test)
    vector_hit = check_hit(vector_results, test)
    hybrid_hit = check_hit(hybrid_results, test)

    row = {
        "Question": question,
        "BM25": "Y" if bm25_hit else "N",
        "Vector": "Y" if vector_hit else "N",
        "Hybrid": "Y" if hybrid_hit else "N"
    }

    rows.append(row)

    print("\nQuestion:", question)
    print("BM25:", row["BM25"])
    print("Vector:", row["Vector"])
    print("Hybrid:", row["Hybrid"])


with open("hybrid_comparison.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["Question", "BM25", "Vector", "Hybrid"]
    )
    writer.writeheader()
    writer.writerows(rows)


print("\nComparison completed!")
print("Results saved to hybrid_comparison.csv")
