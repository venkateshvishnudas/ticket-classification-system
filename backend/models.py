from pydantic import BaseModel, Field
from typing import List, Dict

class Ticket(BaseModel):
    ticket_id: str
    ticket_body: str

class ClassifiedTicket(BaseModel):
    category: str
    tickets: List[Ticket]
