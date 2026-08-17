import os
from dotenv import load_dotenv

# load_dotenv() wczytuje plik .env JEŚLI ISTNIEJE.
# Na Railway/Oracle/Bot-Hosting — NIE potrzebujesz pliku .env!
# Zmienne ustawiasz w panelu danej platformy i są wstrzykiwane automatycznie.
# Plik .env jest TYLKO do lokalnego uruchamiania i jest w .gitignore.
# override=True: .env zawsze wygrywa ze zmiennymi systemowymi Windows
load_dotenv(override=True)

# ─── Core ────────────────────────────────────────────────────────────────────
TOKEN       = os.getenv("DISCORD_TOKEN", "")
GROQ_KEY    = os.getenv("GROQ_API_KEY", "")
PREFIX      = os.getenv("PREFIX", "!")
OWNER_ID    = int(os.getenv("OWNER_ID", "0") or 0)

# ─── AI ──────────────────────────────────────────────────────────────────────
AI_PERSONA     = os.getenv("AI_PERSONA",
    "Jesteś pomocnym, wyluzowanym asystentem AI na Discordzie. "
    "Odpowiadasz po polsku jeśli pytanie jest po polsku, "
    "po angielsku jeśli po angielsku. Jesteś przyjazny, lekko śmieszny i bezpośredni."
)
GROQ_MODEL     = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
MAX_HISTORY    = int(os.getenv("MAX_HISTORY", "20"))

# Kanały gdzie AI auto-odpowiada (puste = tylko komendy !ai)
_ai_channels_raw = os.getenv("AI_CHANNELS", "")
if _ai_channels_raw.strip().upper() == "ALL":
    AI_CHANNELS = "ALL"
elif _ai_channels_raw.strip():
    AI_CHANNELS = [int(c.strip()) for c in _ai_channels_raw.split(",") if c.strip()]
else:
    AI_CHANNELS = []

# ─── Status ───────────────────────────────────────────────────────────────────
STATUS_ROTATION = os.getenv("STATUS_ROTATION", "true").lower() == "true"
STATUS_INTERVAL = int(os.getenv("STATUS_INTERVAL", "300"))

STATUSES = [
    ("playing",   "z AI 🤖"),
    ("watching",  "twoje wiadomości 👀"),
    ("listening", "do twoich problemów 🎧"),
    ("playing",   "!help po komendy"),
    ("watching",  "Matrix 🟢"),
    ("playing",   "w chowanego z banhammerem 🔨"),
    ("listening", "lo-fi hip hop 🎵"),
    ("watching",  "jak wszyscy grają lepiej niż ja 💀"),
]

# ─── Moderation ───────────────────────────────────────────────────────────────
AUTO_DELETE_AFTER = int(os.getenv("AUTO_DELETE_AFTER", "0"))

# ─── Paths ────────────────────────────────────────────────────────────────────
DATA_DIR             = os.path.join(os.path.dirname(__file__), "data")
AUTO_RESPONSES_FILE  = os.path.join(DATA_DIR, "auto_responses.json")
