
import re
import time

from rag_search import search_policy
from sql_tools import (
    get_leave_balance,
    get_payslip,
    count_employees
)


def route_question(question):
    start_time = time.time()
    text = question.lower()

    policy_keywords = [
        "policy", "rules", "guidelines",
        "professional behaviour", "safety",
        "security", "conduct"
    ]

    data_keywords = [
        "leave balance", "remaining leave",
        "payslip", "salary", "net salary",
        "how many employees", "employee count"
    ]

    has_policy = any(word in text for word in policy_keywords)
    has_data = any(word in text for word in data_keywords)

    if has_policy and has_data:
        route = "BOTH"
    elif has_data:
        route = "SQL"
    else:
        route = "RAG"

    answers = []
    sources = []

    if route in ["RAG", "BOTH"]:
        rag_result = search_policy(question)
        answers.append("Policy answer: " + rag_result["answer"])
        sources.extend(rag_result["sources"])

    if route in ["SQL", "BOTH"]:
        emp_match = re.search(
            r"\b(?:employee\s*)?(?:id\s*)?(\d+)\b",
            text
        )

        emp_id = int(emp_match.group(1)) if emp_match else None

        if "leave" in text and emp_id is not None:
            result = get_leave_balance(emp_id)
            answers.append("Leave data: " + str(result))
            sources.append("mock_postgres.db - leaves")

        elif "payslip" in text or "salary" in text:
            if emp_id is not None:
                result = get_payslip(emp_id, "December 2026")
                answers.append("Payslip data: " + str(result))
                sources.append("mock_postgres.db - payslips")
            else:
                answers.append("Please provide an employee ID for the payslip.")

        elif "employee" in text and "department" in text:
            department_match = re.search(
                r"\b(IT|HR|Finance|Sales)\b",
                question,
                re.IGNORECASE
            )

            if department_match:
                result = count_employees(department_match.group(1))
                answers.append("Employee count: " + str(result))
                sources.append("mock_postgres.db - employees")
            else:
                answers.append("Please specify a department.")

        else:
            answers.append("Please provide the employee ID or department.")

    elapsed = round(time.time() - start_time, 4)

    return {
        "question": question,
        "route": route,
        "answer": " | ".join(answers),
        "sources": list(dict.fromkeys(sources)),
        "time_seconds": elapsed
    }


if __name__ == "__main__":
    question = "What does the leave policy say?"
    print(route_question(question))
