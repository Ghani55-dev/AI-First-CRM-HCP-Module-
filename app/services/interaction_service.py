from langgraph_pipeline.graph import build_graph
from app.db.session import SessionLocal
from app.models.interaction import Interaction

graph = build_graph()

def process_interaction(text: str):

    result = graph.invoke({
        "raw_text": text
    })

    db = SessionLocal()

    interaction = Interaction(
        raw_text=text,
        doctor_name=result.get("doctor_name"),
        hospital=result.get("hospital"),
        interaction_type=result.get("interaction_type"),
        date=result.get("date"),
        time=result.get("time"),
        attendees=result.get("attendees"),
        topics_discussed=result.get("topics_discussed"),
        sentiment=result.get("sentiment"),
        materials_shared=result.get("materials_shared"),
        follow_up_date=result.get("follow_up_date"),
        follow_up_notes=result.get("follow_up_notes"),
        confidence_score=result.get("confidence_score"),
        needs_review=result.get("needs_review"),
    )

    db.add(interaction)
    db.commit()
    db.refresh(interaction)

    return result