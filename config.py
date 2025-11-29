import os

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
VOICE_CHANNEL_ID = int(os.getenv("VOICE_CHANNEL_ID"))
HEALTH_URL = os.getenv("HEALTH_URL", "http://localhost:8000/health")
CHECK_INTERVAL = int(os.getenv("CHECK_INTERVAL", 60))
