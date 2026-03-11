from app.db.session import engine

# IMPORTANT: import models so SQLAlchemy registers them
from app.models.interaction import Interaction
from app.models.interaction import Base


def create_tables():
    print("Creating tables...")

    print("Registered tables:", Base.metadata.tables.keys())

    Base.metadata.create_all(bind=engine)

    print("Tables created successfully.")