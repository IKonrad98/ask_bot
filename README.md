# ask_bot

Telegram bot that generates conversation questions in three modes:

- **I've never...** — personal experience questions
- **Random question** — questions across art, culture, travel, science and sport
- **For two** — 150 questions for two people

Built with Python and Aiogram 2.x. Question banks are JSON files.

## Run

1. Create a bot with [@BotFather](https://t.me/BotFather) and copy the token.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set the token:

```powershell
$env:BOT_TOKEN="123456:ABC-DEF"
```

```bash
export BOT_TOKEN="123456:ABC-DEF"
```

4. Start:

```bash
python main_ask_bot.py
```

## Structure

- `main_ask_bot.py` — entry point and message handlers
- `database/` — question banks (JSON) and loaders
- `markups/` — reply keyboards

## Notes

The bot uses Aiogram 2.x (`executor.start_polling`). For Aiogram 3.x the entry point would need to be rewritten.
