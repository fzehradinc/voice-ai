"""
Test Fal.ai streaming capabilities standalone
Based on fal_stream_client.py example
"""
import os
import base64
import time
import asyncio
import fal_client
import httpx
from dotenv import load_dotenv

load_dotenv()
FAL_KEY = os.getenv("FAL_KEY")

# Set FAL_KEY in environment for fal_client
os.environ["FAL_KEY"] = FAL_KEY

def test_tts_streaming():
    """Test TTS streaming endpoint"""
    text = "Merhaba, bu bir streaming testi."
    print("\n" + "="*60)
    print("Testing TTS streaming...")
    print(f"Text: '{text}'")
    
    chunks_received = 0
    total_bytes = 0
    start_time = time.time()
    first_chunk_time = None
    
    try:
        # Using the pattern from provided examples
        stream = fal_client.stream(
            "freya-mypsdi253hbk/freya-tts",
            arguments={"input": text, "speed": 1.0},
            path="/stream"
        )
        
        for event in stream:
            if "audio" in event:
                chunks_received += 1
                pcm_bytes = base64.b64decode(event["audio"])
                total_bytes += len(pcm_bytes)
                
                if chunks_received == 1:
                    first_chunk_time = time.time() - start_time
                    print(f"✅ First chunk: {first_chunk_time*1000:.0f}ms")
                
                if chunks_received % 5 == 0:
                    print(f"   Received {chunks_received} chunks...")
            
            if event.get("done"):
                break
        
        total_time = time.time() - start_time
        print(f"\n📊 Results:")
        print(f"   Chunks: {chunks_received}")
        print(f"   Total bytes: {total_bytes}")
        print(f"   First chunk latency: {first_chunk_time*1000:.0f}ms" if first_chunk_time else "   First chunk: N/A")
        print(f"   Total time: {total_time*1000:.0f}ms")
        print(f"   ✅ Streaming works!")
        return True
    except Exception as e:
        print(f"❌ Streaming failed: {e}")
        return False

async def test_stt_transcription():
    """Test STT transcription endpoint"""
    print("\n" + "="*60)
    print("Generating test audio for STT...")
    
    try:
        # First generate audio for testing STT
        # We'll use the OpenAI-compatible endpoint for simple file generation
        result = fal_client.run(
            "freya-mypsdi253hbk/freya-tts",
            arguments={"input": "Test mesajı", "response_format": "wav"},
            path="/audio/speech"
        )
        
        # Audio bytes are usually returned directly or via a URL depending on path
        # For /audio/speech it returns the audio stream in the response
        # However, fal_client.run might wrap it. 
        # Let's use a more reliable way: call /generate which returns a URL
        
        print("Generating test audio via /generate...")
        result = fal_client.run(
            "freya-mypsdi253hbk/freya-tts",
            arguments={"input": "Merhaba dünya", "response_format": "wav"}
        )
        # If /generate is not the default, we check for audio URL
        if 'audio' not in result:
             # Let's try to get it from OpenAI compatible client
             async with httpx.AsyncClient() as client:
                resp = await client.post(
                    "https://fal.run/freya-mypsdi253hbk/freya-tts/audio/speech",
                    headers={"Authorization": f"Key {FAL_KEY}"},
                    json={"input": "Deneme", "response_format": "wav"}
                )
                audio_bytes = resp.content
        else:
            audio_url = result["audio"]["url"]
            print(f"Audio URL: {audio_url[:60]}...")
            async with httpx.AsyncClient() as client:
                resp = await client.get(audio_url)
                audio_bytes = resp.content
        
        # Transcribe
        print("Testing STT transcription...")
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://fal.run/freya-mypsdi253hbk/freya-stt/audio/transcriptions",
                headers={"Authorization": f"Key {FAL_KEY}"},
                files={"file": ("audio.wav", audio_bytes)},
                data={"model": "freya-stt-v1", "language": "tr"}
            )
        
        if response.status_code == 200:
            transcription = response.json()
            print(f"✅ Transcription: '{transcription.get('text', '')}'")
            return True
        else:
            print(f"❌ STT failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ STT Test Error: {e}")
        return False

async def main():
    print("="*60)
    print("FAL.AI STREAMING TESTS")
    print("="*60)
    
    tts_ok = test_tts_streaming()
    stt_ok = await test_stt_transcription()
    
    print("\n" + "="*60)
    if tts_ok and stt_ok:
        print("✅ ALL TESTS PASSED")
        print("   Ready for LiveKit integration!")
    else:
        print("❌ SOME TESTS FAILED")
        print("   Check API configuration")
    print("="*60)

if __name__ == "__main__":
    asyncio.run(main())
