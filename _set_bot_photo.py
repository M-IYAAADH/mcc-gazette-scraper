"""One-shot script to set the Telegram bot profile photo.

Uses the raw HTTP API setMyProfilePhoto (Bot API 9.4, Feb 2026).
The 'photo' parameter must be a JSON-serialised InputProfilePhotoStatic object
whose 'photo' field references a multipart-uploaded file via attach://<name>.
"""

import json
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv
import os

# Load .env from project root
load_dotenv(Path(__file__).parent / ".env")

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
LOGO_PATH = Path(r"C:\Users\A325271\Desktop\logo_council.png")

if not TELEGRAM_BOT_TOKEN:
    sys.exit("ERROR: TELEGRAM_BOT_TOKEN is not set in .env")

if not LOGO_PATH.exists():
    sys.exit(f"ERROR: Logo file not found: {LOGO_PATH}")


def main() -> None:
    api_url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"

    # Verify the bot is reachable
    me = requests.get(f"{api_url}/getMe").json()
    if not me.get("ok"):
        sys.exit(f"ERROR: getMe failed: {me}")
    bot_name = me["result"].get("first_name", "Bot")
    print(f"Bot: {bot_name} (@{me['result'].get('username', 'N/A')})")

    print(f"Uploading {LOGO_PATH.name} as profile photo ...")

    # InputProfilePhotoStatic:
    #   type: "static"
    #   photo: InputFile (refer to attached file via "attach://photo_file")
    photo_param = json.dumps({
        "type": "static",
        "photo": "attach://photo_file"
    })

    with open(LOGO_PATH, "rb") as f:
        resp = requests.post(
            f"{api_url}/setMyProfilePhoto",
            data={"photo": photo_param},
            files={"photo_file": (LOGO_PATH.name, f, "image/png")},
        )

    print(f"Status: {resp.status_code}")
    result = resp.json()
    print(f"Response: {json.dumps(result, indent=2)}")

    if result.get("ok"):
        print("\n✅  Bot profile photo updated successfully!")
    else:
        print(f"\n❌  Failed: {result.get('description', 'Unknown error')}")
        print("\nFallback: Set it manually via @BotFather:")
        print("  1. Open @BotFather in Telegram")
        print("  2. Send /setuserpic")
        print("  3. Choose your bot")
        print("  4. Send the logo image")


if __name__ == "__main__":
    main()
