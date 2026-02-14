
import asyncio
import os
from dotenv import load_dotenv
from livekit import api, rtc

load_dotenv()

async def verify_connection():
    print("Testing connection to LiveKit Cloud...")
    url = os.getenv("LIVEKIT_URL")
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")

    # Generate token for a test user
    token = api.AccessToken(api_key, api_secret) \
        .with_identity("connectivity-test-user") \
        .with_name("Connectivity Tester") \
        .with_grants(api.VideoGrants(room_join=True, room="test-room")) \
        .to_jwt()

    room = rtc.Room()
    
    try:
        print(f"Connecting to {url} with generated token...")
        await room.connect(url, token)
        print("✅ SUCCESS: Successfully connected to LiveKit Cloud!")
        print(f"Connected to room: {room.name}")
        await room.disconnect()
        print("Disconnected cleanly.")
    except Exception as e:
        print(f"❌ FAILURE: Could not connect. Error: {e}")

if __name__ == "__main__":
    try:
        asyncio.run(verify_connection())
    except KeyboardInterrupt:
        pass
