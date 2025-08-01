import asyncio
from pyrogram import Client, filters
from pytgcalls import PyTgCalls, idle
from pytgcalls.types.input_stream import InputStream, AudioPiped
from yt_dlp import YoutubeDL
from youtube_search import YoutubeSearch

# Your API details
API_ID = 9813274
API_HASH = "97b3dbb2c1cf4f971586488709bbee43"
BOT_TOKEN = "8255595631:AAEeDaC1eleygPH-_rQdjPH9LQc9RKYa6x0"

# Pyrogram client
app = Client("music_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# VC call client
call = PyTgCalls(app)

# YouTube downloader options
ydl_opts = {'format': 'bestaudio'}

@app.on_message(filters.command("play") & filters.group)
async def play(_, message):
    query = " ".join(message.command[1:])
    if not query:
        return await message.reply("🎵 Gaana ka naam
