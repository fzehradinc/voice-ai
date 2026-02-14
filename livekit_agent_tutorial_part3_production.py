"""
LiveKit Voice Agent - Part 3: Production with FAL Freya + OpenRouter
Real-time voice assistant using FAL's Freya TTS/STT and OpenRouter LLM
"""

import asyncio
import logging
import os
import time
from typing import Annotated
from dotenv import load_dotenv

from livekit.agents import (
    JobContext, 
    WorkerOptions, 
    cli, 
    llm, 
    voice,
)
from livekit import rtc
from livekit.plugins import silero
from livekit.plugins import openai as lk_openai

import openai as oai

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(
    level=getattr(logging, os.getenv("LOG_LEVEL", "INFO")),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


# ============================================================================
# CONFIGURATION
# ============================================================================

class Config:
    """Configuration from environment variables"""
    
    # FAL API
    FAL_KEY = os.getenv("FAL_KEY")
    
    # LiveKit
    LIVEKIT_URL = os.getenv("LIVEKIT_URL")
    LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
    LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
    
    # Agent settings
    AGENT_NAME = os.getenv("AGENT_NAME", "FalFreyaVoiceAgent")
    
    # Model settings
    OPENROUTER_MODEL = "google/gemini-2.5-flash"  # Fast and cheap
    TTS_MODEL = "freya-tts-v1"
    STT_MODEL = "freya-stt-v1"
    TTS_VOICE = "zeynep"  # Turkish voice
    LANGUAGE = "tr"  # Turkish

    # Voice Assistant Settings (AGGRESSIVE MODE)
    VAD_MIN_SPEECH = 0.1      # 100ms
    VAD_MIN_SILENCE = 0.3     # 300ms (Reduced from 500ms)
    VAD_PADDING = 0.2         # 200ms
    
    ENDPOINTING_DELAY = 0.3   # 300ms (Reduced from 500ms)
    INTERRUPT_DURATION = 0.2  # 200ms (Reduced from 300ms)
    
    @classmethod
    def validate(cls):
        """Validate required configuration"""
        if not cls.FAL_KEY:
            raise ValueError("FAL_KEY not set in .env file")
        if not cls.LIVEKIT_URL:
            raise ValueError("LIVEKIT_URL not set in .env file")
        if not cls.LIVEKIT_API_KEY:
            raise ValueError("LIVEKIT_API_KEY not set in .env file")
        if not cls.LIVEKIT_API_SECRET:
            raise ValueError("LIVEKIT_API_SECRET not set in .env file")
        
        logger.info("✅ Configuration validated")


# ============================================================================
# SYSTEM PROMPT
# ============================================================================

SYSTEM_PROMPT = """Sen kibar ve yardımsever bir Türkçe yapay zeka asistanısın.

Özelliklerin:
- Kısa ve öz cevaplar verirsin (maksimum 2-3 cümle)
- Dostça ve samimi bir üslup kullanırsın
- Emoji kullanmazsın
- Gereksiz detaylara girmezsin
- Kullanıcının sorularını doğrudan cevaplarsın

Görevlerin:
- Kullanıcıya yardımcı olmak
- Bilgi vermek
- Sohbet etmek
- Sorularını yanıtlamak

Unutma: Bu bir sesli konuşma, bu yüzden cevapların doğal ve konuşma diline uygun olmalı.
"""


# ============================================================================
# TTS SETUP (FAL FREYA)
# ============================================================================

def setup_tts_client():
    """Setup FAL Freya TTS with streaming support"""
    
    logger.info("🎤 Setting up FAL Freya TTS...")
    
    # Create OpenAI-compatible client pointing to FAL Freya TTS
    tts_client = oai.AsyncClient(
        api_key="stub",  # Not used, auth is in headers
        base_url="https://fal.run/freya-mypsdi253hbk/freya-tts",
        default_headers={
            "Authorization": f"Key {Config.FAL_KEY}"
        },
        timeout=30.0
    )
    
    # Use LiveKit's OpenAI TTS plugin (compatible with FAL)
    tts = lk_openai.TTS(
        client=tts_client,
        model="freya-tts-v1", # Correct model name from examples
        voice=Config.TTS_VOICE,
    )
    
    logger.info(f"✅ TTS configured: freya-tts-v1 (voice: {Config.TTS_VOICE})")
    return tts


# ============================================================================
# STT SETUP (FAL FREYA)
# ============================================================================

def setup_stt_client():
    """Setup FAL Freya STT"""
    
    logger.info("👂 Setting up FAL Freya STT...")
    
    # Create OpenAI-compatible client pointing to FAL Freya STT
    stt_client = oai.AsyncClient(
        api_key="stub",
        base_url="https://fal.run/freya-mypsdi253hbk/freya-stt",
        default_headers={
            "Authorization": f"Key {Config.FAL_KEY}",
        },
        timeout=30.0
    )
    
    # Use LiveKit's OpenAI STT plugin (compatible with FAL)
    stt = lk_openai.STT(
        client=stt_client,
        model="freya-stt-v1", # Correct model name from examples
        language=Config.LANGUAGE,
    )
    
    logger.info(f"✅ STT configured: freya-stt-v1 (language: {Config.LANGUAGE})")
    return stt


# ============================================================================
# LLM SETUP (OPENROUTER VIA FAL)
# ============================================================================

class OpenRouterLLM(llm.LLM):
    """OpenRouter LLM via FAL endpoint"""
    
    def __init__(self):
        super().__init__()
        
        logger.info("🤖 Setting up OpenRouter LLM...")
        
        self.client = oai.AsyncClient(
            api_key="stub",
            base_url="https://fal.run/openrouter/router",
            default_headers={
                "Authorization": f"Key {Config.FAL_KEY}"
            }
        )
        
        self.model = Config.OPENROUTER_MODEL
        logger.info(f"✅ LLM configured: {self.model}")
    
    def chat(
        self,
        *,
        chat_ctx: llm.ChatContext,
        fnc_ctx: llm.ToolContext | None = None,
        temperature: float | None = None,
        n: int | None = None,
    ) -> "OpenRouterLLMStream":
        return OpenRouterLLMStream(
            client=self.client,
            model=self.model,
            chat_ctx=chat_ctx,
            fnc_ctx=fnc_ctx,
            temperature=temperature or 0.7,
        )


class OpenRouterLLMStream(llm.LLMStream):
    """Streaming LLM responses from OpenRouter"""
    
    def __init__(
        self,
        *,
        client: oai.AsyncClient,
        model: str,
        chat_ctx: llm.ChatContext,
        fnc_ctx: llm.ToolContext | None,
        temperature: float,
    ):
        super().__init__(chat_ctx=chat_ctx, fnc_ctx=fnc_ctx)
        self._client = client
        self._model = model
        self._temperature = temperature
    
    async def __aiter__(self):
        """Iterate over the streaming LLM response"""
        
        # Convert chat context to OpenAI format
        messages = []
        for msg in self._chat_ctx.messages:
            role = "user"
            if msg.role == llm.ChatRole.SYSTEM:
                role = "system"
            elif msg.role == llm.ChatRole.ASSISTANT:
                role = "assistant"
                
            messages.append({
                "role": role,
                "content": msg.content,
            })
        
        # Stream the response
        try:
            logger.info(f"🚀 Sending request to LLM ({self._model})...")
            stream = await self._client.chat.completions.create(
                model=self._model,
                messages=messages,
                temperature=self._temperature,
                stream=True,
                max_tokens=300,
            )
            
            async for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    content = chunk.choices[0].delta.content
                    yield llm.ChatChunk(
                        choices=[
                            llm.Choice(
                                delta=llm.ChoiceDelta(
                                    content=content,
                                    role="assistant",
                                )
                            )
                        ]
                    )
            
            logger.info("✅ LLM stream finished")
        
        except Exception as e:
            logger.error(f"❌ LLM streaming error: {e}", exc_info=True)
            raise


class LatencyTracker:
    """Track latency metrics (academic requirement)"""
    def __init__(self):
        self.events = {}
        self.start_time = None
        
    def reset(self):
        self.events = {}
        self.start_time = time.time()
        
    def mark(self, event_name):
        if self.start_time is None:
            self.start_time = time.time()
        self.events[event_name] = time.time()
        
    def report(self):
        if not self.events or len(self.events) < 2:
            return
            
        print("\n⏱️ LATENCY REPORT:")
        events = list(self.events.items())
        for i in range(1, len(events)):
            prev_name, prev_time = events[i-1]
            curr_name, curr_time = events[i]
            latency_ms = (curr_time - prev_time) * 1000
            print(f"   {prev_name} → {curr_name}: {latency_ms:.0f}ms")
            
        total_ms = (events[-1][1] - events[0][1]) * 1000
        print(f"   🎯 TOTAL (Silence-to-Speech): {total_ms:.0f}ms")
        
        if total_ms < 1000:
            print("   ✅ Target achieved (<1s)!")
        elif total_ms < 2000:
            print("   ⚠️  Close to target (<2s)")
        else:
            print("   ❌ Needs optimization (>2s)")
        print()

# Global tracker
latency_tracker = LatencyTracker()


# ============================================================================
# MAIN AGENT ENTRYPOINT
# ============================================================================

async def entrypoint(ctx: JobContext):
    """
    ULTIMATE ENTRYPOINT - Force connection and verbose logging
    """
    logger.info("🔥" * 20)
    logger.info("🔥 AGENT ENTRYPOINT GİRİŞ YAPTI!")
    logger.info("🔥" * 20)
    
    try:
        # Playground'daki oda ismine uyum sağlamak için
        room_name = ctx.room.name
        print(f"📡 Baglanilan Oda: {room_name}")
        
        await ctx.connect()
        print(f"✅ Odaya Baglanti Basarili: {room_name}")
        
        # Katılımcıyı bekle ama timeout koyma, her zaman bekle
        print("👤 Katilimci bekleniyor... (Lutfen Playground'dan baglanin)")
        
        # Mevcut katılımcılara bak
        for p in ctx.room.remote_participants.values():
            print(f"👋 Mevcut Katilimci Bulundu: {p.identity}")

        # Katılımcı gelene kadar bekle
        participant = await ctx.wait_for_participant()
        print(f"🚀 Katilimci Geldi! Islem Baslatiliyor: {participant.identity}")
        
        # VAD / STT / TTS Kurulumu
        print("🔧 Bilesenler yukleniyor...")
        vad = silero.VAD.load()
        stt = setup_stt_client()
        llm_instance = OpenRouterLLM()
        tts = setup_tts_client()
        
        chat_ctx = llm.ChatContext()
        chat_ctx.add_message(role="system", content=SYSTEM_PROMPT)
        
        agent = voice.Agent(
            instructions=SYSTEM_PROMPT,
            chat_ctx=chat_ctx
        )

        session = voice.AgentSession(
            stt=stt,
            llm=llm_instance,
            tts=tts,
            vad=vad,
            allow_interruptions=True,
        )
        
        print("✅ Oturum Hazir!")

        @session.on("agent_started_speaking")
        def _started(): print("🗣️ Ajan konusmaya basladi...")

        @session.on("user_speech_committed")
        def _user(msg): print(f"👂 Kullanici: {msg.content}")

        # Sesli Karşılama
        await session.start(agent, room=ctx.room)
        print("🎉 SINYAL GONDERILDI! Ajan su an odada aktif.")
        
        await session.say("Merhaba! Sonunda baglanabildim. Size nasil yardimci olabilirim?", allow_interruptions=True)

        while ctx.room.is_connected():
            await asyncio.sleep(1)
            
    except Exception as e:
        logger.error(f"❌ KRITIK HATA: {e}", exc_info=True)
        print(f"❌ HATA DETAYI: {e}")
            
    except Exception as e:
        logger.error(f"❌ Error in agent entrypoint: {e}", exc_info=True)
        raise


def main():
    print("\n" + "=" * 70)
    print("🚀 FAL FREYA VOICE AGENT - PRODUCTION MODE")
    print("=" * 70)
    print(f"   Model: {Config.OPENROUTER_MODEL}")
    print(f"   TTS:   {Config.TTS_MODEL}")
    print(f"   STT:   {Config.STT_MODEL}")
    print(f"   Voice: {Config.TTS_VOICE}")
    print("")
    
    # Validate configuration
    try:
        Config.validate()
    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}")
        print("\n💡 Please check your .env file and ensure all required variables are set.")
        print("   Required: FAL_KEY, LIVEKIT_URL, LIVEKIT_API_KEY, LIVEKIT_API_SECRET")
        return 1
    
    print("=" * 70)
    print("")
    
    # Run the agent
    cli.run_app(
        WorkerOptions(
            entrypoint_fnc=entrypoint,
        )
    )


if __name__ == "__main__":
    main()
