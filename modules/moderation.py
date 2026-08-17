"""
modules/moderation.py
Moderacja własnego chatu — auto-delete, throttle itp.
"""

from __future__ import annotations
import asyncio
import discord
import config


async def schedule_delete(message: discord.Message, delay: int) -> None:
    """Usuwa własną wiadomość po podanym czasie (sekundy)."""
    if delay <= 0:
        return
    await asyncio.sleep(delay)
    try:
        await message.delete()
    except (discord.NotFound, discord.Forbidden, discord.HTTPException):
        pass


async def delete_last_n(channel: discord.TextChannel | discord.DMChannel,
                        author_id: int,
                        n: int = 10) -> int:
    """
    Usuwa ostatnie N wiadomości wysłanych przez użytkownika w danym kanale.
    Zwraca liczbę faktycznie usuniętych wiadomości.
    """
    deleted = 0
    async for msg in channel.history(limit=200):
        if deleted >= n:
            break
        if msg.author.id == author_id:
            try:
                await msg.delete()
                deleted += 1
                await asyncio.sleep(0.5)  # Rate limit safety
            except (discord.NotFound, discord.Forbidden, discord.HTTPException):
                pass
    return deleted


async def purge_commands(channel: discord.TextChannel | discord.DMChannel,
                         author_id: int,
                         prefix: str,
                         limit: int = 100) -> int:
    """
    Usuwa wiadomości zaczynające się od prefixu (np. !ai) wysłane przez użytkownika.
    """
    deleted = 0
    async for msg in channel.history(limit=limit):
        if msg.author.id == author_id and msg.content.startswith(prefix):
            try:
                await msg.delete()
                deleted += 1
                await asyncio.sleep(0.5)
            except (discord.NotFound, discord.Forbidden, discord.HTTPException):
                pass
    return deleted
