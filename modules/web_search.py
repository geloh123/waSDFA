"""
modules/web_search.py
Wyszukiwanie w internecie przez DuckDuckGo (darmowe, bez API key).
AI summaryzuje wyniki.
"""

from __future__ import annotations
from duckduckgo_search import DDGS
from modules import ai_chat


def _raw_search(query: str, max_results: int = 5) -> list[dict]:
    """Wykonuje wyszukiwanie DuckDuckGo i zwraca surowe wyniki."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        return results
    except Exception as e:
        return [{"title": "Błąd", "body": str(e), "href": ""}]


def _format_results(results: list[dict]) -> str:
    """Formatuje wyniki do czytelnego tekstu dla AI."""
    lines = []
    for i, r in enumerate(results, 1):
        title = r.get("title", "Brak tytułu")
        body  = r.get("body",  "")[:400]
        url   = r.get("href",  "")
        lines.append(f"{i}. **{title}**\n   {body}\n   🔗 {url}")
    return "\n\n".join(lines)


async def search_and_summarize(query: str) -> str:
    """
    Wyszukuje w DuckDuckGo i zwraca summary od AI.
    """
    results = _raw_search(query, max_results=5)
    if not results:
        return "❌ Brak wyników dla tego zapytania."

    formatted = _format_results(results)

    system = (
        "You are a helpful search assistant. "
        "Given web search results, provide a concise, accurate summary in the same language as the query. "
        "Include key facts and mention sources where relevant. Be brief but complete."
    )
    prompt = (
        f"Search query: \"{query}\"\n\n"
        f"Search results:\n{formatted}\n\n"
        f"Please summarize these results in a helpful way."
    )

    summary = await ai_chat.ask_one_shot(prompt, system=system)
    return f"🔍 **{query}**\n\n{summary}\n\n*via DuckDuckGo*"
