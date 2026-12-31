
import sqlite3

DATABASE_PATH = "database/mock_postgres.db"


# Tool 1: Get employee leave balance
def get_leave_balance(emp_id):

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT total_days, used_days
        FROM leaves
        WHERE emp_id = ?
    """, (emp_id,))

    result = cursor.fetchone()
    connection.close()

    if result is None:
        return "Employee leave record not found."

    total_days, used_days = result
    remaining = total_days - used_days

    return {
        "employee_id": emp_id,
        "total_leave": total_days,
        "used_leave": used_days,
        "remaining_leave": remaining
    }


# Tool 2: Get employee payslip
def get_payslip(emp_id, month):

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT month, basic_salary, deductions, net_salary
        FROM payslips
        WHERE emp_id = ? AND month = ?
    """, (emp_id, month))

    result = cursor.fetchone()
    connection.close()

    if result is None:
        return "Payslip not found."

    return {
        "employee_id": emp_id,
        "month": result[0],
        "basic_salary": result[1],
        "deductions": result[2],
        "net_salary": result[3]
    }


# Tool 3: Count employees by department
def count_employees(department):

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT COUNT(*)
        FROM employees
        WHERE LOWER(department) = LOWER(?)
    """, (department,))

    result = cursor.fetchone()
    connection.close()

    return {
        "department": department,
        "employee_count": result[0]
    }


# Test all three tools
if __name__ == "__main__":

    print("\n--- Leave Balance ---")
    print(get_leave_balance(1))

    print("\n--- Payslip ---")
    print(get_payslip(1, "December 2026"))

    print("\n--- Employee Count ---")
    print(count_employees("IT"))
