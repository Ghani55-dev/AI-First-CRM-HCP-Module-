from fastapi import APIRouter
from app.schemas.interaction import InteractionRequest
from app.services.interaction_service import process_interaction
from fastapi import UploadFile, File
from app.services.voice_service import transcribe_audio

router = APIRouter(prefix="/api")

@router.post("/log-interaction")
def log_interaction(data: InteractionRequest):

    result = process_interaction(data.raw_text)

    return {
        "success": True,
        "extracted_data": result
    }
    
from app.db.session import SessionLocal
from app.models.interaction import Interaction


@router.get("/interactions")
def get_interactions():

    db = SessionLocal()

    data = db.query(Interaction).all()

    return data





@router.post("/voice-interaction")
async def voice_interaction(file: UploadFile = File(...)):

    text = transcribe_audio(file.file)

    result = process_interaction(text)

    return {
        "transcribed_text": text,
        "extracted_data": result
    }
    
    

@router.put("/interactions/{interaction_id}")
def edit_interaction(interaction_id: str, data: InteractionRequest):

    db = SessionLocal()

    interaction = db.query(Interaction).filter(
        Interaction.id == interaction_id
    ).first()

    if not interaction:
        return {"error": "Interaction not found"}

    result = process_interaction(data.raw_text)

    interaction.raw_text = data.raw_text
    interaction.doctor_name = result.get("doctor_name")
    interaction.hospital = result.get("hospital")
    interaction.interaction_type = result.get("interaction_type")

    interaction.date = result.get("date")
    interaction.time = result.get("time")
    interaction.attendees = result.get("attendees")

    interaction.topics_discussed = result.get("topics_discussed")
    interaction.sentiment = result.get("sentiment")

    interaction.materials_shared = result.get("materials_shared")

    interaction.follow_up_date = result.get("follow_up_date")
    interaction.follow_up_notes = result.get("follow_up_notes")

    db.commit()

    return {
        "message": "Interaction updated",
        "updated_data": result
    }