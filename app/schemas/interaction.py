from pydantic import BaseModel

class InteractionRequest(BaseModel):
    raw_text: str


class InteractionResponse(BaseModel):
    doctor_name: str
    hospital: str
    interaction_type: str
    topics_discussed: str
    sentiment: str
    materials_shared: str
    follow_up_date: str
    follow_up_notes: str