"""
Minimal Working LiveKit Voice Agent
Uses OpenAI as a baseline (step 1 of nuclear option)
"""
import asyncio
import logging
import os
from dotenv import load_dotenv
from livekit import agents, rtc
from livekit.agents import JobContext, WorkerOptions, cli, voice, llm
from livekit.plugins import openai, silero

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("minimal-agent")

load_dotenv()

# Configuration
FAL_KEY = os.getenv("FAL_KEY")
LIVEKIT_URL = os.getenv("LIVEKIT_URL")

async def entrypoint(ctx: JobContext):
    """Simple entrypoint - baseline with OpenAI"""
    
    logger.info("="*70)
    logger.info("🚀 MINIMAL AGENT STARTING (Step 1: OpenAI Baseline)")
    logger.info("="*70)

    # Connect to room
    try:
        await ctx.connect()
        logger.info(f"✅ Connected to room: {ctx.room.name}")
    except Exception as e:
        logger.error(f"❌ Connection failed: {e}")
        return

    # Create assistant components (Step 1: OpenAI)
    # Using AgentSession which is the stable 1.x API for these components
    vad = silero.VAD.load()
    stt = openai.STT()
    # Note: OpenRouterLLM would go here later, using GPT-4o-mini for baseline
    llm_instance = openai.LLM(model="gpt-4o-mini")
    tts = openai.TTS()

    # Create the agent logic
    agent = voice.Agent(
        instructions="You are a helpful assistant. Keep responses short (1-2 sentences).",
        chat_ctx=llm.ChatContext(items=[llm.ChatMessage(role="system", content=["You are a helpful assistant."])]),
    )

    # Create the session (This orchestrates everything in 1.x)
    session = voice.AgentSession(
        vad=vad,
        stt=stt,
        llm=llm_instance,
        tts=tts,
    )
    
    logger.info("✅ Agent & Session created")

    # Event handlers
    @session.on("user_speech_committed")
    def on_user_speech(msg):
        logger.info(f"👂 User: {msg.content}")

    @session.on("agent_speech_committed")
    def on_agent_speech(msg):
        logger.info(f"🗣️ Agent: {msg.content}")

    # Start the session
    logger.info("🚀 Starting session...")
    await session.start(agent, room=ctx.room)
    logger.info("✅ Agent and session are running!")
    logger.info("💬 READY! Speak to the agent...")
    logger.info("="*70)

    # Keep alive
    while True:
        await asyncio.sleep(1)

if __name__ == "__main__":
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
        )
    )
