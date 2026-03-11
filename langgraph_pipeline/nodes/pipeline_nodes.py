import google.generativeai as genai
import os
import json
import re
from dotenv import load_dotenv
from langgraph_pipeline.prompts.extraction_prompt import PROMPT_TEMPLATE

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("models/gemini-2.5-flash")


def extraction_node(state):

    text = state["raw_text"]

    prompt = PROMPT_TEMPLATE.replace("{text}", text)

    response = model.generate_content(prompt)

    content = response.text

    # Extract JSON block
    match = re.search(r"\{.*\}", content, re.DOTALL)

    if match:
        try:
            data = json.loads(match.group())
        except:
            data = {}
    else:
        data = {}

    state.update(data)

    return state

#===========================================
#opeaii code for reference
#===========================================
# import json
# import os
# from dotenv import load_dotenv
# from openai import OpenAI
# from langgraph_pipeline.prompts.extraction_prompt import PROMPT_TEMPLATE

# # Load environment variables
# load_dotenv()


# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def extraction_node(state):

#     text = state["raw_text"]

#     prompt = PROMPT_TEMPLATE.format(text=text)

#     response = client.chat.completions.create(
#         model="gpt-4o-mini",
#         temperature=0,
#         messages=[{"role": "user", "content": prompt}]
#     )

#     content = response.choices[0].message.content

#     try:
#         data = json.loads(content)
#     except Exception as e:
#         print("JSON parsing error:", e)
#         data = {}

#     state.update(data)

#     return state

def confidence_node(state):

    important_fields = [
        "doctor_name",
        "hospital",
        "interaction_type",
        "topics_discussed",
        "sentiment"
    ]

    filled = 0

    for field in important_fields:
        if state.get(field):
            filled += 1

    confidence = filled / len(important_fields)

    state["confidence_score"] = round(confidence, 2)

    return state

def review_node(state):

    confidence = state.get("confidence_score", 0)

    if confidence < 0.6:
        state["needs_review"] = True
    else:
        state["needs_review"] = False

    return state
import google.generativeai as genai
for m in genai.list_models():
    print(m.name)