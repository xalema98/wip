import discord
from discord import app_commands
from typing import Optional
from dotenv import load_dotenv, dotenv_values
import os

load_dotenv()

TOKEN = os.getenv("TOKEN")
print(TOKEN)
GUILD_ID = "1392591741558984898"

intents = discord.Intents.default()

class MyClient(discord.Client):
    def __init__(self):
        super().__init__(intents=intents)
        self.tree = app_commands.CommandTree(self)
    async def setup_hook(self):
        guild = discord.Object(id=GUILD_ID)
        self.tree.copy_global_to(guild=guild)
        await self.tree.sync(guild=guild)
        print(f"Comandi sincronizzati per il server: {GUILD_ID}")

client = MyClient()
@client.event
async def on_ready():
    print(f"loggato come {client.user}")

@client.event
async def on_member_join():
    print("ciao")

client.run(TOKEN)