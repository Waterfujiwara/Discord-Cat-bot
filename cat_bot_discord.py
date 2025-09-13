import discord
import requests
import os
from pathlib import Path

env_file = Path(__file__).parent / ".env"
print("Does .env exist?", env_file.exists())

# Load environment variables from .env (using python-dotenv if available, otherwise a simple parser)
def _load_env(path: Path) -> None:
    try:
        from dotenv import load_dotenv  # type: ignore
        load_dotenv(dotenv_path=path)
    except Exception:
        if path.exists():
            with open(path) as f:
                for raw in f:
                    line = raw.strip()
                    if not line or line.startswith("#") or "=" not in line:
                        continue
                    key, val = line.split("=", 1)
                    key = key.strip()
                    val = val.strip().strip('"').strip("'")
                    os.environ.setdefault(key, val)

_load_env(env_file)

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
CAT_API_KEY = os.getenv("CAT_API_KEY")
print("DISCORD_TOKEN loaded:", bool(DISCORD_TOKEN))
print("CAT_API_KEY loaded:", bool(CAT_API_KEY))

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.lower() == "!cat":
        headers = {"x-api-key": CAT_API_KEY}
        response = requests.get("https://api.thecatapi.com/v1/images/search", headers=headers)

        if response.status_code == 200:
            data = response.json()
            cat_url = data[0]["url"]

            # Download the image so we can send it as a file
            img_data = requests.get(cat_url).content
            file_name = "cat.jpg"

            with open(file_name, "wb") as handler:
                handler.write(img_data)

            await message.channel.send(file=discord.File(file_name))

            # Clean up the file after sending
            os.remove(file_name)
        else:
            await message.channel.send("Couldn't fetch a cat 😿")

if not DISCORD_TOKEN:
    raise RuntimeError("DISCORD_TOKEN is missing or empty. Ensure it is set in the .env file or exported in the environment.")
client.run(DISCORD_TOKEN)
