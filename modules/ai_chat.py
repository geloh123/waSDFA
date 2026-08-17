"""
modules/ai_chat.py
Integracja z Groq API — chat AI z historią konwersacji per kanał.
"""

from __future__ import annotations
import asyncio
from collections import defaultdict, deque
from groq import AsyncGroq
import config

client = AsyncGroq(api_key=config.GROQ_KEY)

# Historia: {channel_id: deque([{"role": ..., "content": ...}, ...])}
_history: dict[int, deque] = defaultdict(lambda: deque(maxlen=config.MAX_HISTORY * 2))


def clear_history(channel_id: int) -> None:
    """Czyści historię konwersacji dla danego kanału."""
    _history[channel_id].clear()


def get_history_len(channel_id: int) -> int:
    return len(_history[channel_id])


async def ask(channel_id: int, user_message: str, system_override: str | None = None) -> str:
    """
    Wysyła wiadomość do Groq AI i zwraca odpowiedź.
    Automatycznie zarządza historią konwersacji.
    """
    system = system_override or config.AI_PERSONA

    # Dodaj wiadomość użytkownika do historii
    _history[channel_id].append({"role": "user", "content": user_message})

    messages = [{"role": "system", "content": system}] + list(_history[channel_id])

    try:
        response = await client.chat.completions.create(
            model=config.GROQ_MODEL,
            messages=messages,
            max_tokens=1024,
            temperature=0.8,
        )
        reply = response.choices[0].message.content.strip()
        # Zapisz odpowiedź bota w historii
        _history[channel_id].append({"role": "assistant", "content": reply})
        return reply
    except Exception as e:
        err = str(e)
        if "rate_limit" in err.lower():
            return "⏳ Groq rate limit — poczekaj chwilę i spróbuj ponownie."
        elif "invalid_api_key" in err.lower():
            return "❌ Nieprawidłowy klucz API Groq. Sprawdź plik `.env`."
        else:
            return f"❌ Błąd AI: {err[:200]}"


async def ask_one_shot(prompt: str, system: str | None = None) -> str:
    """Jednorazowe zapytanie do AI bez historii (do komend jak roast, joke itd.)"""
    sys_msg = system or config.AI_PERSONA
    try:
        response = await client.chat.completions.create(
            model=config.GROQ_MODEL,
            messages=[
                {"role": "system", "content": sys_msg},
                {"role": "user",   "content": prompt},
            ],
            max_tokens=512,
            temperature=1.0,
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"❌ Błąd AI: {str(e)[:200]}"
