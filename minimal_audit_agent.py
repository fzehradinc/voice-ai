import asyncio
import logging
import os
from dotenv import load_dotenv
from livekit import agents, rtc
from livekit.agents import JobContext, WorkerOptions, cli, voice, llm
from livekit.plugins import openai, silero

# En detayli loglama
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("AUDIT")

load_dotenv()

async def entrypoint(ctx: JobContext):
    print("\n" + "🚀" * 30)
    print("🚀 AUDIT AGENT ENTRYPOINT CALISTI!")
    print(f"🚀 ODA: {ctx.room.name}")
    print("🚀" * 30 + "\n")

    await ctx.connect()
    print("✅ Sunucuya baglanildi.")

    participant = await ctx.wait_for_participant()
    print(f"✅ Katilimci yakalandi: {participant.identity}")

    # En temiz kurulum
    agent = voice.Agent(
        vad=silero.VAD.load(),
        stt=openai.STT(),
        llm=openai.LLM(model="gpt-4o-mini"),
        tts=openai.TTS(),
        chat_ctx=llm.ChatContext(items=[
            llm.ChatMessage(role="system", content="You are a test assistant. Keep it short.")
        ]),
    )

    session = voice.AgentSession(
        vad=agent.vad,
        stt=agent.stt,
        llm=agent.llm,
        tts=agent.tts,
    )

    @session.on("agent_started_speaking")
    def _(): print("🗣️ Ajan konusuyor!")

    @session.on("user_speech_committed")
    def _(msg): print(f"👂 Kullanici: {msg.content}")

    await session.start(agent, room=ctx.room)
    print("🏁 AJAN AKTIF VE SES BEKLIYOR!")
    
    await session.say("Merhaba, su an tum sistem denetiminden gectim ve seni duyabiliyorum!")

    while ctx.room.is_connected():
        await asyncio.sleep(1)

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
