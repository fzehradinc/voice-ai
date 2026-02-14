import asyncio
import os
from dotenv import load_dotenv
from livekit import api

async def check_connection():
    load_dotenv()
    
    url = os.getenv("LIVEKIT_URL")
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    
    print(f"Checking LiveKit connection...")
    print(f"URL: {url}")
    print(f"API Key: {api_key}")
    
    lkapi = api.LiveKitAPI(url, api_key, api_secret)
    try:
        # Try to list rooms as a simple API check
        rooms = await lkapi.room.list_rooms(api.ListRoomsRequest())
        print(f"✅ Successfully connected to LiveKit!")
        print(f"Found {len(rooms.rooms)} rooms.")
        return True
    except Exception as e:
        print(f"❌ Failed to connect to LiveKit: {e}")
        return False
    finally:
        await lkapi.aclose()

if __name__ == "__main__":
    asyncio.run(check_connection())
