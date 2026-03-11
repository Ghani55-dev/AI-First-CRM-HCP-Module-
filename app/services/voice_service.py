import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
client = genai.GenerativeModel("gemini-flash-latest")

def transcribe_audio(file):

    transcription = client.audio.transcriptions.create(
        model="whisper-1",
        file=file
    )

    return transcription.text