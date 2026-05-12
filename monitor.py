from telethon import TelegramClient
from telethon.tl.types import UserStatusOnline
import asyncio
from datetime import datetime
import os

api_id = int(os.environ['API_ID'])
api_hash = os.environ['API_HASH']

username = os.environ['TARGET_USER']

client = TelegramClient('session', api_id, api_hash)

last_status = None
session_start = None

async def main():
    global last_status, session_start

    await client.start()

    while True:

        user = await client.get_entity(username)
        status = user.status

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        if isinstance(status, UserStatusOnline):
            current = "ONLINE"
        else:
            current = "OFFLINE"

        if current != last_status:

            print(f"{now} {current}")

            if current == "ONLINE":
                session_start = datetime.now()

            if current == "OFFLINE" and session_start:
                duration = datetime.now() - session_start
                print(f"Session duration: {duration}")

            last_status = current

        await asyncio.sleep(30)

with client:
    client.loop.run_until_complete(main())
