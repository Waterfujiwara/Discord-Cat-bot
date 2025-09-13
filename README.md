# Discord Cat Bot 🐱

A simple Discord bot that sends you random cat pictures using [The Cat API](https://thecatapi.com/).

## Features
- Responds to `!cat` with a random cat image 🐾
- Uses environment variables to keep your tokens safe
- Built with [discord.py](https://discordpy.readthedocs.io/)

---

## Setup

### 1. Clone the Repository
```bash
git clone https://github.com/Waterfujiwara/Discord-Cat-bot.git
cd Discord-Cat-bot
python -m venv .venv
source .venv/bin/activate   # Linux / Mac
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
If you don’t have requirements.txt yet, generate it with: pip freeze > requirements.txt
Create a file named .env in the project root and add your tokens: DISCORD_TOKEN=your_discord_bot_token_here
CAT_API_KEY=your_cat_api_key_here
Run the Bot: python cat_bot_discord.py
Usage, In any Discord server where your bot is added, type: !cat

Notes

Make sure your bot has the Message Content Intent enabled in the Discord Developer Portal
You need a Cat API key
The .env file must be in the same directory as cat_bot_discord.py.
