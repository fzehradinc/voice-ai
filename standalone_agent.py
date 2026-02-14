
import asyncio
import logging
import os
from dotenv import load_dotenv

from livekit import agents, rtc, api
from livekit.agents import llm, voice
from livekit.plugins import silero, openai as lk_openai
import openai as oai

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
)
logger = logging.getLogger("standalone-agent")

load_dotenv()

class Config:
    FAL_KEY = os.getenv("FAL_KEY")

    LIVEKIT_URL = os.getenv("LIVEKIT_URL")
    LIVEKIT_API_KEY = os.getenv("LIVEKIT_API_KEY")
    LIVEKIT_API_SECRET = os.getenv("LIVEKIT_API_SECRET")
    
    # Standalone Room Name
    ROOM_NAME = "hackathon-demo-room"
    
    # Agent settings
    AGENT_NAME = "FalFreyaVoiceAgent"
    
    # Model settings
    OPENROUTER_MODEL = "google/gemini-2.5-flash"
    TTS_MODEL = "freya-tts-v1"
    STT_MODEL = "freya-stt-v1"
    TTS_VOICE = "zeynep"
    LANGUAGE = "tr"

    # Aggressive Latency Settings
    VAD_MIN_SPEECH = 0.1
    VAD_MIN_SILENCE = 0.3
    VAD_PADDING = 0.2
    ENDPOINTING_DELAY = 0.3
    INTERRUPT_DURATION = 0.2

# LLM Class (Simplified)
class OpenRouterLLM(llm.LLM):
    def __init__(self):
        super().__init__()
        self._client = oai.AsyncClient(
            api_key=Config.FAL_KEY,
            base_url="https://fal.run/fal-ai/any-llm/v1"
        )

    def chat(self, chat_ctx: llm.ChatContext, fnc_ctx=None, **kwargs):
        return OpenRouterLLMStream(self._client, chat_ctx)

class OpenRouterLLMStream(llm.LLMStream):
    def __init__(self, client, chat_ctx):
        super().__init__(chat_ctx=chat_ctx, fnc_ctx=None)
        self._client = client
        self._chat_ctx = chat_ctx

    async def __aiter__(self):
        messages = []
        for msg in self._chat_ctx.messages:
            role = "user" if msg.role == llm.ChatRole.USER else "assistant"
            if msg.role == llm.ChatRole.SYSTEM: role = "system"
            messages.append({"role": role, "content": msg.content})

        completion = await self._client.chat.completions.create(
            model=Config.OPENROUTER_MODEL,
            messages=messages,
            stream=True,
            max_tokens=250
        )
        
        async for chunk in completion:
            content = chunk.choices[0].delta.content
            if content:
                yield llm.ChatChunk(content=content)

async def run_standalone_agent():
    print(f"🚀 Starting STANDALONE Agent in room: {Config.ROOM_NAME}")
    
    # 1. Connect to Room
    token = (
        api.AccessToken(Config.LIVEKIT_API_KEY, Config.LIVEKIT_API_SECRET)
        .with_identity(f"agent-{Config.AGENT_NAME}")
        .with_name("AI Asistan")
        .with_grants(api.VideoGrants(room_join=True, room=Config.ROOM_NAME))
        .to_jwt()
    )
    
    room = rtc.Room()
    await room.connect(Config.LIVEKIT_URL, token)
    print(f"✅ Connected to LiveKit Room: {room.name}")

    # 2. Setup Components (Corrected for FAL Freya)
    # Initialize using the exact same logic as the production script
    
    # TTS Setup
    tts_client = oai.AsyncClient(
        api_key="stub",  # Not used, auth is in headers
        base_url="https://fal.run/freya-mypsdi253hbk/freya-tts",
        default_headers={
            "Authorization": f"Key {Config.FAL_KEY}"
        }
    )
    
    tts = lk_openai.TTS(
        client=tts_client,
        model=Config.TTS_MODEL,
        voice=Config.TTS_VOICE,
    )

    # STT Setup (Switched to OpenAI Whisper for stability)
    # stt_client was causing issues with audio reception
    
    stt = lk_openai.STT(
        model="whisper-1",
        language=Config.LANGUAGE,
    )
    
    vad = silero.VAD.load(
        min_speech_duration=Config.VAD_MIN_SPEECH,
        min_silence_duration=Config.VAD_MIN_SILENCE,
        padding_duration=Config.VAD_PADDING
    )

    llm_instance = OpenRouterLLM()

    # 3. Create Agent
    SYSTEM_PROMPT = """
    Sen yardımsever, esprili ve bilgili bir Türkçe sesli asistansın.
    İsmin Freya. Kullanıcılarla sohbet et, sorularını cevapla.
    Kısa, öz ve doğal cevaplar ver.
    """

    agent = voice.Agent(
        instructions=SYSTEM_PROMPT,
        vad=vad,
        stt=stt,
        llm=llm_instance,
        tts=tts,
        id=Config.AGENT_NAME,
    )

    # 4. Start Session
    session = voice.AgentSession(
        allow_interruptions=True,
        min_interruption_duration=Config.INTERRUPT_DURATION,
        min_endpointing_delay=Config.ENDPOINTING_DELAY,
    )
    
    # Hook output
    @session.on("user_speech_committed")
    def on_speech(msg):
        print(f"👂 User said: {msg.content}")

    @session.on("agent_speech_committed")
    def on_agent_speech(msg):
        print(f"🗣️ Agent said: {msg.content}")

    # Start
    await session.start(agent, room=room)
    print("✅ Agent Session Started! Waiting for user...")
    
    # Greeting
    await asyncio.sleep(1)
    await session.say("Merhaba! Ben geldim. Beni duyabiliyor musun?", allow_interruptions=True)

    # Keep alive
    while True:
        await asyncio.sleep(1)

if __name__ == "__main__":
    try:
        asyncio.run(run_standalone_agent())
    except KeyboardInterrupt:
        print("Stopping agent...")
