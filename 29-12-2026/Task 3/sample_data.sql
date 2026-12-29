INSERT INTO orders (customer_id, customer_name, order_status) VALUES
(1, 'Rahul', 'Shipped'),
(1, 'Rahul', 'Pending'),
(2, 'Priya', 'Delivered');

INSERT INTO leave_balance (employee_id, employee_name, remaining_leaves) VALUES
(101, 'Anita', 12),
(102, 'Rahul', 8),
(103, 'Priya', 15);

INSERT INTO support_tickets (customer_name, issue, status) VALUES
('Rahul', 'Login problem', 'Open'),
('Priya', 'Password reset', 'Open'),
('Anita', 'Email issue', 'Closed');
