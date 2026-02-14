import asyncio
import logging
import os
from dotenv import load_dotenv
from livekit.agents import JobContext, WorkerOptions, cli
from livekit import rtc

load_dotenv()
logging.basicConfig(level=logging.INFO)

async def entrypoint(ctx: JobContext):
    print("\n" + "="*70)
    print("🧪 TEST 01: SIMPLE CONNECTION & TRACK PUBLISH")
    print("="*70)
    
    await ctx.connect()
    print(f"✅ Connected to room: {ctx.room.name}")
    
    # Publish a dummy audio track to see if it reaches playground
    source = rtc.AudioSource(16000, 1)
    track = rtc.LocalAudioTrack.create_audio_track("dummy_audio", source)
    options = rtc.TrackPublishOptions(source=rtc.TrackSource.SOURCE_MICROPHONE)
    
    publication = await ctx.room.local_participant.publish_track(track, options)
    print(f"✅ Dummy audio track published: {publication.sid}")
    
    print("\nCheck playground for 'Agent Microphone' track.")
    print("Keeping alive for 60 seconds...")
    await asyncio.sleep(60)

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
