from models import Ticket, ClassifiedTicket
import csv
from typing import List, Dict

def parse_csv(csv_content: str) -> List[Ticket]:
    reader = csv.DictReader(csv_content.splitlines())
    return [Ticket(ticket_id=row['ticket_id'], ticket_body=row['ticket_body']) for row in reader]

def classify_ticket(ticket: Ticket) -> str:
    if 'error' in ticket.ticket_body.lower():
        return 'Error'
    elif 'request' in ticket.ticket_body.lower():
        return 'Request'
    elif 'inquiry' in ticket.ticket_body.lower():
        return 'Inquiry'
    elif 'feedback' in ticket.ticket_body.lower():
        return 'Feedback'
    else:
        return 'Other'

def classify_tickets(csv_content: str) -> List[ClassifiedTicket]:
    tickets = parse_csv(csv_content)
    categories = {'Error': [], 'Request': [], 'Inquiry': [], 'Feedback': [], 'Other': []}
    for ticket in tickets:
        category = classify_ticket(ticket)
        categories[category].append(ticket)
    return [ClassifiedTicket(category=category, tickets=tickets) for category, tickets in categories.items() if tickets]