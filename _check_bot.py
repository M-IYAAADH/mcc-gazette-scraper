"""Check if the Telegram bot token is valid and log bot info.
Also check for recent messages to auto-discover Chat ID."""
import asyncio
import os
import sys

# Add project root to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from telegram import Bot
# Load .env
from dotenv import load_dotenv
load_dotenv()

async def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        print("❌ TELEGRAM_BOT_TOKEN is not set in .env")
        return

    print(f"Token: {token[:10]}...")
    bot = Bot(token=token)
    
    try:
        user = await bot.get_me()
        print("\n✅ Bot Token is VALID!")
        print(f"Name: {user.first_name}")
        print(f"Username: @{user.username}")
        print(f"ID: {user.id}")
        
        # Check updates again
        print("\n🔍 Checking for messages...")
        updates = await bot.get_updates(timeout=5)
        if updates:
            print(f"Found {len(updates)} updates.")
            
            # Find the MOST RECENT chat ID from a real user
            chat_id = None
            chat_name = "Unknown"
            
            # Iterate backwards
            for u in reversed(updates):
                msg = u.message or u.channel_post or u.edited_message
                if msg:
                    chat_id = msg.chat.id
                    chat_name = msg.chat.title or msg.chat.username or msg.chat.first_name
                    break
            
            if chat_id:
                print(f"✅ Found most recent CHAT ID: {chat_id}")
                print(f"Chat Name: {chat_name}")
                
                # Write to file for reliable extraction
                with open("_chat_id.txt", "w") as f:
                    f.write(str(chat_id))
                print(f"Wrote ID to _chat_id.txt")
            else:
                print("Found updates but no valid message/chat object.")
        else:
            print("⚠️ No messages found.")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())
