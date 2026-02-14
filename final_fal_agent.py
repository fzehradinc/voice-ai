"""
Final Working Fal.ai Voice Agent
Fal Freya TTS (zeynep) + Fal Freya STT (Turkish) + Fal OpenRouter (Gemini 2.5 Flash).
Audio subscription explicitly enabled for playground → agent audio.
"""
import asyncio
import logging
import os
from dotenv import load_dotenv
from livekit import agents, rtc
from livekit.agents import JobContext, WorkerOptions, cli, voice, llm
from livekit.plugins import openai as lk_openai
from livekit.plugins import silero
import openai as oai

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("fal-agent")

load_dotenv()

FAL_KEY = os.getenv("FAL_KEY")
if not FAL_KEY:
    logger.warning("FAL_KEY not set - Fal.ai services will fail")

# ============================================================================
# OPENROUTER LLM VIA FAL
# ============================================================================

class OpenRouterLLM(llm.LLM):
    """OpenRouter LLM via FAL endpoint (Gemini 2.5 Flash)"""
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
        messages = [
            {"role": m.role.name.lower() if hasattr(m.role, "name") else str(m.role), "content": m.content}
            for m in self._chat_ctx.messages
        ]
        try:
            stream = await self._client.chat.completions.create(
                model=self._model, messages=messages, temperature=self._temperature, stream=True
            )
            async for chunk in stream:
                if chunk.choices and chunk.choices[0].delta.content:
                    yield llm.ChatChunk(choices=[llm.Choice(delta=llm.ChoiceDelta(
                        content=chunk.choices[0].delta.content, role="assistant"))])
        except Exception as e:
            logger.error("LLM stream error: %s", e)


async def entrypoint(ctx: JobContext):
    logger.info("=" * 70)
    logger.info("🚀 FAL.AI VOICE AGENT - FINAL VERSION")
    logger.info("=" * 70)

    # CRITICAL: Explicitly subscribe to audio (playground mic → agent)
    await ctx.connect(auto_subscribe=agents.AutoSubscribe.AUDIO_ONLY)
    logger.info("✅ Connected to room: %s", ctx.room.name)

    # Fal Freya STT (Turkish)
    stt_client = oai.AsyncClient(
        api_key="stub",
        base_url="https://fal.run/freya-mypsdi253hbk/freya-stt",
        default_headers={"Authorization": f"Key {FAL_KEY}"}
    )
    stt = lk_openai.STT(client=stt_client, model="freya-stt-v1", language="tr")
    logger.info("✅ Fal Freya STT initialized")

    # Fal Freya TTS (zeynep)
    tts_client = oai.AsyncClient(
        api_key="stub",
        base_url="https://fal.run/freya-mypsdi253hbk/freya-tts",
        default_headers={"Authorization": f"Key {FAL_KEY}"}
    )
    tts = lk_openai.TTS(client=tts_client, model="freya-tts-v1", voice="zeynep")
    logger.info("✅ Fal Freya TTS initialized (zeynep)")

    # Fal OpenRouter LLM
    llm_instance = OpenRouterLLM()
    logger.info("✅ Fal OpenRouter LLM initialized (Gemini 2.5 Flash)")

    # VAD – aggressive so we catch speech quickly
    vad = silero.VAD.load(
        min_speech_duration=0.1,
        min_silence_duration=0.3,
    )

    # Chat context
    chat_ctx = llm.ChatContext()
    chat_ctx.add_message(
        role="system",
        content="Sen yardımsever bir Türkçe asistansın. Kısa ve net cevaplar ver, maksimum 2 cümle."
    )

    agent = voice.Agent(
        instructions="Sen yardımsever bir Türkçe asistansın. Kısa ve net cevaplar ver, maksimum 2 cümle.",
        chat_ctx=chat_ctx,
    )

    session = voice.AgentSession(
        vad=vad,
        stt=stt,
        llm=llm_instance,
        tts=tts,
        allow_interruptions=True,
    )

    # Event handlers
    @session.on("user_speech_committed")
    def on_user_speech(msg):
        logger.info("👂 KULLANICI: %s", msg.content)

    @session.on("agent_speech_committed")
    def on_agent_speech(msg):
        logger.info("🗣️ AGENT: %s", msg.content)

    @ctx.room.on("track_subscribed")
    def on_track_subscribed(track: rtc.Track, publication: rtc.TrackPublication, participant: rtc.RemoteParticipant):
        logger.info("✅ AUDIO TRACK ALINDI: %s from %s", track.kind, participant.identity)

    logger.info("✅ VoiceAssistant created with Fal.ai")
    logger.info("Starting session...")
    await session.start(agent, room=ctx.room)

    logger.info("")
    logger.info("=" * 70)
    logger.info("💬 FAL.AI AGENT HAZIR - KONUŞUN!")
    logger.info("=" * 70)

    # Optional: greeting
    await session.say("Merhaba! Size nasil yardimci olabilirim?", allow_interruptions=True)

    while True:
        await asyncio.sleep(1)


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
