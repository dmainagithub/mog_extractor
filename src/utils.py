import json

def clean_text(text):
    return text.replace("\n", " ").strip()

def parse_json(response_text):
    try:
        return json.loads(response_text)
    except:
        return None