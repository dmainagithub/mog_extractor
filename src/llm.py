import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen:4b"

def call_llm(text):
    prompt = f"""
You are a medical data extraction system.

Extract structured data from the text below.

Rules:
- Do not guess missing values
- Use null if not present
- Standardize:
  HTN → Hypertension
  DM → Diabetes
- Output ONLY valid JSON

Schema:
{{
  "patient_name": "",
  "age": "",
  "sex": "",
  "diagnosis": "",
  "bp_systolic": "",
  "bp_diastolic": "",
  "visit_date": ""
}}

Text:
{text}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False
        }
    )

    return response.json()["response"]