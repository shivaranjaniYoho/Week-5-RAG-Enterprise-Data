# Task 2 - Mock SQL via Function Calling

## Objective
This project demonstrates how to route user questions to a RAG system, SQL tools, or both.

## Technologies Used
- Python
- SQLite (used as a mock PostgreSQL database)
- JSON
- CSV

## Features
1. Created a mock database with employees, leaves, and payslips tables.
2. Implemented three safe SQL functions:
   - get_leave_balance()
   - get_payslip()
   - count_employees()
3. Created a RAG search function to retrieve information from policy documents.
4. Implemented a router to select RAG, SQL, or BOTH based on the question.
5. Tested 8 questions: 3 policy, 3 data, and 2 mixed questions.
6. Recorded the selected route, answer, sources, and execution time in a CSV log.

## Test Results
- Policy questions: 3 routed to RAG.
- Employee data questions: 3 routed to SQL.
- Mixed questions: 2 routed to BOTH.
- All 8 questions executed successfully.

## Bonus
The application records routing details and execution time in `route_log.csv`.

## How to Run

```powershell
python database.py
python sql_tools.py
python rag_search.py
python router.py
python test_router.py
```

## Result
The application successfully retrieves policy information and employee data using the appropriate route. It also combines RAG and SQL results for mixed questions.