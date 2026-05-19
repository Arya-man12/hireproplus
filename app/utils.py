import json

def safe_json_parse(text):
    try:
        return json.loads(text)
    except:
        text = text.strip()
        text = text.replace("```json", "").replace("```", "")
        return json.loads(text)