"""
modules/fun.py
Śmieszne komendy — roast, rizz, joke, copypasta, mock, aesthetic itd.
"""

from __future__ import annotations
import random
from modules import ai_chat

# ─── Śmieszne AI komendy ──────────────────────────────────────────────────────

async def roast(target: str) -> str:
    """AI roastuje podaną osobę/temat."""
    prompt = (
        f"Give me a savage, funny, creative roast about: \"{target}\". "
        f"Keep it funny but not genuinely hurtful. Max 3 sentences."
    )
    return await ai_chat.ask_one_shot(prompt)


async def rizz(target: str = "") -> str:
    """AI generuje pickup line / rizz."""
    if target:
        prompt = f"Generate a smooth, clever pickup line for someone named or described as: \"{target}\". Be creative and funny."
    else:
        prompt = "Generate a smooth, clever, funny pickup line. Be creative."
    return await ai_chat.ask_one_shot(prompt)


async def joke(topic: str = "") -> str:
    """AI opowiada żart."""
    if topic:
        prompt = f"Tell me a funny joke about: \"{topic}\". Make it clever."
    else:
        prompt = "Tell me a random funny joke. Make it clever and unexpected."
    return await ai_chat.ask_one_shot(prompt)


async def copypasta(topic: str) -> str:
    """AI generuje copypastę na dany temat."""
    prompt = (
        f"Write a funny internet copypasta about: \"{topic}\". "
        f"Make it dramatic, over-the-top, and funny. Use internet culture style. "
        f"Around 5-8 sentences."
    )
    return await ai_chat.ask_one_shot(prompt)


async def compliment(target: str) -> str:
    """AI komplementuje kogoś."""
    prompt = f"Give a genuine, warm, and slightly funny compliment to: \"{target}\"."
    return await ai_chat.ask_one_shot(prompt)


async def horoscope(sign: str) -> str:
    """AI generuje śmieszny horoskop."""
    prompt = (
        f"Write a funny, slightly absurd horoscope for {sign}. "
        f"Mix real-sounding astrology with ridiculous predictions. 3-4 sentences."
    )
    return await ai_chat.ask_one_shot(prompt)


async def advice(problem: str) -> str:
    """AI daje absurdalne porady."""
    prompt = (
        f"Give hilariously bad life advice for this problem: \"{problem}\". "
        f"Sound confident but give terrible advice. 2-3 sentences."
    )
    return await ai_chat.ask_one_shot(prompt)


async def poem(topic: str) -> str:
    """AI pisze krótki wiersz."""
    prompt = f"Write a short, creative poem (4-8 lines) about: \"{topic}\"."
    return await ai_chat.ask_one_shot(prompt)


# ─── Lokalne komendy (bez AI) ─────────────────────────────────────────────────

EIGHTBALL_RESPONSES = [
    "✅ Tak, zdecydowanie.",
    "✅ Bez wątpienia.",
    "✅ Możesz na to liczyć.",
    "✅ Tak jak ja to widzę.",
    "✅ Najprawdopodobniej.",
    "🔮 Znaki wskazują na tak.",
    "🔮 Odpowiedź jest niejasna, spróbuj ponownie.",
    "🔮 Lepiej nie mów ci teraz.",
    "🔮 Nie mogę teraz przepowiedzieć.",
    "🔮 Skup się i zapytaj ponownie.",
    "❌ Nie licz na to.",
    "❌ Moja odpowiedź brzmi nie.",
    "❌ Moje źródła mówią nie.",
    "❌ Perspektywy nie wyglądają dobrze.",
    "❌ Bardzo wątpliwe.",
]


def eightball(question: str) -> str:
    return f"🎱 *{question}*\n\n{random.choice(EIGHTBALL_RESPONSES)}"


def mock_text(text: str) -> str:
    """AlTeRnAtInG cAsE"""
    result = []
    upper = True
    for ch in text:
        if ch.isalpha():
            result.append(ch.upper() if upper else ch.lower())
            upper = not upper
        else:
            result.append(ch)
    return "".join(result)


def aesthetic_text(text: str) -> str:
    """Ｆｕｌｌｗｉｄｔｈ ａｅｓｔｈｅｔｉｃ ｔｅｘｔ"""
    result = []
    for ch in text:
        if '!' <= ch <= '~':
            result.append(chr(ord(ch) - ord('!') + ord('！')))
        elif ch == ' ':
            result.append('　')
        else:
            result.append(ch)
    return "".join(result)


def zalgo_text(text: str, intensity: int = 2) -> str:
    """Z͎̫͓͟A̡͎̮͝L̤͚G̦̫O text"""
    zalgo_up = [
        '\u030d', '\u030e', '\u0304', '\u0305', '\u033f', '\u0311', '\u0306',
        '\u0310', '\u0352', '\u0357', '\u0351', '\u0307', '\u0308', '\u030a',
        '\u0342', '\u0343', '\u0344', '\u034a', '\u034b', '\u034c', '\u0303',
        '\u0302', '\u030c', '\u0350', '\u0300', '\u0301', '\u030b', '\u030f',
    ]
    result = []
    for ch in text:
        result.append(ch)
        if ch != ' ':
            count = random.randint(1, intensity)
            result.extend(random.choices(zalgo_up, k=count))
    return "".join(result)


COIN_SIDES = ["🪙 **Orzeł!**", "🪙 **Reszka!**"]

def coinflip() -> str:
    return random.choice(COIN_SIDES)


def dice(sides: int = 6) -> str:
    sides = max(2, min(sides, 1000))
    result = random.randint(1, sides)
    return f"🎲 Rzuciłeś k{sides}: **{result}**"


def rate(thing: str) -> str:
    score = (sum(ord(c) for c in thing.lower()) % 11)
    bar = "█" * score + "░" * (10 - score)
    return f"📊 **{thing}**: {score}/10\n`{bar}`"
