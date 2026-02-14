import os
import asyncio
from dotenv import load_dotenv
from livekit import rtc, api

load_dotenv()

async def test_connect():
    url = os.getenv("LIVEKIT_URL")
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    
    token = api.AccessToken(api_key, api_secret) \
        .with_identity("Test-Participant") \
        .with_grants(api.VideoGrants(room_join=True, room="hackathon-demo-room")) \
        .to_jwt()
    
    room = rtc.Room()
    print(f"Connecting to {url}...")
    try:
        await room.connect(url, token)
        print("✅ Success! Fully connected to room.")
        print(f"Room Name: {room.name}")
        print(f"Participants: {len(room.remote_participants)}")
        await room.disconnect()
    except Exception as e:
        print(f"❌ Connection failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_connect())
