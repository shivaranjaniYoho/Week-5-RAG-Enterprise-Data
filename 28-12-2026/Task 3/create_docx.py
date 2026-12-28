from docx import Document
import os

os.makedirs("documents", exist_ok=True)

doc = Document()

doc.add_heading("Employee Information", level=1)
doc.add_paragraph("This document contains employee details.")

doc.add_heading("Employee Records", level=2)
doc.add_paragraph("The following table contains employee information.")

table = doc.add_table(rows=1, cols=3)
table.style = "Table Grid"

headers = ["Employee", "Department", "Salary"]
for i, heading in enumerate(headers):
    table.cell(0, i).text = heading

employees = [
    ["Arun", "Sales", "30000"],
    ["Priya", "HR", "35000"],
    ["Kumar", "IT", "40000"]
]

for employee in employees:
    cells = table.add_row().cells
    for i, value in enumerate(employee):
        cells[i].text = value

doc.add_heading("Leave Information", level=2)

leave_table = doc.add_table(rows=1, cols=3)
leave_table.style = "Table Grid"

headers = ["Employee", "Leave Type", "Days"]
for i, heading in enumerate(headers):
    leave_table.cell(0, i).text = heading

leaves = [
    ["Arun", "Casual Leave", "2"],
    ["Priya", "Sick Leave", "3"],
    ["Kumar", "Earned Leave", "5"]
]

for leave in leaves:
    cells = leave_table.add_row().cells
    for i, value in enumerate(leave):
        cells[i].text = value

doc.save("documents/employee_data.docx")

print("Word document created successfully!")
