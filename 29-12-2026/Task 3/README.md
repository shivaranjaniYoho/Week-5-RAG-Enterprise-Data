# Task 3 – Connector Design and SQL Templates

## 1. Connector Overview

This task covers four data connectors:

- **Salesforce:** Uses `simple_salesforce` and SOQL to retrieve CRM records.
- **SharePoint:** Uses Microsoft Graph API and MSAL authentication.
- **Google Drive:** Uses the Google Drive API and `files().list` to retrieve files.
- **Jira:** Uses the Jira REST API and JQL to retrieve issues.

## 2. Jira Connector

Implemented a Jira Cloud connector using Python, Requests, and API token authentication.

The connector retrieves 10 Jira issues and displays their summary, status, issue type, and creation date.

## 3. SQL Templates

Created three predefined SQL templates:

1. `orders_by_customer` – Retrieves orders using customer ID.
2. `leave_balance` – Retrieves an employee's remaining leave balance.
3. `open_tickets` – Retrieves open support tickets.

SQL queries are predefined. Only validated parameters are passed to the queries.

## 4. Database Security

- Connected using a PostgreSQL read-only user.
- Validated parameter names and data types.
- Used parameterized SQL queries.
- Rejected unknown SQL templates.
- Tested that `DROP TABLE` is blocked by the read-only database user.

## 5. Test Results

- Successfully retrieved 10 Jira issues.
- Successfully executed all three SQL templates.
- Invalid parameter type was rejected.
- Unknown SQL template was rejected.
- `DROP TABLE` was blocked.
- Verified that the orders table still contained 3 records.

## 6. Technologies Used

- Python
- Jira REST API
- PostgreSQL
- Psycopg
- Requests
- Python-dotenv
