# LangGraph Pipeline

```mermaid
flowchart TD

INPUT["User Interaction Text"]

EXTRACT["Extraction Node (LLM)"]
CONFIDENCE["Confidence Score Node"]
REVIEW["Human Review Decision"]
OUTPUT["Structured CRM Data"]

INPUT --> EXTRACT
EXTRACT --> CONFIDENCE
CONFIDENCE --> REVIEW
REVIEW --> OUTPUT
```

## Node Responsibilities

| Node       | Description                                 |
| ---------- | ------------------------------------------- |
| Extraction | Extract doctor, hospital, topics, sentiment |
| Confidence | Calculate extraction reliability            |
| Review     | Flag low confidence interactions            |
| Output     | Structured JSON response                    |
