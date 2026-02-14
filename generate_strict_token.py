import os
import time
import datetime
from dotenv import load_dotenv
from livekit import api

load_dotenv()

def generate_long_lived_token():
    api_key = os.getenv("LIVEKIT_API_KEY")
    api_secret = os.getenv("LIVEKIT_API_SECRET")
    room_name = "hackathon-demo-room"
    
    ttl = datetime.timedelta(hours=24)
    
    grant = api.VideoGrants(
        room_join=True, 
        room=room_name, 
        can_publish=True, 
        can_subscribe=True, 
        can_publish_data=True
    )
    
    access_token = api.AccessToken(api_key, api_secret) \
        .with_identity("U" + str(int(time.time()))[-4:]) \
        .with_name("User") \
        .with_grants(grant) \
        .with_ttl(ttl)
    
    jwt_token = access_token.to_jwt()
    
    with open("token.txt", "w") as f:
        f.write(jwt_token)
        
    print(f"✅ TOKEN SAVED TO token.txt")
    print(f"Room: {room_name}")

if __name__ == "__main__":
    generate_long_lived_token()
