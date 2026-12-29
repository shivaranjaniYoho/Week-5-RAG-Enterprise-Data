import os
import psycopg
from dotenv import load_dotenv

load_dotenv(override=True)

connection = psycopg.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = connection.cursor()

print("--- Read-Only Security Test ---")

try:
    cursor.execute("DROP TABLE orders")
    print("WARNING: DROP TABLE was allowed!")

except psycopg.Error:
    print("SUCCESS: DROP TABLE was blocked by read-only user.")
    connection.rollback()

cursor.execute("SELECT COUNT(*) FROM orders")
count = cursor.fetchone()[0]

print("Orders table still exists. Record count:", count)

cursor.close()
connection.close()