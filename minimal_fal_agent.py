"""
Minimal Working LiveKit Voice Agent
Uses Fal.ai for TTS/STT and OpenRouter for LLM (Step 2 of nuclear option)
"""
import asyncio
import logging
import os
import time
from dotenv import load_dotenv
from livekit import agents, rtc
from livekit.agents import JobContext, WorkerOptions, cli, voice, llm
from livekit.plugins import openai as lk_openai
from livekit.plugins import silero
import openai as oai

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("minimal-fal-agent")

load_dotenv()

# Configuration
FAL_KEY = os.getenv("FAL_KEY")
LIVEKIT_URL = os.getenv("LIVEKIT_URL")

# ============================================================================
# LLM SETUP (OPENROUTER VIA FAL)
# ============================================================================

class OpenRouterLLM(llm.LLM):
    """OpenRouter LLM via FAL endpoint"""
    def __init__(self):
        super().__init__()
        self.client = oai.AsyncClient(
            api_key="stub",
            base_url="https://fal.run/openrouter/router",
            default_headers={"Authorization": f"Key {FAL_KEY}"}
        )
        self.model = "google/gemini-2.5-flash"

    def chat(self, *, chat_ctx: llm.ChatContext, fnc_ctx: llm.ToolContext | None = None,
             temperature: float | None = None, n: int | None = None) -> "OpenRouterLLMStream":
        return OpenRouterLLMStream(
            client=self.client,
            model=self.model,
            chat_ctx=chat_ctx,
            fnc_ctx=fnc_ctx,
            temperature=temperature or 0.7,
        )

class OpenRouterLLMStream(llm.LLMStream):
    def __init__(self, *, client: oai.AsyncClient, model: str, chat_ctx: llm.ChatContext,
                 fnc_ctx: llm.ToolContext | None, temperature: float):
        super().__init__(chat_ctx=chat_ctx, fnc_ctx=fnc_ctx)
        self._client = client
        self._model = model
        self._temperature = temperature

    async def __aiter__(self):
        messages = [{"role": m.role.name.lower() if hasattr(m.role, 'name') else str(m.role), "content": m.content} 
                    for m in self._chat_ctx.messages]
        try:
            stream = await self._client.chat.completions.create(
                model=self._model, messages=messages, temperature=self._temperature, stream=True
            )
            async for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    yield llm.ChatChunk(choices=[llm.Choice(delta=llm.ChoiceDelta(
                        content=chunk.choices[0].delta.content, role="assistant"))])
        except Exception as e:
            logger.error(f"LLM Stream error: {e}")

# ============================================================================
# ENTRYPOINT
# ============================================================================

async def entrypoint(ctx: JobContext):
    """Entrypoint with Fal.ai and OpenRouter"""
    
    logger.info("="*70)
    logger.info("🚀 MINIMAL FAL AGENT STARTING (Step 2: Full Fal/OpenRouter)")
    logger.info("="*70)

    await ctx.connect()
    logger.info(f"✅ Connected to room: {ctx.room.name}")
    
    participant = await ctx.wait_for_participant()
    logger.info(f"👤 Participant joined: {participant.identity}")

    # STT Client (Fal Freya)
    stt_client = oai.AsyncClient(
        api_key="stub",
        base_url="https://fal.run/freya-mypsdi253hbk/freya-stt",
        default_headers={"Authorization": f"Key {FAL_KEY}"}
    )
    stt = lk_openai.STT(client=stt_client, model="freya-stt-v1", language="tr")

    # TTS Client (Fal Freya)
    tts_client = oai.AsyncClient(
        api_key="stub",
        base_url="https://fal.run/freya-mypsdi253hbk/freya-tts",
        default_headers={"Authorization": f"Key {FAL_KEY}"}
    )
    tts = lk_openai.TTS(client=tts_client, model="freya-tts-v1", voice="zeynep")

    # LLM (OpenRouter)
    llm_instance = OpenRouterLLM()

    # VAD
    vad = silero.VAD.load(min_speech_duration=0.1, min_silence_duration=0.3)

    # Agent & Session
    chat_ctx = llm.ChatContext()
    chat_ctx.add_message(role="system", content="Sen yardımsever bir Türkçe asistansın.")
    
    agent = voice.Agent(
        instructions="Sen yardımsever bir Türkçe asistansın. Kısa cevaplar ver.",
        chat_ctx=chat_ctx
    )

    session = voice.AgentSession(
        vad=vad, stt=stt, llm=llm_instance, tts=tts,
        allow_interruptions=True,
    )

    @session.on("user_speech_committed")
    def on_user(msg): logger.info(f"👂 User: {msg.content}")
    
    @session.on("agent_speech_committed")
    def on_agent(msg): logger.info(f"🗣️ Agent: {msg.content}")

    await session.start(agent, room=ctx.room)
    logger.info("✅ Fal.ai Agent is running and ready!")
    
    await session.say("Merhaba! Ben Fal Freya asistanınızım. Nasıl yardımcı olabilirim?", allow_interruptions=True)

    while True:
        await asyncio.sleep(1)

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
