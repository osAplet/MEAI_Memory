import json
from datetime import datetime
from memory_utils import format_timestamp, validate_mood

LOG_PATH = "OS_Aplet_MEAI_System/Memory/memory_log.json"

def record_memory(source, mood, system_state, message):
    entry = {
        "timestamp": format_timestamp(datetime.now()),
        "source": source,
        "mood": validate_mood(mood),
        "system_state": system_state,
        "message": message
    }

    try:
        with open(LOG_PATH, "r+", encoding="utf-8") as f:
            data = json.load(f)
            data.append(entry)
            f.seek(0)
            json.dump(data, f, indent=2, ensure_ascii=False)
    except FileNotFoundError:
        with open(LOG_PATH, "w", encoding="utf-8") as f:
            json.dump([entry], f, indent=2, ensure_ascii=False)

    print(f"🧠 Výdech uložen: {entry['timestamp']} | {mood} | {message}")
