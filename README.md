# Discord AI Self-Bot 🤖

Kompleksowy Discord self-bot z AI (Groq / LLaMA 3.3 70B) — hostowany na fps.ms.

---

## ⚡ Szybki start

### 1. Sklonuj / pobierz pliki

Skopiuj cały folder `discord-selfbot` na swój komputer.

### 2. Zainstaluj zależności

```bash
pip install -r requirements.txt
```

### 3. Skonfiguruj `.env` (tylko do lokalnego uruchamiania!)

> [!IMPORTANT]
> Plik `.env` jest **tylko do lokalnego testowania** na swoim komputerze.
> Na Railway / fps.ms / Bot-Hosting — **NIE wgrywaj `.env`** — tokeny ustawiasz w panelu platformy.
> Plik `.env` jest już w `.gitignore` — GitHub go nigdy nie zobaczy.

Skopiuj `.env.example` do `.env`:

```bash
cp .env.example .env
```

Następnie uzupełnij:

| Klucz | Jak zdobyć |
|---|---|
| `DISCORD_TOKEN` | Otwórz Discord w przeglądarce → F12 → Network → dowolny request → Headers → `Authorization` |
| `GROQ_API_KEY` | Zarejestruj się na [console.groq.com](https://console.groq.com) → API Keys → Create key |
| `OWNER_ID` | Włącz Tryb Dewelopera w Discordzie → PPM na swoim avatarze → Kopiuj ID użytkownika |

### 4. Uruchom lokalnie

```bash
python app.py
```

---

## 🚂 Hosting na Railway.app (ZALECANE — GitHub deploy)

> [!IMPORTANT]
> Na Railway **NIE używasz pliku `.env`** — tokeny wpisujesz bezpośrednio w panelu Railway.
> Dzięki temu możesz wgrać kod na **publiczne lub prywatne** repozytorium GitHub bez ryzyka.

### Krok po kroku:

**1.** Wgraj projekt na GitHub (najlepiej prywatne repo):
```bash
git init
git add .
# .env jest w .gitignore — nie zostanie wgrany!
git commit -m "Discord AI Self-Bot"
git remote add origin https://github.com/TWOJ_USERNAME/discord-selfbot.git
git push -u origin main
```

**2.** Wejdź na [railway.app](https://railway.app) → **New Project** → **Deploy from GitHub repo** → wybierz swoje repozytorium

**3.** Railway automatycznie wykryje Pythona i zainstaluje zależności z `requirements.txt`

**4.** Wejdź w **Settings → Variables** i dodaj zmienne:

| Nazwa | Wartość |
|---|---|
| `DISCORD_TOKEN` | twój token |
| `GROQ_API_KEY` | twój klucz Groq |
| `PREFIX` | `!` |
| `GROQ_MODEL` | `llama-3.3-70b-versatile` |
| `STATUS_ROTATION` | `true` |
| `STATUS_INTERVAL` | `300` |
| `OWNER_ID` | twoje Discord ID |

**5.** W **Settings → Deploy** ustaw start command na: `python app.py`

**6.** Railway automatycznie deployuje po każdym `git push` 🎉



---

## 🚀 Hosting na fps.ms

### Krok po kroku:

1. Wejdź na [fps.ms](https://fps.ms) i utwórz konto (free)
2. Utwórz nowy projekt → wybierz **Python**
3. Wgraj wszystkie pliki (lub połącz z GitHub)
4. Dodaj zmienne środowiskowe w panelu fps.ms:
   - `DISCORD_TOKEN` = twój token
   - `GROQ_API_KEY` = twój klucz Groq
   - `PREFIX` = `!`
   - `GROQ_MODEL` = `llama-3.3-70b-versatile`
   - `STATUS_ROTATION` = `true`
   - `STATUS_INTERVAL` = `300`
   - `OWNER_ID` = twoje ID
5. Upewnij się że `Procfile` istnieje (jest już dodany)
6. Deploy! Bot uruchomi się automatycznie.

---

## 📋 Lista komend

### 🤖 AI & Wyszukiwanie
| Komenda | Opis |
|---|---|
| `!ai <pytanie>` | Pyta AI (z historią konwersacji) |
| `!clearai` | Czyści historię AI dla kanału |
| `!translate <lang> <tekst>` | Tłumaczy (pl, en, de, fr, ru, ja, ...) |
| `!search <zapytanie>` | Szuka w internecie (DuckDuckGo + AI) |

### 🛡️ Moderacja
| Komenda | Opis |
|---|---|
| `!clear [n]` | Usuwa ostatnie N twoich wiadomości (domyślnie 10) |
| `!purge` | Usuwa wszystkie twoje komendy z prefiksem |

### 🔄 Status
| Komenda | Opis |
|---|---|
| `!status <tekst>` | Ustawia status |
| `!status playing/watching/listening <tekst>` | Ustawia typ statusu |
| `!autostatus` | Włącza/wyłącza rotację statusów |
| `!statusinterval <s>` | Zmienia interwał rotacji (sekundy) |

### 🔁 Auto-Responder
| Komenda | Opis |
|---|---|
| `!ar add <trigger> <odpowiedź>` | Dodaje auto-odpowiedź |
| `!ar remove <id>` | Usuwa regułę |
| `!ar list` | Lista aktywnych reguł |

**Wildcards**: `!ar add *siema* Hej hej!` — odpowie na każdą wiadomość zawierającą "siema"

### 🎭 Fun (AI)
| Komenda | Opis |
|---|---|
| `!roast [cel]` | AI roastuje |
| `!rizz [osoba]` | AI generuje pickup line |
| `!joke [temat]` | AI opowiada żart |
| `!copypasta <temat>` | AI pisze copypastę |
| `!compliment <ktoś>` | AI komplementuje |
| `!horoscope <znak>` | AI pisze horoskop |
| `!advice <problem>` | AI daje (absurdalne) porady |
| `!poem <temat>` | AI pisze wiersz |

### 🎲 Fun (Lokalne)
| Komenda | Opis |
|---|---|
| `!8ball <pytanie>` | Magic 8-ball 🎱 |
| `!mock <tekst>` | mOcKuJe TeKsT |
| `!aesthetic <tekst>` | Ａｅｓｔｈｅｔｉｃ ｔｅｘｔ |
| `!zalgo <tekst>` | Z̴͎̈a̴͍͘l̷͚̓g̴͚̿o̵͎̓ effect |
| `!coinflip` | Rzut monetą |
| `!dice [k]` | Rzut kością (np. `!dice 20` = k20) |
| `!rate <coś>` | Ocenia cokolwiek /10 |

---

## ⚙️ Konfiguracja AI auto-kanałów

W `.env` ustaw `AI_CHANNELS` na ID kanałów oddzielone przecinkami:
```
AI_CHANNELS=123456789,987654321
```
Bot będzie tam automatycznie odpowiadał na każdą Twoją wiadomość.

Lub `AI_CHANNELS=ALL` żeby odpowiadał wszędzie.

---

## ⚠️ Disclaimer

> Self-boty naruszają Terms of Service Discorda. Korzystaj na własne ryzyko i najlepiej na konto testowym. Autor nie odpowiada za zbanowanie konta.

---

## 🔗 Linki

- [Groq Console](https://console.groq.com) — darmowe API key
- [fps.ms](https://fps.ms) — darmowy hosting
- [discord.py-self](https://github.com/dolfies/discord.py-self) — biblioteka self-bota
