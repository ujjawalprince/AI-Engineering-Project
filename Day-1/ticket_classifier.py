
import os
from google import genai
from google.genai import types
from pydantic import BaseModel


# 1. Define output schema
class Ticket(BaseModel):
    category: str
    urgency: str
    summary: str


# 2. Connect to Gemini
client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


# 3. Customer complaint
complaint = """
Money was deducted from my bank account,
but my UPI transaction failed.
Please help me get my money back.
"""


# 4. Generate structured response
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"""
    You are a banking customer support specialist.

    Classify this customer complaint.

    Do not invent missing information.

    Complaint:
    {complaint}
    """,
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=Ticket
    )
)


# 5. Validate response using Pydantic
ticket = Ticket.model_validate_json(response.text)

print("\nTicket Classification:")
print(ticket.model_dump_json(indent=2))
