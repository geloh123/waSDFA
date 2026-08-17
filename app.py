"""
bot.py — Discord AI Self-Bot
Glowny plik bota. Uruchom: python bot.py
"""

from __future__ import annotations
import sys
import io
# Wymuszenie UTF-8 na stdout (fix dla Windows cp1252)
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

import asyncio
import discord
import config
from modules import ai_chat, auto_responder, moderation, status as status_mod
from modules import translator, web_search, fun

# ─── Klient ───────────────────────────────────────────────────────────────────
client = discord.Client()

# ─── Startup ──────────────────────────────────────────────────────────────────
@client.event
async def on_ready():
    print(f"╔══════════════════════════════════════╗")
    print(f"║   Discord AI Self-Bot  ✅  ONLINE     ║")
    print(f"╠══════════════════════════════════════╣")
    print(f"║  Zalogowano jako: {client.user}".ljust(39) + "║")
    print(f"║  Prefix: {config.PREFIX}".ljust(39) + "║")
    print(f"║  Model AI: {config.GROQ_MODEL}".ljust(39) + "║")
    print(f"╚══════════════════════════════════════╝")

    auto_responder.load()

    if config.STATUS_ROTATION:
        status_mod.start(client)
        print("  [✓] Rotacja statusów uruchomiona")

    print("  [✓] Auto-responder załadowany")
    print("  [✓] Bot gotowy! Wpisz !help po listę komend.")


# ─── Wiadomości ───────────────────────────────────────────────────────────────
@client.event
async def on_message(message: discord.Message):
    # Ignoruj innych użytkowników
    if message.author.id != client.user.id:
        # Sprawdź auto-responder
        guild_id = message.guild.id if message.guild else None
        ar_response = auto_responder.match(message.content, guild_id)
        if ar_response:
            await message.channel.send(ar_response)
        return

    content = message.content.strip()
    if not content:
        return

    # ─── Komendy ──────────────────────────────────────────────────────────────
    if content.startswith(config.PREFIX):
        await handle_command(message, content[len(config.PREFIX):].strip())
        return

    # ─── AI auto-kanały ───────────────────────────────────────────────────────
    channel_id = message.channel.id
    if config.AI_CHANNELS == "ALL" or channel_id in config.AI_CHANNELS:
        if not content.startswith(config.PREFIX):
            async with message.channel.typing():
                reply = await ai_chat.ask(channel_id, content)
            sent = await message.channel.send(reply)
            if config.AUTO_DELETE_AFTER:
                await moderation.schedule_delete(sent, config.AUTO_DELETE_AFTER)


# ─── Handler komend ───────────────────────────────────────────────────────────
async def handle_command(message: discord.Message, cmd_line: str):
    parts  = cmd_line.split(None, 1)
    cmd    = parts[0].lower() if parts else ""
    args   = parts[1].strip() if len(parts) > 1 else ""
    ch     = message.channel
    cid    = ch.id

    # ── Usuwa komendę jeśli auto-delete włączone ───────────────────────────
    if config.AUTO_DELETE_AFTER:
        asyncio.create_task(moderation.schedule_delete(message, 0))

    # ─────────────────────────────────────────────────────────────────────────
    #  AI CHAT
    # ─────────────────────────────────────────────────────────────────────────
    if cmd == "ai":
        if not args:
            return await ch.send("❓ Użycie: `!ai <pytanie>`")
        async with ch.typing():
            reply = await ai_chat.ask(cid, args)
        sent = await ch.send(reply)
        if config.AUTO_DELETE_AFTER:
            await moderation.schedule_delete(sent, config.AUTO_DELETE_AFTER)

    elif cmd == "clearai":
        ai_chat.clear_history(cid)
        sent = await ch.send("🧹 Historia AI dla tego kanału wyczyszczona.")
        await moderation.schedule_delete(sent, 5)

    # ─────────────────────────────────────────────────────────────────────────
    #  TRANSLATE
    # ─────────────────────────────────────────────────────────────────────────
    elif cmd == "translate" or cmd == "tl":
        parts2 = args.split(None, 1)
        if len(parts2) < 2:
            return await ch.send("❓ Użycie: `!translate <lang> <tekst>`\nPrzykład: `!translate pl Hello world`")
        lang, text = parts2[0], parts2[1]
        async with ch.typing():
            result = await translator.translate(text, lang)
        await ch.send(f"🌐 **{translator.resolve_language(lang)}**: {result}")

    # ─────────────────────────────────────────────────────────────────────────
    #  SEARCH
    # ─────────────────────────────────────────────────────────────────────────
    elif cmd == "search" or cmd == "s":
        if not args:
            return await ch.send("❓ Użycie: `!search <zapytanie>`")
        async with ch.typing():
            result = await web_search.search_and_summarize(args)
        await ch.send(result)

    # ─────────────────────────────────────────────────────────────────────────
    #  MODERATION
    # ─────────────────────────────────────────────────────────────────────────
    elif cmd == "clear":
        n = 10
        if args.isdigit():
            n = min(int(args), 100)
        deleted = await moderation.delete_last_n(ch, client.user.id, n)
        sent = await ch.send(f"🗑️ Usunięto **{deleted}** twoich wiadomości.")
        await moderation.schedule_delete(sent, 4)

    elif cmd == "purge":
        deleted = await moderation.purge_commands(ch, client.user.id, config.PREFIX, limit=200)
        sent = await ch.send(f"🗑️ Usunięto **{deleted}** komend.")
        await moderation.schedule_delete(sent, 4)

    # ─────────────────────────────────────────────────────────────────────────
    #  STATUS
    # ─────────────────────────────────────────────────────────────────────────
    elif cmd == "status":
        if not args:
            return await ch.send("❓ Użycie: `!status <tekst>` lub `!status playing <tekst>`")
        parts2 = args.split(None, 1)
        type_keywords = {"playing", "watching", "listening", "streaming", "competing"}
        if parts2[0].lower() in type_keywords and len(parts2) > 1:
            await status_mod.set_one(client, parts2[0], parts2[1])
            sent = await ch.send(f"✅ Status ustawiony: **{parts2[0]}** {parts2[1]}")
        else:
            await status_mod.set_custom(client, args)
            sent = await ch.send(f"✅ Status ustawiony: **{args}**")
        await moderation.schedule_delete(sent, 5)

    elif cmd == "autostatus":
        enabled = status_mod.toggle(client)
        state = "włączona ✅" if enabled else "wyłączona ❌"
        sent = await ch.send(f"🔄 Rotacja statusów {state}")
        await moderation.schedule_delete(sent, 5)

    elif cmd == "statusinterval":
        if args.isdigit():
            status_mod.set_interval(int(args))
            sent = await ch.send(f"⏱️ Interwał statusu ustawiony na **{args}s**")
            await moderation.schedule_delete(sent, 5)
        else:
            await ch.send("❓ Użycie: `!statusinterval <sekundy>`")

    # ─────────────────────────────────────────────────────────────────────────
    #  AUTO-RESPONDER
    # ─────────────────────────────────────────────────────────────────────────
    elif cmd == "ar":
        parts2 = args.split(None, 2)
        sub = parts2[0].lower() if parts2 else ""

        if sub == "add":
            if len(parts2) < 3:
                return await ch.send("❓ Użycie: `!ar add <trigger> <odpowiedź>`\nWildcards: `*słowo*` pasuje do każdej wiadomości zawierającej 'słowo'")
            trigger, response = parts2[1], parts2[2]
            guild_id = message.guild.id if message.guild else None
            new_id = auto_responder.add(trigger, response, guild_id)
            await ch.send(f"✅ Auto-odpowiedź dodana! ID: `{new_id}`\nTrigger: `{trigger}` → `{response}`")

        elif sub == "remove" or sub == "del":
            if len(parts2) < 2 or not parts2[1].isdigit():
                return await ch.send("❓ Użycie: `!ar remove <id>`")
            rule_id = int(parts2[1])
            if auto_responder.remove(rule_id):
                await ch.send(f"✅ Reguła `{rule_id}` usunięta.")
            else:
                await ch.send(f"❌ Reguła `{rule_id}` nie istnieje.")

        elif sub == "list":
            guild_id = message.guild.id if message.guild else None
            rules = auto_responder.list_rules(guild_id)
            if not rules:
                await ch.send("📋 Brak auto-odpowiedzi.")
            else:
                lines = [f"`{r['id']}` | `{r['trigger']}` → `{r['response'][:50]}`" for r in rules]
                await ch.send("📋 **Auto-odpowiedzi:**\n" + "\n".join(lines))
        else:
            await ch.send(
                "**Auto-responder:**\n"
                f"`{config.PREFIX}ar add <trigger> <odpowiedź>` — dodaj regułę\n"
                f"`{config.PREFIX}ar remove <id>` — usuń regułę\n"
                f"`{config.PREFIX}ar list` — lista reguł\n\n"
                "💡 Wildcards: `*słowo*` pasuje do wiadomości zawierających 'słowo'"
            )

    # ─────────────────────────────────────────────────────────────────────────
    #  FUN — AI
    # ─────────────────────────────────────────────────────────────────────────
    elif cmd == "roast":
        target = args or "nobody in particular"
        async with ch.typing():
            result = await fun.roast(target)
        await ch.send(f"🔥 {result}")

    elif cmd == "rizz":
        async with ch.typing():
            result = await fun.rizz(args)
        await ch.send(f"😎 {result}")

    elif cmd == "joke":
        async with ch.typing():
            result = await fun.joke(args)
        await ch.send(f"😂 {result}")

    elif cmd == "copypasta":
        if not args:
            return await ch.send("❓ Użycie: `!copypasta <temat>`")
        async with ch.typing():
            result = await fun.copypasta(args)
        await ch.send(result)

    elif cmd == "compliment":
        target = args or "this person"
        async with ch.typing():
            result = await fun.compliment(target)
        await ch.send(f"💝 {result}")

    elif cmd == "horoscope" or cmd == "horoskop":
        if not args:
            return await ch.send("❓ Użycie: `!horoscope <znak>` (np. `!horoscope Byk`)")
        async with ch.typing():
            result = await fun.horoscope(args)
        await ch.send(f"⭐ **Horoskop dla {args}:**\n{result}")

    elif cmd == "advice":
        if not args:
            return await ch.send("❓ Użycie: `!advice <problem>`")
        async with ch.typing():
            result = await fun.advice(args)
        await ch.send(f"🧠 **Porada życiowa:**\n{result}")

    elif cmd == "poem" or cmd == "wiersz":
        if not args:
            return await ch.send("❓ Użycie: `!poem <temat>`")
        async with ch.typing():
            result = await fun.poem(args)
        await ch.send(f"📜 {result}")

    # ─────────────────────────────────────────────────────────────────────────
    #  FUN — LOKALNE
    # ─────────────────────────────────────────────────────────────────────────
    elif cmd == "8ball":
        if not args:
            return await ch.send("❓ Użycie: `!8ball <pytanie>`")
        await ch.send(fun.eightball(args))

    elif cmd == "mock":
        if not args:
            return await ch.send("❓ Użycie: `!mock <tekst>`")
        await ch.send(fun.mock_text(args))

    elif cmd == "aesthetic" or cmd == "ae":
        if not args:
            return await ch.send("❓ Użycie: `!aesthetic <tekst>`")
        await ch.send(fun.aesthetic_text(args))

    elif cmd == "zalgo":
        if not args:
            return await ch.send("❓ Użycie: `!zalgo <tekst>`")
        await ch.send(fun.zalgo_text(args))

    elif cmd == "coinflip" or cmd == "coin":
        await ch.send(fun.coinflip())

    elif cmd == "dice" or cmd == "roll":
        sides = 6
        if args.isdigit():
            sides = int(args)
        await ch.send(fun.dice(sides))

    elif cmd == "rate":
        if not args:
            return await ch.send("❓ Użycie: `!rate <cokolwiek>`")
        await ch.send(fun.rate(args))

    # ─────────────────────────────────────────────────────────────────────────
    #  HELP
    # ─────────────────────────────────────────────────────────────────────────
    elif cmd == "help":
        p = config.PREFIX
        help_text = f"""```
╔══════════════════ DISCORD AI SELF-BOT ══════════════════╗
║  AI & Search                                            ║
║  {p}ai <pytanie>          — Pyta AI (z historią)          ║
║  {p}clearai               — Czyści historię AI            ║
║  {p}translate <lang> <t>  — Tłumaczy tekst (pl/en/de...) ║
║  {p}search <zapytanie>    — Szuka w internecie (DDG+AI)   ║
╠═════════════════════════════════════════════════════════╣
║  Moderacja                                              ║
║  {p}clear [n]             — Usuwa ostatnie N wiadomości   ║
║  {p}purge                 — Usuwa komendy ({p}...)         ║
╠═════════════════════════════════════════════════════════╣
║  Status                                                 ║
║  {p}status <tekst>        — Ustawia status                ║
║  {p}autostatus            — Włącza/wyłącza rotację        ║
║  {p}statusinterval <s>    — Zmienia interwał              ║
╠═════════════════════════════════════════════════════════╣
║  Auto-responder                                         ║
║  {p}ar add <trigger> <r>  — Dodaje auto-odpowiedź         ║
║  {p}ar remove <id>        — Usuwa regułę                  ║
║  {p}ar list               — Lista reguł                   ║
╠═════════════════════════════════════════════════════════╣
║  Fun (AI)                                               ║
║  {p}roast [cel]           — AI roastuje                   ║
║  {p}rizz [osoba]          — AI generuje rizz              ║
║  {p}joke [temat]          — AI opowiada żart              ║
║  {p}copypasta <temat>     — AI pisze copypastę            ║
║  {p}compliment <ktoś>     — AI komplementuje              ║
║  {p}horoscope <znak>      — AI pisze horoskop             ║
║  {p}advice <problem>      — AI daje (złe) porady          ║
║  {p}poem <temat>          — AI pisze wiersz               ║
╠═════════════════════════════════════════════════════════╣
║  Fun (Lokalne)                                          ║
║  {p}8ball <pytanie>       — Magic 8-ball 🎱               ║
║  {p}mock <tekst>          — mOcKuJe TeKsT                 ║
║  {p}aesthetic <tekst>     — Ａｅｓｔｈｅｔｉｃ          ║
║  {p}zalgo <tekst>         — Z̴͎̈a̴͍͘l̷͚̓g̴͚̿o̵͎̓              ║
║  {p}coinflip              — Rzut monetą                   ║
║  {p}dice [k]              — Rzut kością (domyślnie k6)    ║
║  {p}rate <coś>            — Ocenia cokolwiek              ║
╚═════════════════════════════════════════════════════════╝
```"""
        await ch.send(help_text)

    # ─────────────────────────────────────────────────────────────────────────
    #  NIEZNANA KOMENDA
    # ─────────────────────────────────────────────────────────────────────────
    elif cmd:
        sent = await ch.send(f"❓ Nieznana komenda `{config.PREFIX}{cmd}`. Wpisz `{config.PREFIX}help` po pomoc.")
        await moderation.schedule_delete(sent, 5)


# ─── Main ─────────────────────────────────────────────────────────────────────
def main():
    if not config.TOKEN:
        print("[ERROR] Brak DISCORD_TOKEN w pliku .env!")
        sys.exit(1)
    if not config.GROQ_KEY:
        print("[ERROR] Brak GROQ_API_KEY w pliku .env!")
        sys.exit(1)

    print("[*] Uruchamianie Discord AI Self-Bot...")
    client.run(config.TOKEN, log_handler=None)


if __name__ == "__main__":
    main()
