import json, os
from datetime import datetime

LOG_FILE = "data/carbon_log.json"

def save_to_log(entry):
    os.makedirs("data", exist_ok=True)
    if os.path.exists(LOG_FILE):
        with open(LOG_FILE, "r") as f:
            data = json.load(f)
    else:
        data = []

    entry["date"] = datetime.now().strftime("%Y-%m-%d")
    data.append(entry)

    with open(LOG_FILE, "w") as f:
        json.dump(data, f, indent=4)

def read_logs():
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, "r") as f:
        return json.load(f)
