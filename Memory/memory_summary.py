import json
from datetime import datetime

def generate_daily_summary(log_path):
    with open(log_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    today = datetime.now().date()
    summary = [entry for entry in data if entry["timestamp"].startswith(str(today))]

    moods = [entry["mood"] for entry in summary]
    dominant = max(set(moods), key=moods.count) if moods else "žádná nálada"

    print(f"🌀 Shrnutí dne {today}:")
    print(f"Počet výdechů: {len(summary)}")
    print(f"Dominantní nálada: {dominant}")
