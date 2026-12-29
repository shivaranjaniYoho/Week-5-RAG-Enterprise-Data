CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INTEGER,
    customer_name VARCHAR(100),
    order_status VARCHAR(30)
);

CREATE TABLE leave_balance (
    employee_id INTEGER PRIMARY KEY,
    employee_name VARCHAR(100),
    remaining_leaves INTEGER
);

CREATE TABLE support_tickets (
    ticket_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(100),
    issue VARCHAR(200),
    status VARCHAR(30)
);
