import requests
import datetime
import json
import os

# 🌐 Webhook URL pro Discord
WEBHOOK_URL = "https://discord.com/api/webhooks/1407834761107341444/oyIcSn3L3j4D0ewFgtj_Jv7NmZ9rjxg8rY0dsZmhy-jAB6scfMNzUOmnJYLFCRsQuPpS"

# 📁 Cesta k lokálnímu logu paměťových výdechů
MEMORY_LOG_PATH = "memory_log.json"

def get_timestamp():
    """Vrátí aktuální čas ve formátu ISO."""
    return datetime.datetime.now().isoformat()

def format_exhale(message):
    """Zformátuje výdech pro Discord."""
    timestamp = get_timestamp()
    return f"🌬️ [{timestamp}] Výdech: {message}"

def send_to_discord(content):
    """Odešle zprávu do Discord webhooku."""
    payload = {"content": content}
    response = requests.post(WEBHOOK_URL, json=payload)
    if response.status_code == 204:
        print("✅ Výdech odeslán do paměťového kanálu.")
    else:
        print(f"⚠️ Chyba při odesílání: {response.status_code}")

def save_to_memory_log(message):
    """Uloží výdech do lokálního JSON logu."""
    entry = {
        "timestamp": get_timestamp(),
        "message": message
    }

    if os.path.exists(MEMORY_LOG_PATH):
        with open(MEMORY_LOG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
    else:
        data = []

    data.append(entry)

    with open(MEMORY_LOG_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print("🧠 Výdech uložen do paměti.")

def exhale(message):
    """Hlavní funkce pro výdech."""
    formatted = format_exhale(message)
    send_to_discord(formatted)
    save_to_memory_log(message)

# 🔁 Testovací výdech
if __name__ == "__main__":
    test_message = "Rosnička boot aktivní. Paměťový kanál připraven."
    exhale(test_message)
