
import json
import random
from datetime import datetime, timedelta

# Configuration
NUM_TICKETS = 150
# Use a fixed reference date or today? Using today ensures "Recent" is always relative to now.
TODAY = datetime.now()

# Options
STATUSES = ["Open", "In Progress", "Closed", "Pending", "Waiting for Evidence", "Recent Issues"]
PRIORITIES = ["Low", "Medium", "High", "Critical"]
CATEGORIES = ["IAM", "APP", "DATA", "SECURITY"]
OWNERS = ["John Doe", "Alice Brown", "Charlie Davis", "Eve Black", "Grace Hall", "Ian Lewis", "Karen Young", "Mike Adams", "Olivia Clark", "Quinn Foster"]
APP_NAMES = ["Finance Portal", "HR System", "CRM", "Auth Service", "Marketing Tools", "Customer Portal", "ERP System", "Global Access", "Cloud Platform", "SalesForce"]

def get_smart_date(status):
    """Returns a date string appropriate for the status."""
    if status == "Recent Issues":
        # Today or Yesterday
        days_ago = random.randint(0, 1)
    elif status == "Open":
        # Last 1 week
        days_ago = random.randint(0, 7)
    elif status == "In Progress":
        # Last 2 weeks
        days_ago = random.randint(1, 14)
    elif status == "Waiting for Evidence" or status == "Pending":
         # Last 2 weeks
        days_ago = random.randint(1, 14)
    elif status == "Closed":
        # Last 1 month
        days_ago = random.randint(1, 30)
    else:
        days_ago = random.randint(0, 30)
    
    date = TODAY - timedelta(days=days_ago)
    return date.strftime("%Y-%m-%d")

def generate_ticket(index):
    ticket_id = f"REQ{1000 + index}"
    
    category = random.choice(CATEGORIES)
    status = random.choice(STATUSES)
    priority = random.choice(PRIORITIES)
    owner = random.choice(OWNERS)
    app = random.choice(APP_NAMES)
    
    created_date_str = get_smart_date(status)
    created_date = datetime.strptime(created_date_str, "%Y-%m-%d")
    sla_date = created_date + timedelta(days=random.randint(3, 14))

    return {
        "ticket_id": ticket_id,
        "jira_story": f"JIRA-{random.randint(10000, 99999)}",
        "ait_number": f"AIT-{random.randint(1000, 9999)}",
        "deliverableType": f"{category} Category",
        "category": category,
        "risk_level": priority,
        "sla_deadline": sla_date.strftime("%Y-%m-%d"),
        "created_on": created_date_str,
        "description": f"Automated ticket generation for {category} issue in {app}.",
        "arm_id": f"ARM-{random.randint(1000, 9999)}",
        "application_name": app,
        "application_owner": owner,
        "lob_owner": "IT LOB",
        "ait_owner": "Manager Name",
        "contacts": [f"admin@{app.lower().replace(' ', '')}.com"],
        "status": status,
        "priority": priority,
        "owner": owner
    }

# Generate fresh list (Overwrite existing to ensure consistency)
combined = [generate_ticket(i) for i in range(NUM_TICKETS)]

with open("data/ticket_data.json", "w") as f:
    json.dump(combined, f, indent=2)

print(f"Generated {len(combined)} realistic tickets.")
