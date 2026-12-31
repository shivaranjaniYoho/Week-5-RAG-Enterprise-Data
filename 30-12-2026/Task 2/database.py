
import sqlite3
import os

# Create database folder
os.makedirs("database", exist_ok=True)

# Connect to SQLite database
connection = sqlite3.connect("database/mock_postgres.db")

cursor = connection.cursor()

# Create employees table
cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    designation TEXT
)
""")

# Create leaves table
cursor.execute("""
CREATE TABLE IF NOT EXISTS leaves (
    leave_id INTEGER PRIMARY KEY,
    emp_id INTEGER,
    leave_type TEXT,
    total_days INTEGER,
    used_days INTEGER,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
)
""")

# Create payslips table
cursor.execute("""
CREATE TABLE IF NOT EXISTS payslips (
    payslip_id INTEGER PRIMARY KEY,
    emp_id INTEGER,
    month TEXT,
    basic_salary REAL,
    deductions REAL,
    net_salary REAL,
    FOREIGN KEY (emp_id) REFERENCES employees(emp_id)
)
""")

# Insert employee records
employees = [
    (1, "Rahul", "IT", "Developer"),
    (2, "Priya", "HR", "HR Executive"),
    (3, "Arun", "Finance", "Accountant"),
    (4, "Meena", "IT", "Tester"),
    (5, "Karthik", "Sales", "Sales Executive")
]

cursor.executemany("""
INSERT OR REPLACE INTO employees
VALUES (?, ?, ?, ?)
""", employees)

# Insert leave records
leaves = [
    (1, 1, "Annual Leave", 20, 5),
    (2, 2, "Annual Leave", 20, 8),
    (3, 3, "Annual Leave", 20, 10),
    (4, 4, "Annual Leave", 20, 4),
    (5, 5, "Annual Leave", 20, 12)
]

cursor.executemany("""
INSERT OR REPLACE INTO leaves
VALUES (?, ?, ?, ?, ?)
""", leaves)

# Insert payslip records
payslips = [
    (1, 1, "December 2026", 50000, 5000, 45000),
    (2, 2, "December 2026", 40000, 4000, 36000),
    (3, 3, "December 2026", 45000, 4500, 40500),
    (4, 4, "December 2026", 35000, 3000, 32000),
    (5, 5, "December 2026", 30000, 2500, 27500)
]

cursor.executemany("""
INSERT OR REPLACE INTO payslips
VALUES (?, ?, ?, ?, ?, ?)
""", payslips)

connection.commit()

print("Mock PostgreSQL database created successfully!")

# Display table counts
for table in ["employees", "leaves", "payslips"]:
    cursor.execute(f"SELECT COUNT(*) FROM {table}")
    print(table, ":", cursor.fetchone()[0], "records")

connection.close()
