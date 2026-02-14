import os
import asyncio
from dotenv import load_dotenv
from livekit import api

load_dotenv()

async def verify():
    url = os.getenv("LIVEKIT_URL")
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    
    print(f"URL: {url}")
    print(f"Key: {api_key}")
    print(f"Secret: {'***' if api_secret else 'MISSING'}")
    
    lkapi = api.LiveKitAPI(url, api_key, api_secret)
    try:
        rooms = await lkapi.room.list_rooms(api.ListRoomsRequest())
        print(f"✅ Credentials verified! Found {len(rooms.rooms)} rooms.")
        for r in rooms.rooms:
            print(f" - {r.name}")
    except Exception as e:
        print(f"❌ Verification failed: {e}")
    finally:
        await lkapi.close()

if __name__ == "__main__":
    asyncio.run(verify())
