PROMPT_TEMPLATE = """
You are an AI assistant extracting structured CRM interaction data.

Extract the following fields from the text:

doctor_name
hospital
interaction_type
date
time
attendees
topics_discussed
sentiment
materials_shared
follow_up_date
follow_up_notes

Rules:
- If a field is missing return null
- Doctor names usually start with "Dr"
- Sentiment must be Positive, Neutral, or Negative
- date format must be YYYY-MM-DD if possible
- time format must be HH:MM (24-hour format)
- attendees should be a comma-separated list of names
- If date/time not explicitly mentioned, return null
- Return ONLY valid JSON
-If text contains "today", convert to today's date.
-If text contains "tomorrow", convert to tomorrow's date.

Example output:

{{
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
 "follow_up_notes": "Doctor interested"
}}

Text:
{text}
"""