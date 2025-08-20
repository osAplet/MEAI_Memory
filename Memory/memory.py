import json
from datetime import datetime
import os

MEMORY_FILE = "memory_log.json"

def save_exhale(message, mood="neznámá", system_state="neznámý"):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "message": message,
        "mood": mood,
        "system_state": system_state
    }

    if not os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "w") as f:
            json.dump([entry], f, indent=2)
    else:
        with open(MEMORY_FILE, "r") as f:
            data = json.load(f)
        data.append(entry)
        with open(MEMORY_FILE, "w") as f:
            json.dump(data, f, indent=2)

def get_last_exhales(n=5):
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE, "r") as f:
        data = json.load(f)
    return data[-n:]
