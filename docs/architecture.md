# AI-First HCP CRM – System Architecture

## 1. High Level Architecture

```mermaid
flowchart LR
User["Medical Representative"]
UI["Web / Mobile UI"]
API["FastAPI Backend"]
PIPELINE["LangGraph AI Pipeline"]
LLM["LLM Model (OpenAI / Gemini)"]
DB["PostgreSQL Database"]

User --> UI
UI --> API
API --> PIPELINE
PIPELINE --> LLM
LLM --> PIPELINE
PIPELINE --> API
API --> DB
DB --> API
API --> UI


