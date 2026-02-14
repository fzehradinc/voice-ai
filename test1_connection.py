"""
TEST 1: Pure Connection Test
Agent sadece participant'ı görüyor mu kontrol ediyor
HİÇBİR audio/voice işlemi yok!
"""
import asyncio
import logging
from dotenv import load_dotenv
from livekit import rtc
from livekit.agents import JobContext, WorkerOptions, cli

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("test1")

load_dotenv()

async def entrypoint(ctx: JobContext):
    logger.info("\n" + "="*70)
    logger.info("🧪 TEST 1: PURE CONNECTION TEST")
    logger.info("="*70)
    
    # Step 1: Connect to room
    logger.info("STEP 1: Connecting to room...")
    try:
        await ctx.connect()
        logger.info(f"✅ SUCCESS: Connected to room '{ctx.room.name}'")
    except Exception as e:
        logger.error(f"❌ FAILED: Could not connect - {e}")
        return
    
    # Step 2: Wait for participant
    logger.info("STEP 2: Waiting for participant...")
    logger.info("   → Go to playground and connect now!")
    
    try:
        participant = await asyncio.wait_for(
            ctx.wait_for_participant(),
            timeout=60.0
        )
        logger.info(f"✅ SUCCESS: Participant joined!")
        logger.info(f"   Identity: {participant.identity}")
        logger.info(f"   SID: {participant.sid}")
        
    except asyncio.TimeoutError:
        logger.error("❌ FAILED: No participant joined in 60 seconds")
        return
    except Exception as e:
        logger.error(f"❌ FAILED: Error waiting for participant - {e}")
        return
    
    # Step 3: Monitor tracks
    logger.info("STEP 3: Monitoring tracks...")
    
    track_received = False
    
    @ctx.room.on("track_subscribed")
    def on_track(track, publication, participant):
        nonlocal track_received
        track_received = True
        logger.info(f"✅ TRACK RECEIVED: {track.kind} from {participant.identity}")
        logger.info(f"   Track SID: {track.sid}")
        logger.info(f"   Track Source: {track.source}")
    
    logger.info("   → Speak in playground now!")
    logger.info("   → Watching for audio tracks for 30 seconds...")
    
    # Wait 30 seconds
    await asyncio.sleep(30)
    
    # Results
    logger.info("\n" + "="*70)
    logger.info("📊 TEST 1 RESULTS:")
    logger.info("="*70)
    
    if track_received:
        logger.info("✅ SUCCESS: Audio tracks are working!")
        logger.info("   → Problem is NOT in LiveKit connection")
        logger.info("   → Problem is in voice assistant code")
    else:
        logger.info("❌ FAILED: No audio tracks received!")
        logger.info("   → Problem IS in LiveKit connection")
        logger.info("   → Check: Network, Firewall, Credentials")
    
    logger.info("="*70)
    
    # Keep alive
    await asyncio.sleep(9999)

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
