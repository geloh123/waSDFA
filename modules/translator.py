"""
modules/translator.py
Tłumaczenie przez Groq AI — obsługa dowolnego języka.
"""

from __future__ import annotations
from modules import ai_chat

# Mapowanie skrótów na pełne nazwy języków
LANGUAGE_MAP = {
    "pl": "Polish",       "en": "English",      "de": "German",
    "fr": "French",       "es": "Spanish",      "it": "Italian",
    "ru": "Russian",      "uk": "Ukrainian",    "ja": "Japanese",
    "zh": "Chinese",      "ko": "Korean",       "pt": "Portuguese",
    "nl": "Dutch",        "sv": "Swedish",      "no": "Norwegian",
    "fi": "Finnish",      "tr": "Turkish",      "ar": "Arabic",
    "hi": "Hindi",        "cs": "Czech",        "sk": "Slovak",
    "hu": "Hungarian",    "ro": "Romanian",     "el": "Greek",
}


def resolve_language(lang: str) -> str:
    """Zamienia skrót (np. 'pl') na nazwę języka (np. 'Polish')."""
    return LANGUAGE_MAP.get(lang.lower(), lang.capitalize())


async def translate(text: str, target_lang: str) -> str:
    """
    Tłumaczy tekst na podany język za pomocą AI.
    target_lang może być skrótem ('pl') lub pełną nazwą ('Polish').
    """
    lang_name = resolve_language(target_lang)

    system = (
        "You are a professional translator. "
        "Translate the given text accurately to the target language. "
        "Return ONLY the translated text, nothing else — no explanations, no notes."
    )
    prompt = f"Translate the following text to {lang_name}:\n\n{text}"

    return await ai_chat.ask_one_shot(prompt, system=system)
