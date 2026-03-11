from typing import TypedDict, Optional


class InteractionState(TypedDict, total=False):

    raw_text: str

    doctor_name: Optional[str]
    hospital: Optional[str]
    interaction_type: Optional[str]

    date: Optional[str]
    time: Optional[str]
    attendees: Optional[str]

    topics_discussed: Optional[str]
    sentiment: Optional[str]

    materials_shared: Optional[str]

    follow_up_date: Optional[str]
    follow_up_notes: Optional[str]