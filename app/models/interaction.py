from sqlalchemy import Column, String, Text, DateTime
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
import uuid
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Interaction(Base):

    __tablename__ = "interactions"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    raw_text = Column(Text)

    doctor_name = Column(String)
    hospital = Column(String)
    interaction_type = Column(String)
    
    date = Column(String)
    time = Column(String)
    attendees = Column(String)
    
    topics_discussed = Column(Text)
    sentiment = Column(String)
    materials_shared = Column(String)

    follow_up_date = Column(String)
    follow_up_notes = Column(Text)
    
    confidence_score = Column(String)
    needs_review = Column(String)

    created_at = Column(DateTime(timezone=True), server_default=func.now())