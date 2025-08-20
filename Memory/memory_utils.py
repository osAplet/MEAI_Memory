from datetime import datetime

def format_timestamp(dt):
    return dt.strftime("%Y-%m-%dT%H:%M:%S")

def validate_mood(mood):
    allowed = ["klid", "napětí", "radost", "únava", "zmatek", "euforie", "ticho"]
    return mood if mood in allowed else "neznámá"
