import os
import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message

# Take credentials from Render environment variables
API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
BOT_TOKEN = os.environ["BOT_TOKEN"]
TARGET_CHAT_ID = os.environ["TARGET_CHAT_ID"]

# Initialize bot client
app = Client("file_forward_bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

# In-memory queue for files
file_queue = []

@app.on_message(filters.document | filters.video | filters.audio | filters.photo)
async def collect_files(client: Client, message: Message):
    """Collect files when user uploads"""
    file_queue.append(message)
    await message.reply_text("✅ File added to queue!")

async def forward_files():
    """Send files every 10 minutes"""
    while True:
        if file_queue:
            msg = file_queue.pop(0)
            try:
                await msg.copy(chat_id=TARGET_CHAT_ID)
                print("✅ File sent successfully")
            except Exception as e:
                print("❌ Error:", e)
        await asyncio.sleep(600)  # 600s = 10 min (change to 900 for 15 min)

@app.on_message(filters.command("start"))
async def start(_, message):
    await message.reply_text("👋 Send me files and I’ll forward them one by one every 10 min.")

if __name__ == "__main__":
    app.start()
    loop = asyncio.get_event_loop()
    loop.create_task(forward_files())
    loop.run_forever()