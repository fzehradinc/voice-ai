"""
FAL API Test Script
Test FAL Freya TTS, STT, and OpenRouter without LiveKit
"""

import os
import asyncio
import base64
from dotenv import load_dotenv
import openai as oai

# Load environment
load_dotenv()

FAL_KEY = os.getenv("FAL_KEY")

if not FAL_KEY:
    print("❌ FAL_KEY not found in .env file!")
    exit(1)

print("=" * 70)
print("🧪 FAL API TEST SUITE")
print("=" * 70)
print(f"\n✅ FAL_KEY loaded: {FAL_KEY[:20]}...")
print("")


# ============================================================================
# TEST 1: TTS (Text-to-Speech)
# ============================================================================

async def test_tts():
    """Test FAL Freya TTS"""
    print("\n" + "=" * 70)
    print("TEST 1: FAL FREYA TTS (Text-to-Speech)")
    print("=" * 70)
    
    try:
        # Create client
        client = oai.AsyncClient(
            api_key="stub",
            base_url="https://fal.run/freya-mypsdi253hbk/freya-tts",
            default_headers={
                "Authorization": f"Key {FAL_KEY}"
            }
        )
        
        print("\n📝 Input: 'Merhaba, ben yapay zeka sesli asistanınızım.'")
        print("🎤 Generating speech...")
        
        # Generate speech
        response = await client.audio.speech.create(
            model="freya-tts-v1",
            voice="zeynep",  # Turkish voice
            input="Merhaba, ben yapay zeka sesli asistanınızım.",
            response_format="wav",
        )
        
        # Save to file
        output_file = "test_tts_output.wav"
        with open(output_file, "wb") as f:
            f.write(response.content)
        
        file_size = len(response.content)
        print(f"✅ TTS Success!")
        print(f"   - Output file: {output_file}")
        print(f"   - File size: {file_size:,} bytes ({file_size/1024:.1f} KB)")
        print(f"   - Duration: ~{file_size/32000:.1f} seconds (estimated)")
        
        return True
        
    except Exception as e:
        print(f"❌ TTS Failed: {e}")
        return False


# ============================================================================
# TEST 2: STT (Speech-to-Text)
# ============================================================================

async def test_stt():
    """Test FAL Freya STT"""
    print("\n" + "=" * 70)
    print("TEST 2: FAL FREYA STT (Speech-to-Text)")
    print("=" * 70)
    
    # Check if we have a test audio file
    test_file = "test_tts_output.wav"
    if not os.path.exists(test_file):
        print(f"\n⚠️  Skipping STT test - no audio file found")
        print(f"   Run TTS test first to generate {test_file}")
        return None
    
    try:
        # Create client
        client = oai.AsyncClient(
            api_key="stub",
            base_url="https://fal.run/freya-mypsdi253hbk/freya-stt",
            default_headers={
                "Authorization": f"Key {FAL_KEY}"
            }
        )
        
        print(f"\n🎧 Input: {test_file}")
        print("📝 Transcribing...")
        
        # Transcribe
        with open(test_file, "rb") as audio_file:
            transcription = await client.audio.transcriptions.create(
                model="freya-stt-v1",
                file=audio_file,
                language="tr",
            )
        
        print(f"✅ STT Success!")
        print(f"   - Transcription: '{transcription.text}'")
        
        return True
        
    except Exception as e:
        print(f"❌ STT Failed: {e}")
        return False


# ============================================================================
# TEST 3: LLM (OpenRouter)
# ============================================================================

async def test_llm():
    """Test OpenRouter LLM via FAL"""
    print("\n" + "=" * 70)
    print("TEST 3: OPENROUTER LLM (via FAL)")
    print("=" * 70)
    
    try:
        # Create client
        client = oai.AsyncClient(
            api_key="stub",
            base_url="https://fal.run/openrouter/router",
            default_headers={
                "Authorization": f"Key {FAL_KEY}"
            }
        )
        
        print("\n💬 Input: 'Merhaba, nasılsın?'")
        print("🤖 Generating response...")
        
        # Generate response
        response = await client.chat.completions.create(
            model="google/gemini-2.5-flash",
            messages=[
                {
                    "role": "system",
                    "content": "Sen kibar bir Türkçe asistansın. Kısa cevaplar ver."
                },
                {
                    "role": "user",
                    "content": "Merhaba, nasılsın?"
                }
            ],
            temperature=0.7,
            max_tokens=100,
        )
        
        assistant_message = response.choices[0].message.content
        
        print(f"✅ LLM Success!")
        print(f"   - Response: '{assistant_message}'")
        print(f"   - Model: {response.model}")
        print(f"   - Tokens: {response.usage.total_tokens if response.usage else 'N/A'}")
        
        return True
        
    except Exception as e:
        print(f"❌ LLM Failed: {e}")
        return False


# ============================================================================
# TEST 4: Streaming LLM
# ============================================================================

async def test_llm_streaming():
    """Test OpenRouter LLM streaming"""
    print("\n" + "=" * 70)
    print("TEST 4: OPENROUTER LLM STREAMING")
    print("=" * 70)
    
    try:
        # Create client
        client = oai.AsyncClient(
            api_key="stub",
            base_url="https://fal.run/openrouter/router",
            default_headers={
                "Authorization": f"Key {FAL_KEY}"
            }
        )
        
        print("\n💬 Input: 'Bana kısaca yapay zeka hakkında bilgi ver.'")
        print("🤖 Streaming response...\n")
        print("Response: ", end="", flush=True)
        
        # Stream response
        stream = await client.chat.completions.create(
            model="google/gemini-2.5-flash",
            messages=[
                {
                    "role": "system",
                    "content": "Sen kibar bir Türkçe asistansın."
                },
                {
                    "role": "user",
                    "content": "Bana kısaca yapay zeka hakkında bilgi ver."
                }
            ],
            temperature=0.7,
            max_tokens=150,
            stream=True,
        )
        
        full_response = ""
        async for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                content = chunk.choices[0].delta.content
                print(content, end="", flush=True)
                full_response += content
        
        print("\n")
        print(f"✅ Streaming LLM Success!")
        print(f"   - Total length: {len(full_response)} characters")
        
        return True
        
    except Exception as e:
        print(f"\n❌ Streaming LLM Failed: {e}")
        return False


# ============================================================================
# MAIN
# ============================================================================

async def main():
    """Run all tests"""
    
    results = {}
    
    # Test 1: TTS
    results['TTS'] = await test_tts()
    await asyncio.sleep(1)
    
    # Test 2: STT
    results['STT'] = await test_stt()
    await asyncio.sleep(1)
    
    # Test 3: LLM
    results['LLM'] = await test_llm()
    await asyncio.sleep(1)
    
    # Test 4: Streaming LLM
    results['Streaming LLM'] = await test_llm_streaming()
    
    # Summary
    print("\n" + "=" * 70)
    print("📊 TEST SUMMARY")
    print("=" * 70)
    print("")
    
    for test_name, result in results.items():
        if result is True:
            print(f"✅ {test_name}: PASSED")
        elif result is False:
            print(f"❌ {test_name}: FAILED")
        else:
            print(f"⚠️  {test_name}: SKIPPED")
    
    print("")
    
    all_passed = all(r is True for r in results.values() if r is not None)
    
    if all_passed:
        print("🎉 All tests passed! FAL API is working correctly.")
        print("\n📝 Next step: Set up LiveKit credentials and run the voice agent:")
        print("   python livekit_agent_tutorial_part3_production.py dev")
    else:
        print("⚠️  Some tests failed. Please check the errors above.")
    
    print("\n" + "=" * 70)
    print("")


if __name__ == "__main__":
    asyncio.run(main())
