import os
from dotenv import load_dotenv
from livekit import api

load_dotenv()

def generate_valid_token():
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    room_name = "hackathon-demo-room" # The room we know works and we want to use
    
    token = api.AccessToken(api_key, api_secret) \
        .with_identity("playground-user") \
        .with_name("Playground User") \
        .with_grants(api.VideoGrants(room_join=True, room=room_name)) \
        .to_jwt()
        
    print(f"\n✅ GENERATED VALID TOKEN FOR ROOM: {room_name}")
    print("="*70)
    print(token)
    print("="*70)
    print(f"1. Go to LiveKit Playground")
    print(f"2. Connection Mode: Manual")
    print(f"3. LiveKit URL: {os.getenv('LIVEKIT_URL')}")
    print(f"4. Token: (Paste the token above)")
    print(f"5. Connect")

if __name__ == "__main__":
    generate_valid_token()
