import os
import psycopg
from dotenv import load_dotenv

load_dotenv(override=True)

# Predefined SQL templates
SQL_TEMPLATES = {
    "orders_by_customer": {
        "query": """
            SELECT order_id, customer_name, order_status
            FROM orders
            WHERE customer_id = %s
        """,
        "params": {"customer_id": int}
    },

    "leave_balance": {
        "query": """
            SELECT employee_id, employee_name, remaining_leaves
            FROM leave_balance
            WHERE employee_id = %s
        """,
        "params": {"employee_id": int}
    },

    "open_tickets": {
        "query": """
            SELECT ticket_id, customer_name, issue, status
            FROM support_tickets
            WHERE status = %s
        """,
        "params": {}
    }
}


def run_template(template_name, parameters=None):

    if parameters is None:
        parameters = {}

    # Accept only predefined template names
    if template_name not in SQL_TEMPLATES:
        print("Rejected: Unknown SQL template.")
        return

    template = SQL_TEMPLATES[template_name]
    expected_params = template["params"]

    # Validate parameter names
    if set(parameters.keys()) != set(expected_params.keys()):
        print("Rejected: Invalid parameters.")
        return

    # Validate parameter types
    for name, expected_type in expected_params.items():
        if type(parameters[name]) != expected_type:
            print(f"Rejected: Invalid type for {name}.")
            return

    # Fixed value for open tickets
    if template_name == "open_tickets":
        values = ("Open",)
    else:
        values = tuple(parameters.values())

    try:
        connection = psycopg.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

        with connection:
            with connection.cursor() as cursor:
                cursor.execute(template["query"], values)
                results = cursor.fetchall()

        connection.close()

        for row in results:
            print(row)

    except Exception as error:
        print("Database error:", error)


if __name__ == "__main__":
    print("\n--- Valid Query ---")
    run_template("orders_by_customer", {"customer_id": 1})

    print("\n--- Invalid Parameter Type ---")
    run_template("orders_by_customer", {"customer_id": "DROP TABLE orders"})

    print("\n--- Unknown SQL Template ---")
    run_template("drop the orders table")