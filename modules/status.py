"""
modules/status.py
Automatyczna rotacja statusu Discord.
"""

from __future__ import annotations
import asyncio
import itertools
import discord
import config


_task: asyncio.Task | None = None
_enabled: bool = config.STATUS_ROTATION
_interval: int = config.STATUS_INTERVAL


def is_running() -> bool:
    return _task is not None and not _task.done()


def get_state() -> dict:
    return {"enabled": _enabled, "interval": _interval, "running": is_running()}


async def _rotation_loop(client: discord.Client) -> None:
    cycle = itertools.cycle(config.STATUSES)
    while True:
        activity_type_str, name = next(cycle)
        await _set_status(client, activity_type_str, name)
        await asyncio.sleep(_interval)


async def _set_status(client: discord.Client, activity_type: str, name: str) -> None:
    type_map = {
        "playing":   discord.ActivityType.playing,
        "watching":  discord.ActivityType.watching,
        "listening": discord.ActivityType.listening,
        "streaming": discord.ActivityType.streaming,
        "competing": discord.ActivityType.competing,
    }
    atype = type_map.get(activity_type.lower(), discord.ActivityType.playing)
    activity = discord.Activity(type=atype, name=name)
    await client.change_presence(activity=activity)


async def set_custom(client: discord.Client, text: str) -> None:
    """Ustawia niestandardowy status (custom activity)."""
    activity = discord.CustomActivity(name=text)
    await client.change_presence(activity=activity)


async def set_one(client: discord.Client, activity_type: str, name: str) -> None:
    """Ustawia konkretny status i pauzuje rotację."""
    global _task
    stop(_task)
    _task = None
    await _set_status(client, activity_type, name)


def start(client: discord.Client) -> None:
    """Startuje rotację statusów."""
    global _task, _enabled
    _enabled = True
    if not is_running():
        _task = asyncio.create_task(_rotation_loop(client))


def stop(task: asyncio.Task | None = None) -> None:
    """Zatrzymuje rotację statusów."""
    global _task, _enabled
    _enabled = False
    t = task or _task
    if t and not t.done():
        t.cancel()
    _task = None


def toggle(client: discord.Client) -> bool:
    """Przełącza rotację. Zwraca True jeśli włączona."""
    if is_running():
        stop()
        return False
    else:
        start(client)
        return True


def set_interval(seconds: int) -> None:
    global _interval
    _interval = max(10, seconds)
