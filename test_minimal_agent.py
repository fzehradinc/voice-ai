import asyncio
import os
import logging
from dotenv import load_dotenv
from livekit import rtc, agents
from livekit.agents import JobContext, WorkerOptions, cli, llm, voice
from livekit.plugins import silero, openai as lk_openai
import openai as oai

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("minimal-response-agent")

load_dotenv()

# Simplified LLM for testing
class SimpleLLM(llm.LLM):
    def chat(self, *, chat_ctx: llm.ChatContext, **kwargs) -> llm.LLMStream:
        return SimpleLLMStream(chat_ctx)

class SimpleLLMStream(llm.LLMStream):
    async def __aiter__(self):
        # Just echo back or give a simple response via FAL/OpenRouter
        client = oai.AsyncClient(
            api_key="stub",
            base_url="https://fal.run/openrouter/router",
            default_headers={"Authorization": f"Key {os.getenv('FAL_KEY')}"}
        )
        
        logger.info("🤖 Requesting LLM response...")
        messages = [{"role": msg.role, "content": msg.content} for msg in self._chat_ctx.messages]
        
        stream = await client.chat.completions.create(
            model="google/gemini-2.5-flash",
            messages=messages,
            stream=True,
        )
        
        async for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content:
                yield llm.ChatChunk(
                    choices=[llm.Choice(delta=llm.ChoiceDelta(content=chunk.choices[0].delta.content, role="assistant"))]
                )

async def entrypoint(ctx: JobContext):
    """Entrypoint that tests the full response loop"""
    
    logger.info("📡 Connecting to room...")
    await ctx.connect()
    
    # Setup components
    tts_client = oai.AsyncClient(
        api_key="stub",
        base_url="https://fal.run/freya-mypsdi253hbk/freya-tts",
        default_headers={"Authorization": f"Key {os.getenv('FAL_KEY')}"}
    )
    tts = lk_openai.TTS(client=tts_client, model="freya-tts-v1", voice="zeynep")
    
    stt = lk_openai.STT(model="whisper-1", language="tr") # Use Whisper for stability in test
    vad = silero.VAD.load()
    
    agent = voice.Agent(
        instructions="Sen kısa cevaplar veren bir asistansın.",
        vad=vad,
        stt=stt,
        llm=SimpleLLM(),
        tts=tts,
    )
    
    session = voice.AgentSession()
    
    @session.on("user_speech_committed")
    def on_user_speech(msg):
        print(f"👂 [USER]: {msg.content}")

    @session.on("agent_speech_committed")
    def on_agent_speech(msg):
        print(f"🤖 [AGENT]: {msg.content}")

    await session.start(agent, room=ctx.room)
    logger.info("✅ Session started!")
    
    await session.say("Merhaba, sistemi test ediyoruz. Beni duyabiliyor musun?", allow_interruptions=True)
    
    while True:
        await asyncio.sleep(1)

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
