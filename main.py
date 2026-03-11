from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.interaction_router import router as interaction_router

app = FastAPI(title="AI First HCP CRM")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins for now
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(interaction_router)


@app.get("/")
def home():
    return {"message": "HCP CRM AI API running"}