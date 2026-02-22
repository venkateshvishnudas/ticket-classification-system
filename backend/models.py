from pydantic import BaseModel
from typing import List

class Ticket(BaseModel):
    ticket_id: str
    ticket_body: str

class ClassifiedTicket(BaseModel):
    category: str
    tickets: List[Ticket]

class UploadCSVResponse(BaseModel):
    classified_tickets: List[ClassifiedTicket]
