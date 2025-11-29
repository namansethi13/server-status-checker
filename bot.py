import discord
import asyncio
from config import DISCORD_TOKEN, VOICE_CHANNEL_ID, HEALTH_URL, CHECK_INTERVAL
from health_checker import is_healthy

intents = discord.Intents.default()
client = discord.Client(intents=intents)

async def status_loop():
    await client.wait_until_ready()

    channel = client.get_channel(VOICE_CHANNEL_ID)
    if channel is None:
        print("❌ Invalid channel ID or bot missing permissions.")
        return

    while True:
        healthy = is_healthy(HEALTH_URL)

        new_name = f"Server Status {'🟢' if healthy else '🔴'}"

        if channel.name != new_name:
            await channel.edit(name=new_name)
            print(f"Updated channel name → {new_name}")

        await asyncio.sleep(CHECK_INTERVAL)

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    client.loop.create_task(status_loop())

client.run(DISCORD_TOKEN)
