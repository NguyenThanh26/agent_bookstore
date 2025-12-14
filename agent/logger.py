import json
from datetime import datetime

LOG_FILE = "logs/interactions.jsonl"

def log_interaction(user_id, intent, user_input, output):
    record = {
        "user_id": user_id,
        "intent": intent,
        "input": user_input,
        "output": output,
        "time": datetime.utcnow().isoformat()
    }
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")
