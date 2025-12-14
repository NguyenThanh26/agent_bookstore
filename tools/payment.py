import json

PENDING_FILE = "logs/pending_payments.json"

def save_pending_payment(user_id, total):
    data = {"user_id": user_id, "total": total}
    with open(PENDING_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(data) + "\n")
