
# SMART IT HELPDESK ANALYTICS PROJECT
# PART A - PYTHON PRACTICAL

# Step 1: Create the dataset

tickets = [
    {"ticket_id": 101, "employee": "Rahul", "department": "HR", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 6, "sla_hours": 8},
    {"ticket_id": 102, "employee": "Priya", "department": "Finance", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 30, "sla_hours": 24},
    {"ticket_id": 103, "employee": "Amit", "department": "IT", "category": "Access", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 4},
    {"ticket_id": 104, "employee": "Neha", "department": "Sales", "category": "Network", "priority": "Critical", "status": "Closed", "resolution_hours": 5, "sla_hours": 4},
    {"ticket_id": 105, "employee": "Rohan", "department": "HR", "category": "Software", "priority": "Low", "status": "Closed", "resolution_hours": 20, "sla_hours": 48},
    {"ticket_id": 106, "employee": "Anjali", "department": "Finance", "category": "Hardware", "priority": "Medium", "status": "Closed", "resolution_hours": 12, "sla_hours": 24},
    {"ticket_id": 107, "employee": "Arjun", "department": "Sales", "category": "Access", "priority": "High", "status": "Closed", "resolution_hours": 3, "sla_hours": 4},
    {"ticket_id": 108, "employee": "Meera", "department": "IT", "category": "Network", "priority": "Medium", "status": "Open", "resolution_hours": None, "sla_hours": 8},
    {"ticket_id": 109, "employee": "Kabir", "department": "Finance", "category": "Access", "priority": "Critical", "status": "Closed", "resolution_hours": 10, "sla_hours": 8},
    {"ticket_id": 110, "employee": "Isha", "department": "HR", "category": "Network", "priority": "Low", "status": "Closed", "resolution_hours": 40, "sla_hours": 48},
    {"ticket_id": 111, "employee": "Dev", "department": "IT", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 9, "sla_hours": 8},
    {"ticket_id": 112, "employee": "Sara", "department": "Sales", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 18, "sla_hours": 24},
    {"ticket_id": 113, "employee": "Nikhil", "department": "Finance", "category": "Network", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 12},
    {"ticket_id": 114, "employee": "Pooja", "department": "HR", "category": "Access", "priority": "Medium", "status": "Closed", "resolution_hours": 7, "sla_hours": 8},
    {"ticket_id": 115, "employee": "Vikram", "department": "IT", "category": "Software", "priority": "Critical", "status": "Closed", "resolution_hours": 2, "sla_hours": 4},
    {"ticket_id": 116, "employee": "Tara", "department": "Sales", "category": "Hardware", "priority": "Low", "status": "Open", "resolution_hours": None, "sla_hours": 24}
]

# Step 2: Display total number of tickets

print("Total tickets:", len(tickets))

# Step 3: Print all ticket IDs using a loop

print("\nAll Ticket IDs:")

for ticket in tickets:
    print(ticket["ticket_id"])


# Task 3: Count Open and Closed tickets

open_count = 0
closed_count = 0

for ticket in tickets:
    if ticket["status"] == "Open":
        open_count += 1

    elif ticket["status"] == "Closed":
        closed_count += 1

print("\nOpen tickets:", open_count)
print("Closed tickets:", closed_count)

# Task 4: Count tickets by priority

priority_count = {}

for ticket in tickets:
    priority = ticket["priority"]

    if priority in priority_count:
        priority_count[priority] += 1
    else:
        priority_count[priority] = 1

print("\nTickets by Priority:")

for priority, count in priority_count.items():
    print(priority, ":", count)

# Task 6: Count tickets by category

category_count = {}

for ticket in tickets:
    category = ticket["category"]

    if category in category_count:
        category_count[category] += 1
    else:
        category_count[category] = 1

print("\nTickets by Category:")

for category, count in category_count.items():
    print(category, ":", count)
# Task 8: Find SLA-breached tickets

sla_breaches = []

for ticket in tickets:
    if ticket["status"] == "Closed" and ticket["resolution_hours"] > ticket["sla_hours"]:
        sla_breaches.append(ticket)

print("\nSLA Breached Tickets:")

for ticket in sla_breaches:
    print("Ticket ID:", ticket["ticket_id"])

print("Total SLA Breaches:", len(sla_breaches))

# Task 8: Find SLA-breached tickets

sla_breaches = []

for ticket in tickets:
    if ticket["status"] == "Closed" and ticket["resolution_hours"] > ticket["sla_hours"]:
        sla_breaches.append(ticket)

print("\nSLA Breached Tickets:")
for ticket in sla_breaches:
    print("Ticket ID:", ticket["ticket_id"])

print("Total SLA Breaches:", len(sla_breaches))


# Task 9: Display Critical priority tickets

print("\nCritical Priority Tickets:")

for ticket in tickets:
    if ticket["priority"] == "Critical":
        print(ticket["employee"], "-", ticket["ticket_id"])


# Task 10: Create a function to count tickets by status

def count_by_status(status):
    count = 0
    for ticket in tickets:
        if ticket["status"] == status:
            count += 1
    return count

print("\nFunction - Open Tickets:", count_by_status("Open"))
print("Function - Closed Tickets:", count_by_status("Closed"))


# Task 11: Create a function to get SLA breaches

def get_sla_breaches():
    breaches = []
    for ticket in tickets:
        if ticket["status"] == "Closed" and ticket["resolution_hours"] > ticket["sla_hours"]:
            breaches.append(ticket)
    return breaches

print("\nSLA Breaches using Function:")
for ticket in get_sla_breaches():
    print(ticket["ticket_id"])


# Task 12: Create department summary

def department_summary():
    summary = {}

    for ticket in tickets:
        department = ticket["department"]

        if department not in summary:
            summary[department] = 0

        summary[department] += 1

    return summary

print("\nDepartment Summary:")
print(department_summary())


# Task 13: Handle invalid status

def count_by_status_safe(status):
    if status not in ["Open", "Closed"]:
        return "Invalid status. Please enter Open or Closed."

    return count_by_status(status)

print("\nInvalid Status Test:")
print(count_by_status_safe("Pending"))


# Task 14: Create a report dictionary

report = {
    "total_tickets": len(tickets),
    "open_tickets": count_by_status("Open"),
    "closed_tickets": count_by_status("Closed"),
    "sla_breaches": len(get_sla_breaches()),
    "department_summary": department_summary()
}

print("\nHelpdesk Report:")
print(report)


# Task 15: Convert report into JSON

import json

report_json = json.dumps(report, indent=4)

print("\nJSON Report:")
print(report_json)
