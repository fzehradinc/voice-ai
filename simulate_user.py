
import asyncio
import os
from dotenv import load_dotenv
from livekit import api, rtc

load_dotenv()

async def join_room():
    url = os.getenv("LIVEKIT_URL")
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    
    token = api.AccessToken(api_key, api_secret) \
        .with_identity("test_user") \
        .with_name("Test User") \
        .with_grants(api.VideoGrants(room_join=True, room="winner-room-abc123")) \
        .to_jwt()
    
    room = rtc.Room()
    print(f"Connecting to {url}...")
    await room.connect(url, token)
    print("Connected as test_user!")
    
    # Wait for 10 seconds to see if agent reacts
    await asyncio.sleep(10)
    await room.disconnect()
    print("Disconnected.")

if __name__ == "__main__":
    asyncio.run(join_room())
