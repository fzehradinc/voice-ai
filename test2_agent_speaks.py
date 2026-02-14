"""
TEST 2: Agent Speaks Test
Agent kullanıcıyı duyamaz ama konuşabilir mi? (1.4.1 Compatible)
"""
import asyncio
import logging
import os
from dotenv import load_dotenv
from livekit import rtc, agents
from livekit.agents import JobContext, WorkerOptions, cli, voice
from livekit.plugins import openai

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("test2")

load_dotenv()

async def entrypoint(ctx: JobContext):
    logger.info("\n" + "="*70)
    logger.info("🧪 TEST 2: AGENT SPEAKS TEST (1.4.1)")
    logger.info("="*70)
    
    await ctx.connect(room_name="hackathon")
    logger.info(f"✅ Connected to room: {ctx.room.name}")
    
    logger.info("👤 Waiting for participant...")
    participant = await ctx.wait_for_participant()
    logger.info(f"✅ Participant joined: {participant.identity}")
    
    # Create TTS only
    logger.info("Creating TTS...")
    # Will use the API Key from .env
    tts = openai.TTS()
    logger.info("✅ TTS created")
    
    # Create audio source
    logger.info("Creating audio source...")
    source = rtc.AudioSource(24000, 1)
    track = rtc.LocalAudioTrack.create_audio_track("agent-voice", source)
    options = rtc.TrackPublishOptions()
    options.source = rtc.TrackSource.SOURCE_MICROPHONE
    
    # Publish track
    logger.info("Publishing audio track...")
    publication = await ctx.room.local_participant.publish_track(track, options)
    logger.info(f"✅ Track published: {publication.sid}")
    
    # Speak
    logger.info("\n🗣️ SPEAKING TEST MESSAGE...")
    logger.info("   → Listen in playground!")
    
    try:
        # Generate speech
        stream = tts.stream()
        # Using a simple message
        stream.push_text("Merhaba! Bu bir ses testidir. Beni duyabiliyor musun?")
        stream.push_text("Eğer sesimi duyuyorsan, TTS ve audio publishing çalışıyor demektir.")
        stream.mark_segment_end()
        await stream.flush()
        
        # Play audio chunks from the stream
        async for audio in stream:
            if audio.frame:
                await source.capture_frame(audio.frame)
        
        logger.info("✅ Speech completed")
        
    except Exception as e:
        logger.error(f"❌ Speech failed: {e}")
    
    logger.info("\n" + "="*70)
    logger.info("📊 TEST 2 RESULTS:")
    logger.info("="*70)
    logger.info("If you heard the message:")
    logger.info("   ✅ TTS is working!")
    logger.info("   → Problem is in STT or integration")
    logger.info("\nIf you did NOT hear anything:")
    logger.info("   ❌ TTS or audio publishing failed")
    logger.info("   → Check OpenAI key and track subscription")
    logger.info("="*70)
    
    await asyncio.sleep(9999)

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
