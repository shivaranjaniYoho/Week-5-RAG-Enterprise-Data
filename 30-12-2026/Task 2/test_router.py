
import csv
from router import route_question

test_questions = [
    "What does the leave policy say?",
    "What are the workplace safety guidelines?",
    "What rules should employees follow for professional behaviour?",

    "How many employees are in department IT?",
    "What is the leave balance for employee 1?",
    "Show the payslip for employee 1 for December 2026.",

    "What does the leave policy say and what is the leave balance for employee 1?",
    "What does the HR policy say and what is the salary for employee 1?"
]

results = []

for question in test_questions:
    result = route_question(question)

    print("\n" + "=" * 60)
    print("Question:", result["question"])
    print("Selected Route:", result["route"])
    print("Answer:", result["answer"])
    print("Sources:", result["sources"])
    print("Time:", result["time_seconds"], "seconds")

    results.append(result)

with open("route_log.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "question",
            "route",
            "answer",
            "sources",
            "time_seconds"
        ]
    )

    writer.writeheader()

    for result in results:
        row = result.copy()
        row["sources"] = ", ".join(result["sources"])
        writer.writerow(row)

print("\nAll 8 questions tested.")
print("Route log saved to route_log.csv")
