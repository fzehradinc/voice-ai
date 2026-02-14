import asyncio
import logging
import os
from dotenv import load_dotenv
from livekit.agents import JobContext, WorkerOptions, cli
from livekit.agents import voice
from livekit.plugins import silero, openai
from livekit import rtc

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("echo-agent")

class EchoAgent(voice.Agent):
    """Simple echo agent that repeats what you say"""
    
    def __init__(self):
        super().__init__(
            instructions="You are an echo bot. Repeat everything the user says."
        )
        print("🤖 Echo Agent initialized")
    
    async def on_user_speech_committed(self, msg):
        """Called when user speech is transcribed"""
        user_text = msg.content
        print(f"👂 User said: '{user_text}'")
        
        # Echo it back
        response = f"You said: {user_text}"
        print(f"🗣️ Agent responding: '{response}'")
        
        # Speak the response using the session.say which uses the TTS
        # In voice.Agent (1.x), the session is available as self.session if started correctly
        if self.session:
            await self.session.say(response, allow_interruptions=True)

async def entrypoint(ctx: JobContext):
    """Agent entrypoint"""
    
    print("\n" + "="*70)
    print("🎙️ ECHO BOT STARTING")
    print("="*70)
    
    # Connect to room
    await ctx.connect()
    print("✅ Connected to room")
    
    # Wait for participant
    print("👤 Waiting for participant...")
    participant = await ctx.wait_for_participant()
    print(f"✅ Participant joined: {participant.identity}")
    
    # Setup components
    # Using OpenAI as a fallback to test basic agent functionality
    vad = silero.VAD.load()
    stt = openai.STT() # Requires OPENAI_API_KEY
    tts = openai.TTS() # Requires OPENAI_API_KEY
    
    # Create agent
    agent = EchoAgent()
    
    # Create session - THIS IS WHERE COMPONENTS GO in 1.4.1
    session = voice.AgentSession(
        vad=vad,
        stt=stt,
        tts=tts,
    )
    print("✅ Agent session created")
    
    print("\n🎙️ ECHO BOT READY!")
    print("Speak into microphone - bot will echo back")
    print("="*70 + "\n")
    
    # Start session - AGENT GOES HERE
    await session.start(agent, room=ctx.room)
    
    # Keep alive
    while True:
        await asyncio.sleep(1)

if __name__ == "__main__":
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
        )
    )
