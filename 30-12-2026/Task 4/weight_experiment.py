
import csv
import re
from hybrid_search import hybrid_search

tests = [
    ("What does company policy say about workplace safety?", "company_policy.pdf", "workplace safety", None),
    ("Which HR rules describe professional behaviour?", "hr_policy.pdf", None, None),
    ("How can employees apply for annual leave?", "leave_policy.pdf", "annual leave", None),
    ("Find employee_id 1 in Chennai", "employees.csv", "employee_id: 1", "Chennai"),
    ("What is the leave status for employee_id 1?", "leave_records.csv", "employee_id: 1", None),
    ("Find the exact employee name Employee_1", "employees.csv", "Employee_1", None),
    ("Find policy code HR-204", None, "HR-204", None),
    ("Where can staff request time off?", "leave_policy.pdf", "annual leave", None),
    ("What rules should staff follow to keep the workplace secure?", "company_policy.pdf", "workplace safety", None),
    ("Find the record with leave_id 1", "leave_records.csv", "leave_id: 1", None)
]


def check_hit(results, source, keyword, extra):
    for result in results:
        text = result["text"]
        result_source = result["metadata"]["source"]

        if source is not None and result_source != source:
            continue

        if keyword and keyword not in text:
            continue

        if extra and extra not in text:
            continue

        if keyword == "employee_id: 1":
            if not re.search(r"employee_id:\s*1(?:,|$)", text):
                continue

        if keyword == "leave_id: 1":
            if not re.search(r"leave_id:\s*1(?:,|$)", text):
                continue

        return True

    return False


experiment_results = []

print("\nTesting weights from 0.0 to 1.0")

for step in range(11):
    weight = round(step / 10, 1)
    hits = 0

    for question, source, keyword, extra in tests:
        results = hybrid_search(question, k=3, weight=weight)

        if check_hit(results, source, keyword, extra):
            hits += 1

    hit_rate = hits / len(tests) * 100

    experiment_results.append({
        "Weight": weight,
        "BM25 weight": weight,
        "Vector weight": round(1 - weight, 1),
        "Hits": f"{hits}/10",
        "Hit rate": hit_rate
    })

    print(
        f"Weight: {weight:.1f} | "
        f"BM25: {weight:.1f} | "
        f"Vector: {1-weight:.1f} | "
        f"Hits: {hits}/10 | "
        f"Hit rate: {hit_rate:.0f}%"
    )

best = max(experiment_results, key=lambda row: row["Hit rate"])

print("\nBest weight:", best["Weight"])
print("Best hit rate:", best["Hit rate"], "%")

with open("weight_results.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=experiment_results[0].keys())
    writer.writeheader()
    writer.writerows(experiment_results)

print("\nResults saved to weight_results.csv")
