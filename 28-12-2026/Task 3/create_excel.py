import pandas as pd
import os

os.makedirs("documents", exist_ok=True)

employees = pd.DataFrame({
    "Employee": ["Arun", "Priya", "Kumar"],
    "Department": ["Sales", "HR", "IT"],
    "Salary": [30000, 35000, 40000],
    "Age": [25, 28, 30],
    "Location": ["Chennai", "Mumbai", "Bangalore"]
})

leaves = pd.DataFrame({
    "Employee": ["Arun", "Priya", "Kumar"],
    "Leave Type": ["Casual Leave", "Sick Leave", "Earned Leave"],
    "Days": [2, 3, 5],
    "Status": ["Approved", "Pending", "Approved"]
})

with pd.ExcelWriter("documents/employee_data.xlsx") as writer:
    employees.to_excel(writer, sheet_name="Employees", index=False)
    leaves.to_excel(writer, sheet_name="Leaves", index=False)

print("Excel document created successfully!")
