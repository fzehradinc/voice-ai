
import asyncio
import logging
import os
from dotenv import load_dotenv
from livekit import agents, rtc
from livekit.agents import JobContext, WorkerOptions, cli, llm, voice
from livekit.plugins import silero, openai as lk_openai
import openai as oai

load_dotenv()
logging.basicConfig(level=logging.DEBUG)

class Config:
    FAL_KEY = os.getenv("FAL_KEY")
    LIVEKIT_URL = os.getenv("LIVEKIT_URL")
    LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
    LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
    VAD_MIN_SPEECH = 0.1
    VAD_MIN_SILENCE = 0.3
    VAD_PADDING = 0.2
    ENDPOINTING_DELAY = 0.3
    INTERRUPT_DURATION = 0.2

async def test_init():
    print("Testing init...")
    try:
        vad = silero.VAD.load(
            min_speech_duration=Config.VAD_MIN_SPEECH,
            min_silence_duration=Config.VAD_MIN_SILENCE,
            prefix_padding_duration=Config.VAD_PADDING
        )
        print("VAD loaded")
        
        session = voice.AgentSession(
            allow_interruptions=True,
            min_interruption_duration=Config.INTERRUPT_DURATION,
            min_endpointing_delay=Config.ENDPOINTING_DELAY,
        )
        print("Session initialized")
        
        print("SUCCESS: All components initialized without crash")
    except Exception as e:
        print(f"FAILED: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_init())
