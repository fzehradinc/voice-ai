import os
import fal_client
from dotenv import load_dotenv

load_dotenv()
os.environ["FAL_KEY"] = os.getenv("FAL_KEY")

def debug_tts():
    print("Running TTS with fal_client.run...")
    try:
        result = fal_client.run(
            "freya-mypsdi253hbk/freya-tts",
            arguments={"input": "Merhaba dünya", "response_format": "wav"}
        )
        print(f"Result keys: {result.keys()}")
        print(f"Full result: {result}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    debug_tts()
