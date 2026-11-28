
DROP TABLE IF EXISTS helpdesk_tickets;

CREATE TABLE helpdesk_tickets (
    ticket_id INTEGER PRIMARY KEY,
    employee VARCHAR(50),
    department VARCHAR(30),
    category VARCHAR(30),
    priority VARCHAR(20),
    status VARCHAR(20),
    resolution_hours DECIMAL(8,2),
    sla_hours DECIMAL(8,2)
);

INSERT INTO helpdesk_tickets VALUES
(101, 'Rahul', 'HR', 'Hardware', 'High', 'Closed', 6, 8),
(102, 'Priya', 'Finance', 'Software', 'Medium', 'Closed', 30, 24),
(103, 'Amit', 'IT', 'Access', 'High', 'Open', NULL, 4),
(104, 'Neha', 'Sales', 'Network', 'Critical', 'Closed', 5, 4),
(105, 'Rohan', 'HR', 'Software', 'Low', 'Closed', 20, 48),
(106, 'Anjali', 'Finance', 'Hardware', 'Medium', 'Closed', 12, 24),
(107, 'Arjun', 'Sales', 'Access', 'High', 'Closed', 3, 4),
(108, 'Meera', 'IT', 'Network', 'Medium', 'Open', NULL, 8),
(109, 'Kabir', 'Finance', 'Access', 'Critical', 'Closed', 10, 8),
(110, 'Isha', 'HR', 'Network', 'Low', 'Closed', 40, 48),
(111, 'Dev', 'IT', 'Hardware', 'High', 'Closed', 9, 8),
(112, 'Sara', 'Sales', 'Software', 'Medium', 'Closed', 18, 24),
(113, 'Nikhil', 'Finance', 'Network', 'High', 'Open', NULL, 12),
(114, 'Pooja', 'HR', 'Access', 'Medium', 'Closed', 7, 8),
(115, 'Vikram', 'IT', 'Software', 'Critical', 'Closed', 2, 4),
(116, 'Tara', 'Sales', 'Hardware', 'Low', 'Open', NULL, 24);

-- TASK 1: Display all records
SELECT * FROM helpdesk_tickets;

-- TASK 2: Total number of tickets
SELECT COUNT(*) AS total_tickets
FROM helpdesk_tickets;

-- TASK 3: Count open and closed tickets
SELECT status, COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY status;

-- TASK 4: Count tickets by priority
SELECT priority, COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY priority;

-- TASK 5: Count tickets by department
SELECT department, COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY department;

-- TASK 6: Count tickets by category
SELECT category, COUNT(*) AS ticket_count
FROM helpdesk_tickets
GROUP BY category;

-- TASK 7: Average resolution time of closed tickets
SELECT AVG(resolution_hours) AS average_resolution_hours
FROM helpdesk_tickets
WHERE status = 'Closed';

-- TASK 8: Find SLA-breached tickets
SELECT *
FROM helpdesk_tickets
WHERE status = 'Closed'
AND resolution_hours > sla_hours;

-- TASK 9: Count SLA breaches
SELECT COUNT(*) AS sla_breaches
FROM helpdesk_tickets
WHERE status = 'Closed'
AND resolution_hours > sla_hours;

-- TASK 10: Display SLA result using CASE
SELECT ticket_id, employee, status,
CASE
    WHEN status = 'Open' THEN 'Pending'
    WHEN resolution_hours > sla_hours THEN 'Breached'
    ELSE 'Within SLA'
END AS sla_result
FROM helpdesk_tickets;

-- TASK 11: Find critical priority tickets
SELECT *
FROM helpdesk_tickets
WHERE priority = 'Critical';

-- TASK 12: Find tickets above average resolution time
SELECT *
FROM helpdesk_tickets
WHERE status = 'Closed'
AND resolution_hours > (
    SELECT AVG(resolution_hours)
    FROM helpdesk_tickets
    WHERE status = 'Closed'
);

-- TASK 13: Department-wise ticket summary
SELECT department,
       COUNT(*) AS total_tickets,
       SUM(CASE WHEN status = 'Open' THEN 1 ELSE 0 END) AS open_tickets,
       SUM(CASE WHEN status = 'Closed' THEN 1 ELSE 0 END) AS closed_tickets
FROM helpdesk_tickets
GROUP BY department;

-- TASK 14: Department-wise closed tickets
SELECT department, COUNT(*) AS closed_tickets
FROM helpdesk_tickets
WHERE status = 'Closed'
GROUP BY department;

-- TASK 15: Rank departments by ticket count
SELECT department,
       COUNT(*) AS total_tickets,
       DENSE_RANK() OVER (ORDER BY COUNT(*) DESC) AS department_rank
FROM helpdesk_tickets
GROUP BY department;
