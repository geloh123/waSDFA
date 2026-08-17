"""
modules/auto_responder.py
Auto-odpowiedzi na słowa kluczowe — konfigurowalny, z wildcards.
"""

from __future__ import annotations
import json
import fnmatch
import os
import config

_responses: list[dict] = []


def _load() -> None:
    global _responses
    if not os.path.exists(config.AUTO_RESPONSES_FILE):
        _responses = []
        return
    try:
        with open(config.AUTO_RESPONSES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            _responses = data.get("responses", [])
    except Exception:
        _responses = []


def _save() -> None:
    os.makedirs(config.DATA_DIR, exist_ok=True)
    with open(config.AUTO_RESPONSES_FILE, "w", encoding="utf-8") as f:
        json.dump({"responses": _responses}, f, ensure_ascii=False, indent=2)


def load() -> None:
    _load()


def add(trigger: str, response: str, guild_id: int | None = None) -> int:
    """Dodaje nową regułę. Zwraca ID nowej reguły."""
    new_id = max((r["id"] for r in _responses), default=0) + 1
    _responses.append({
        "id":       new_id,
        "trigger":  trigger.lower(),
        "response": response,
        "guild_id": guild_id,  # None = globalna
    })
    _save()
    return new_id


def remove(rule_id: int) -> bool:
    """Usuwa regułę po ID. Zwraca True jeśli udało się usunąć."""
    global _responses
    before = len(_responses)
    _responses = [r for r in _responses if r["id"] != rule_id]
    if len(_responses) < before:
        _save()
        return True
    return False


def list_rules(guild_id: int | None = None) -> list[dict]:
    """Zwraca reguły globalne i opcjonalnie dla konkretnego serwera."""
    return [r for r in _responses if r["guild_id"] is None or r["guild_id"] == guild_id]


def match(message: str, guild_id: int | None = None) -> str | None:
    """
    Sprawdza czy wiadomość pasuje do jakiejś reguły.
    Obsługuje wildcards (*, ?). Zwraca odpowiedź lub None.
    """
    msg_lower = message.lower()
    for rule in _responses:
        if rule["guild_id"] is not None and rule["guild_id"] != guild_id:
            continue
        trigger = rule["trigger"]
        # Wildcard match
        if fnmatch.fnmatch(msg_lower, trigger):
            return rule["response"]
        # Zawiera trigger (bez wildcards)
        if "*" not in trigger and "?" not in trigger and trigger in msg_lower:
            return rule["response"]
    return None
