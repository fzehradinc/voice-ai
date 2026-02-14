"""
Working OpenAI Voice Agent - Official Pattern
Tests audio tracks with known-working code (LiveKit 1.x Pattern)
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
logger = logging.getLogger("working-agent")

load_dotenv()

async def entrypoint(ctx: JobContext):
    logger.info("=" * 70)
    logger.info("🎙️ WORKING OPENAI AGENT - OFFICIAL PATTERN")
    logger.info("=" * 70)

    # Connect with auto audio subscription
    logger.info("Connecting to room...")
    # auto_subscribe=agents.AutoSubscribe.AUDIO_ONLY is specific to newer 1.x
    await ctx.connect(auto_subscribe=agents.AutoSubscribe.AUDIO_ONLY)
    logger.info(f"✅ Connected to room: {ctx.room.name}")

    # Setup components
    logger.info("Loading components...")
    vad = silero.VAD.load()
    stt = openai.STT()
    llm_instance = openai.LLM(model="gpt-4o-mini")
    tts = openai.TTS()
    
    # Create the agent logic
    chat_ctx = llm.ChatContext()
    chat_ctx.add_message(
        role="system", 
        content="You are a helpful assistant. Keep responses very short - maximum 2 sentences."
    )
    
    agent = voice.Agent(
        instructions="You are a helpful assistant.",
        chat_ctx=chat_ctx,
    )

    # Create the session (The orchestrator in 1.x)
    session = voice.AgentSession(
        vad=vad,
        stt=stt,
        llm=llm_instance,
        tts=tts,
    )
    
    logger.info("✅ Assistant Session created with OpenAI")

    # Event logging
    @session.on("user_speech_committed")
    def on_user_speech(msg):
        logger.info(f"👂 USER SAID: {msg.content}")

    @session.on("agent_speech_committed")
    def on_agent_speech(msg):
        logger.info(f"🗣️ AGENT SAID: {msg.content}")

    # Track monitoring
    @ctx.room.on("track_subscribed")
    def on_track_subscribed(track: rtc.Track, publication: rtc.TrackPublication, participant: rtc.RemoteParticipant):
        logger.info(f"✅ TRACK SUBSCRIBED: {track.kind} from {participant.identity}")

    # Start assistant
    logger.info("🚀 Starting session...")
    await session.start(agent, room=ctx.room)
    
    logger.info("\n" + "=" * 70)
    logger.info("💬 AGENT IS READY - SPEAK NOW!")
    logger.info("=" * 70)

    # Keep alive
    while True:
        await asyncio.sleep(1)

if __name__ == "__main__":
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
        )
    )
