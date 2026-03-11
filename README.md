# AI-First HCP CRM – Interaction Logger

AI-powered CRM system that allows medical representatives to log doctor interactions using natural language.

The system automatically extracts structured CRM data using **LangGraph + OpenAI GPT**.

---

# Features

* Natural language interaction logging
* AI-powered data extraction
* LangGraph orchestration pipeline
* Confidence scoring
* Human review detection
* PostgreSQL interaction storage
* REST API with FastAPI
* Dockerized deployment

---

# Example Input

```
Met Dr Rao at Apollo Hospital. Discussed hypertension medication.
Doctor showed interest and requested a brochure.
Follow up next week.
```

---

# Extracted Output

```json
{
 "doctor_name": "Dr Sharma",
 "hospital": "Apollo Hospital",
 "interaction_type": "Meeting",
 "date": "2026-03-11",
 "time": "10:30",
 "attendees": "John, Ravi",
 "topics_discussed": "Diabetes medication",
 "sentiment": "Positive",
 "materials_shared": "Product brochure",
 "follow_up_date": "Next week",
 "follow_up_notes": "Doctor interested",
 "confidence_score": 0.95,
  "needs_review": false
}
```

---

# System Architecture

See: `docs/architecture.md`

---

# LangGraph Pipeline

See: `docs/langgraph_pipeline.md`

---

# Technology Stack

| Layer            | Technology |
| ---------------- | ---------- |
| Backend          | FastAPI    |
| AI Orchestration | LangGraph  |
| LLM              | OpenAI GPT |
| Database         | PostgreSQL |
| Containerization | Docker     |

---

# API Endpoints

## Log Interaction

POST `/api/log-interaction`

Request:

```json
{
 "raw_text": "Met Dr Rao at Apollo hospital..."
}
```

---

## Get All Interactions

GET `/api/interactions`

---

# Running Locally

### Install dependencies

```
pip install -r requirements.txt
```

### Run server

```
uvicorn main:app --reload
```

### Open API docs

```
http://127.0.0.1:8000/docs
```

---

# Docker Deployment

```
docker-compose up --build
```

---

# Future Improvements

* Voice interaction logging
* Multi-language support
* RAG doctor knowledge base
* AI follow-up recommendations
* CRM dashboard analytics

---

# Author

Technical assessment implementation demonstrating AI-first CRM interaction logging using LangGraph and LLMs.

LangGraph Agent Tools

## LangGraph Agent Tools

The AI assistant is powered by a LangGraph agent that uses multiple tools to manage HCP (Healthcare Professional) interactions.

### 1. Log Interaction Tool

Captures interaction details using natural language input from the user.

**Functionality**

* Extracts entities using LLM
* Identifies doctor name, hospital, topics discussed
* Determines sentiment
* Stores structured interaction in database

**API**

```
POST /api/log-interaction
```

---

### 2. Edit Interaction Tool

Allows users to update previously logged interactions.

**Functionality**

* Accepts interaction ID
* Reprocesses new text using LLM extraction
* Updates database fields

**API**

```
PUT /api/interactions/{id}
```

---

### 3. Fetch Interaction History Tool

Retrieves previously logged interactions for the user.

**Functionality**

* Query PostgreSQL database
* Return list of past interactions
* Used to review visit history

**API**

```
GET /api/interactions
```

---

### 4. Voice Interaction Tool

Allows users to log interactions using voice notes.

**Functionality**

* Record audio from browser
* Transcribe speech using Gemini
* Pass transcription to LangGraph extraction pipeline

**API**

```
POST /api/voice-interaction
```

---

### 5. Interaction Insight Tool

Provides insights and suggestions for follow-up actions.

**Functionality**

* Analyze sentiment and discussion topics
* Suggest follow-up visits
* Recommend next steps for the medical representative

Example output:

```
Doctor shows positive sentiment towards diabetes medication.
Suggested follow-up: schedule product demo next week.
```
