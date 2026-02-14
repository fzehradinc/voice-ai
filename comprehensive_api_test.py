"""
Comprehensive API Validation Script
Tests all FAL API endpoints individually
"""

import os
import requests
import base64
from dotenv import load_dotenv

load_dotenv()
FAL_KEY = os.getenv("FAL_KEY")

if not FAL_KEY:
    print("❌ FAL_KEY not found in .env file!")
    exit(1)

print("=" * 70)
print("🔍 COMPREHENSIVE API VALIDATION")
print("=" * 70)
print(f"\n✅ FAL_KEY loaded: {FAL_KEY[:20]}...")
print("")

# ============================================================================
# Test 1: TTS Stream (fal_client)
# ============================================================================

print("\n" + "=" * 70)
print("1️⃣ Testing TTS Stream endpoint (fal_client)")
print("=" * 70)

try:
    import fal_client
    
    print("\n📝 Input: 'Test mesajı'")
    print("🎤 Generating speech with fal_client...")
    
    result = fal_client.run(
        "freya-mypsdi253hbk/freya-tts",
        arguments={
            "input": "Test mesajı",
            "speed": 1.0
        }
    )
    
    print("✅ TTS Stream: WORKING")
    print(f"   Audio URL: {result['audio']['url'][:60]}...")
    print(f"   File size: {result['audio'].get('file_size', 'N/A')} bytes")
    
    # Save the audio URL for later
    tts_audio_url = result['audio']['url']
    
except Exception as e:
    print(f"❌ TTS Stream: FAILED")
    print(f"   Error: {e}")
    tts_audio_url = None


# ============================================================================
# Test 2: STT Transcriptions (with local file)
# ============================================================================

print("\n" + "=" * 70)
print("2️⃣ Testing STT Transcriptions endpoint")
print("=" * 70)

try:
    import httpx
    
    # Check if test audio file exists
    test_file = "test_tts_output.wav"
    if os.path.exists(test_file):
        print(f"\n🎧 Input: {test_file}")
        print("📝 Transcribing...")
        
        with open(test_file, "rb") as audio_file:
            files = {
                "file": (test_file, audio_file, "audio/wav")
            }
            
            data = {
                "model": "freya-stt-v1",
                "language": "tr",
                "response_format": "json"
            }
            
            response = httpx.post(
                "https://fal.run/freya-mypsdi253hbk/freya-stt/audio/transcriptions",
                headers={"Authorization": f"Key {FAL_KEY}"},
                files=files,
                data=data,
                timeout=30.0
            )
            
            if response.status_code == 200:
                result = response.json()
                print("✅ STT Transcriptions: WORKING")
                print(f"   Transcription: '{result.get('text', 'N/A')}'")
            else:
                print(f"❌ STT Transcriptions: FAILED")
                print(f"   Status: {response.status_code}")
                print(f"   Error: {response.text}")
    else:
        print(f"⚠️  STT Transcriptions: SKIPPED")
        print(f"   Test file '{test_file}' not found")
        print(f"   Run test_fal_api.py first to generate it")
        
except Exception as e:
    print(f"❌ STT Transcriptions: FAILED")
    print(f"   Error: {e}")


# ============================================================================
# Test 3: LLM (OpenRouter) - Non-streaming
# ============================================================================

print("\n" + "=" * 70)
print("3️⃣ Testing LLM endpoint (OpenRouter) - Non-streaming")
print("=" * 70)

try:
    print("\n💬 Input: 'Merhaba deyin'")
    print("🤖 Generating response...")
    
    response = requests.post(
        "https://fal.run/openrouter/router",
        headers={
            "Authorization": f"Key {FAL_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "prompt": "Merhaba deyin",
            "model": "google/gemini-2.5-flash",
            "max_tokens": 50
        },
        timeout=30
    )
    
    if response.status_code == 200:
        data = response.json()
        output = data.get('output', 'No output')
        print("✅ LLM Non-streaming: WORKING")
        print(f"   Response: '{output[:100]}...'")
    else:
        print(f"❌ LLM Non-streaming: FAILED")
        print(f"   Status: {response.status_code}")
        print(f"   Error: {response.text[:200]}")
        
except Exception as e:
    print(f"❌ LLM Non-streaming: FAILED")
    print(f"   Error: {e}")


# ============================================================================
# Test 4: LLM (OpenRouter) - Streaming
# ============================================================================

print("\n" + "=" * 70)
print("4️⃣ Testing LLM endpoint (OpenRouter) - Streaming")
print("=" * 70)

try:
    print("\n💬 Input: 'Kısaca kendinizi tanıtın'")
    print("🤖 Streaming response...\n")
    print("Response: ", end="", flush=True)
    
    response = requests.post(
        "https://fal.run/openrouter/router/stream",
        headers={
            "Authorization": f"Key {FAL_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "prompt": "Kısaca kendinizi tanıtın",
            "model": "google/gemini-2.5-flash",
            "max_tokens": 100
        },
        stream=True,
        timeout=30
    )
    
    if response.status_code == 200:
        full_response = ""
        for line in response.iter_lines():
            if line:
                line_str = line.decode('utf-8')
                if line_str.startswith('data:'):
                    try:
                        import json
                        data = json.loads(line_str.replace('data:', '').strip())
                        if 'output' in data:
                            chunk = data['output']
                            print(chunk, end="", flush=True)
                            full_response += chunk
                    except:
                        pass
        
        print("\n")
        print("✅ LLM Streaming: WORKING")
        print(f"   Total length: {len(full_response)} characters")
    else:
        print(f"\n❌ LLM Streaming: FAILED")
        print(f"   Status: {response.status_code}")
        print(f"   Error: {response.text[:200]}")
        
except Exception as e:
    print(f"\n❌ LLM Streaming: FAILED")
    print(f"   Error: {e}")


# ============================================================================
# Test 5: TTS with OpenAI-compatible endpoint
# ============================================================================

print("\n" + "=" * 70)
print("5️⃣ Testing TTS OpenAI-compatible endpoint")
print("=" * 70)

try:
    import openai as oai
    
    print("\n📝 Input: 'OpenAI uyumlu test'")
    print("🎤 Generating speech...")
    
    client = oai.Client(
        api_key="stub",
        base_url="https://fal.run/freya-mypsdi253hbk/freya-tts",
        default_headers={"Authorization": f"Key {FAL_KEY}"}
    )
    
    # Note: Using sync client for simplicity in this test
    import asyncio
    
    async def test_tts_openai():
        async_client = oai.AsyncClient(
            api_key="stub",
            base_url="https://fal.run/freya-mypsdi253hbk/freya-tts",
            default_headers={"Authorization": f"Key {FAL_KEY}"}
        )
        
        response = await async_client.audio.speech.create(
            model="freya-tts-v1",
            voice="zeynep",
            input="OpenAI uyumlu test",
        )
        
        return response.content
    
    audio_content = asyncio.run(test_tts_openai())
    
    print("✅ TTS OpenAI-compatible: WORKING")
    print(f"   Audio size: {len(audio_content):,} bytes")
    
    # Save to file
    output_file = "test_openai_tts.wav"
    with open(output_file, "wb") as f:
        f.write(audio_content)
    print(f"   Saved to: {output_file}")
    
except Exception as e:
    print(f"❌ TTS OpenAI-compatible: FAILED")
    print(f"   Error: {e}")


# ============================================================================
# SUMMARY
# ============================================================================

print("\n" + "=" * 70)
print("📊 API VALIDATION SUMMARY")
print("=" * 70)
print("")

tests = [
    "1️⃣ TTS Stream (fal_client)",
    "2️⃣ STT Transcriptions",
    "3️⃣ LLM Non-streaming",
    "4️⃣ LLM Streaming",
    "5️⃣ TTS OpenAI-compatible"
]

print("Tested Endpoints:")
for test in tests:
    print(f"   {test}")

print("\n" + "=" * 70)
print("✅ COMPREHENSIVE API VALIDATION COMPLETE")
print("=" * 70)
print("\n💡 Next Steps:")
print("   1. Review results above")
print("   2. If all tests pass, proceed to LiveKit setup")
print("   3. If any test fails, check the error messages")
print("\n📖 See LIVEKIT_SETUP.md for next steps")
print("")
