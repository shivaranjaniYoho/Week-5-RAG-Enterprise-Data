
import os
import pandas as pd
import pymupdf as fitz

os.makedirs("documents", exist_ok=True)

# Create 3 PDF policy documents
policies = {
    "hr_policy.pdf": "HR Policy\n\nEmployees must follow company rules and maintain professional behaviour. " * 350,
    "leave_policy.pdf": "Leave Policy\n\nEmployees can apply for annual leave through the HR department. " * 350,
    "company_policy.pdf": "Company Policy\n\nAll employees must follow workplace safety and security guidelines. " * 350
}

for filename, content in policies.items():
    pdf = fitz.open()
    page = pdf.new_page()

    # Add enough text across multiple pages
    words = content.split()
    page_size = 350
    for start in range(0, len(words), page_size):
        if start > 0:
            page = pdf.new_page()

        page.insert_textbox(
            fitz.Rect(50, 50, 550, 780),
            " ".join(words[start:start + page_size]),
            fontsize=11
        )

    pdf.save(os.path.join("documents", filename))
    pdf.close()

# Create employees CSV with 210 rows
employees = []

for i in range(1, 211):
    employees.append({
        "employee_id": i,
        "name": f"Employee_{i}",
        "department": ["HR", "IT", "Finance", "Sales"][i % 4],
        "role": "Employee",
        "location": "Chennai"
    })

pd.DataFrame(employees).to_csv(
    "documents/employees.csv", index=False
)

# Create leave records CSV with 210 rows
leave_records = []

for i in range(1, 211):
    leave_records.append({
        "leave_id": i,
        "employee_id": i,
        "leave_type": "Annual Leave",
        "days": i % 5 + 1,
        "status": ["Approved", "Pending", "Rejected"][i % 3]
    })

pd.DataFrame(leave_records).to_csv(
    "documents/leave_records.csv", index=False
)

print("Sample documents created successfully!")
print("PDF files: 3")
print("CSV files: 2")
print("CSV rows: 210 per file")
