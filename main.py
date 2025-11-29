import os
import discord

TOKEN = os.getenv("DISCORD_TOKEN")
CHANNEL_ID = int(os.getenv("VOICE_CHANNEL_ID"))

client = discord.Client(intents=discord.Intents.default())

@client.event
async def on_ready():
    print("Bot logged in as:", client.user)
    channel = client.get_channel(CHANNEL_ID)
    print("Found channel:", channel)

client.run(TOKEN)
